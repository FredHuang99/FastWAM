#!/usr/bin/env bash
# A40 HOST (outside the containers), 12-07 (Opus; plan v24b part 5 section 5.2 item 3: the fallback when the 5090 is down
# for more than 12 hours during the R2 evaluation -- all three R2 arms are then evaluated again on the A40, one machine,
# still comparable). RoboMME runs only in its own image (the same pinned commit and Dockerfile as the 5090's,
# robomme_setup_5090.sh); the mwam-a40 container, its Python and its files are not touched.
#   build : 1 clone RoboMME/robomme_benchmark at 582ab30 into $D; 2 docker build robomme:582ab30 (10-30 min, several
#           GB); 3 smoke: its run_example.py on PickXtimes test episode 0 on GPU $G (sample actions, ends by time-out)
#   daemon: the resident client in that image, on GPU $G, in mwam-a40's network namespace (as mwam_robomme on the 5090):
#           docker run -d --name mwam_robomme_a40 --restart unless-stopped --network container:mwam-a40 ...; the
#           client code is copied out of mwam-a40's checkout; prints the client's first log lines
#   status: docker ps / docker logs of mwam_robomme_a40
# Env: D (default ~/robomme), G (host GPU index for RoboMME's renderer; pick one of ours that is free).
#   docker exec mwam-a40 cat /workspace/FastWAM-memory2/scripts/robomme/robomme_setup_a40.sh > ~/robomme_setup_a40.sh
#   G=<gpu> nohup bash ~/robomme_setup_a40.sh build > ~/robomme_setup_a40.log 2>&1 &     (then: tail -n 5 ~/robomme_setup_a40.log)
#   G=<gpu> bash ~/robomme_setup_a40.sh daemon
# If mwam-a40 is recreated or restarted, run `docker restart mwam_robomme_a40` (it borrows mwam-a40's network).
set -u
D=${D:-$HOME/robomme}
G=${G:-0}
# 12-07 15:0x: the first A40 build stopped in `uv sync` with "No file descriptors available (os error 24)" while
# bytecode-compiling the venv (the build step's open-files limit on this host is low; the 5090's build passed with the
# same Dockerfile). The build and both runs now set the open-files limit explicitly.
NOFILE=${NOFILE:-65536:65536}
COMMIT=582ab30fa95ce5503261e03dbc7d4f37937dc39e
IMG=robomme:582ab30
C=mwam-a40
say() { echo "[robomme-a40] $(date '+%F %T') $*"; }
fail() { say "FAILED: $*"; exit 1; }
command -v docker > /dev/null || fail "no docker on this host"
case "${1:-}" in
build)
  mkdir -p $D/runs || fail "cannot create $D"
  say "start on $(hostname); dir $D ($(df -h $D | tail -n 1 | awk '{print $4}') free); GPU $G"
  if [ ! -d $D/robomme_benchmark/.git ]; then
    git clone -q https://github.com/RoboMME/robomme_benchmark $D/robomme_benchmark || fail "git clone"
  fi
  git -C $D/robomme_benchmark fetch -q origin $COMMIT 2>/dev/null || git -C $D/robomme_benchmark fetch -q origin
  git -C $D/robomme_benchmark checkout -q $COMMIT || fail "checkout $COMMIT"
  say "checked out $(git -C $D/robomme_benchmark log --oneline -1 | cut -c1-70)"
  if docker image inspect $IMG > /dev/null 2>&1; then say "$IMG exists"
  else
    say "docker build $IMG (about 10-30 min)"
    (cd $D/robomme_benchmark && docker build --ulimit nofile=$NOFILE -t $IMG . > $D/BUILD.log 2>&1) || { tail -n 25 $D/BUILD.log; fail "docker build (log $D/BUILD.log)"; }
    say "built: $(docker image inspect $IMG --format '{{.Size}}' | awk '{printf "%.1f GB", $1/1e9}')"
  fi
  say "smoke: PickXtimes test episode 0, GPU $G ($(nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader -i $G 2>/dev/null))"
  docker run --rm --ulimit nofile=$NOFILE --gpus "device=$G" -e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video -v $D/runs:/app/runs $IMG \
    bash -c 'uv run --no-sync python -c "import torch, sapien, mani_skill; print(\"versions torch\", torch.__version__, \"sapien\", sapien.__version__, \"mani_skill\", mani_skill.__version__)" && uv run --no-sync scripts/run_example.py --dataset test --task-id PickXtimes --episode-idx 0 --action-space-type joint_angle' \
    > $D/SMOKE.log 2>&1 || { tail -n 30 $D/SMOKE.log; fail "smoke (log $D/SMOKE.log)"; }
  grep -E "^versions|Task goal|Outcome|Running task" $D/SMOKE.log
  say "DONE (next: G=$G bash ~/robomme_setup_a40.sh daemon)"
  ;;
daemon)
  docker image inspect $IMG > /dev/null 2>&1 || fail "no image $IMG: run build first"
  docker inspect mwam_robomme_a40 > /dev/null 2>&1 && fail "mwam_robomme_a40 exists already (status: bash ~/robomme_setup_a40.sh status)"
  mkdir -p $HOME/robomme_cl_a40/daemon
  docker cp $C:/workspace/FastWAM-memory2/scripts/robomme/robomme_daemon.py $HOME/robomme_cl_a40/daemon/robomme_daemon.py \
    || fail "cannot copy robomme_daemon.py out of $C"
  docker run -d --name mwam_robomme_a40 --restart unless-stopped --ulimit nofile=$NOFILE --gpus "\"device=$G\"" --network container:$C \
    -e NVIDIA_DRIVER_CAPABILITIES=compute,graphics,utility,video -e MWAM_RPC_KEY=mwam-robomme-resident \
    -v $HOME/robomme_cl_a40/daemon:/cl $IMG bash -c "uv run --no-sync python /cl/robomme_daemon.py --port 47613" \
    > /dev/null || fail "docker run"
  sleep 20
  docker logs --tail 5 mwam_robomme_a40
  say "expected above: [robomme-daemon] ... up; policy port 47613"
  ;;
status)
  docker ps -a --filter name=mwam_robomme_a40 --format '{{.Names}} {{.Status}}'
  docker logs --tail 5 mwam_robomme_a40 2>&1
  ;;
*) echo "usage: build | daemon | status (env D, G)"; exit 2;;
esac
