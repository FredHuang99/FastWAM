#!/usr/bin/env bash
# HOST side, 12-07 (Opus; plan v24b part 5 section 5.1, user item "geng", approved 12-07 01:03). Recreates one of our
# containers with the GPU device nodes written into its own configuration, so a host "container update" (any
# `systemctl daemon-reload` on a systemd-cgroup Docker host) no longer takes the GPUs away from new processes
# ("Failed to initialize NVML: Unknown Error"; NVIDIA container toolkit troubleshooting page). Check 40 (H100, 12-07
# 01:29): Cgroup Driver systemd, cgroup v2, Docker 28.5.1; the container was started with --gpus all only (Devices []).
# Everything else is kept: the container's own changes are committed to an image first (docker commit keeps its env,
# command, entrypoint, user, working dir), the same mounts (named volume + subpath), network, ipc, restart policy,
# tty / stdin. The old container is stopped and RENAMED, never deleted (deleting it later needs the user's yes).
#   usage (on the host; copy the script out of the container first, the old container stops in step "go"):
#     docker exec <C> cat /workspace/FastWAM-memory2/scripts/fullft/container_rebuild.sh > ~/container_rebuild.sh
#     C=<container> M=<a40|h100|h200o> bash ~/container_rebuild.sh plan       (read-only)
#     C=<container> M=<a40|h100|h200o> bash ~/container_rebuild.sh go         (commit, stop, rename, run, check, daemons)
#     C=<container> M=<a40|h100|h200o> bash ~/container_rebuild.sh rollback   (only if "go" failed after the rename)
#   plan : 1 inside: nothing of ours that a stop would kill (training, export upload, cache fetch; A40: none of these
#          checks, its evaluations resume); 2 the docker run command, written to ~/mwam_rebuild/<C>_run.sh and printed
#   go   : plan's checks again; docker commit <C> mwam-rebuild/<C>:<date>; docker stop <C>; docker rename <C>
#          <C>-old-<date>; the run command from plan; inside: nvidia-smi lists the GPUs (else stop and say rollback);
#          the machine's daemons (timer pull, results push, queue / pool); after 2 min the status
#   rollback: <C> (new) stopped and renamed <C>-failed-<time>; <C>-old-<date> renamed back to <C> and started
# Log: ~/container_rebuild_<M>_<time>.log. Touches no process or container of anyone else.
set -u
C=${C:?container name, e.g. C=mwam-h100n}
M=${M:?machine: a40, h100 or h200o}
STEP=${1:-plan}
R=/workspace/FastWAM-memory2
D=$HOME/mwam_rebuild; mkdir -p $D
DAY=$(TZ=Asia/Shanghai date +%Y%m%d)
IMG=mwam-rebuild/$C:$DAY
OLD=$C-old-$DAY
RUN=$D/${C}_run.sh
LOG=$HOME/container_rebuild_${M}_$(TZ=Asia/Shanghai date +%Y%m%d_%H%M).log
exec > >(tee -a "$LOG") 2>&1
say() { echo "[rebuild] $(TZ=Asia/Shanghai date '+%F %T') $*"; }
inside() { docker exec $C bash -c "$1"; }
case $M in
  a40)   want=mwam-a40;;
  h100)  want=mwam-h100n;;
  h200o) want=mwam2;;
  *) say "M must be a40, h100 or h200o"; exit 2;;
esac
[ "$C" = "$want" ] || { say "container $C is not machine $M's ($want): stop"; exit 2; }

busy_check() {
  # our own processes that a stop would kill (as container_restart.sh step 1); the A40's evaluations resume by
  # themselves (finished episodes are skipped), so only a fetch / upload counts there.
  # 12-07 14:4x: a dense-cache build counts too (A40-c47r-cache, about 54 GB, card 47R's material; a stop would lose it)
  local pat='[f]astwam.fullft.train|[e]xport_relay|[r]elay.py put|[c]ache_relay|[b]uild_dense.py build'
  [ $M = a40 ] && pat='[e]xport_relay|[r]elay.py put|[c]ache_relay|[b]uild_dense.py build'
  procs=$(inside "ps -eo pid,etime,cmd | grep -aE '$pat' | cut -c1-160") \
    || { say "docker exec into $C failed (is it running?): stop"; return 1; }
  if [ -n "$procs" ]; then say "processes a stop would kill, in $C (nothing changed):"; echo "$procs"; return 1; fi
  say "nothing of ours that a stop would kill (training / export upload / cache fetch)"
}

make_run() {
  local devs=""
  local V=${DEVDIR:-/dev}
  for d in $V/nvidiactl $V/nvidia-uvm $V/nvidia-uvm-tools $V/nvidia-modeset $V/nvidia[0-9]*; do
    [ -c "$d" ] && devs="$devs $d"
  done
  [ -n "$devs" ] || { say "no /dev/nvidia* device nodes on this host: stop"; return 1; }
  # the generator (container_runcmd.py) runs with the container's python (the host may have none); stdin = docker inspect
  docker inspect $C | docker exec -i $C bash -c "P=python3; command -v \$P > /dev/null || P=/opt/mwam/bin/python; \$P $R/scripts/fullft/container_runcmd.py $C $IMG '$devs'" > $RUN
  [ ${PIPESTATUS[1]} -eq 0 ] || { say "could not generate the run command: stop"; cat $RUN; return 1; }
  grep -q '^docker run' $RUN || { say "generated file has no docker run line: stop"; cat $RUN; return 1; }
}

gpu_count_host() { nvidia-smi -L 2>/dev/null | grep -c '^GPU '; }

case $STEP in
  plan)
    say "machine $M, container $C; host: $(docker info --format 'cgroup driver {{.CgroupDriver}} v{{.CgroupVersion}}, docker {{.ServerVersion}}')"
    say "host GPUs: $(gpu_count_host); inside now: $(inside 'nvidia-smi -L 2>&1 | head -1')"
    say "container writable layer: $(docker ps -s --filter name=^/$C\$ --format '{{.Size}}')"
    busy_check || exit 1
    make_run || exit 1
    say "the command step go will run (saved as $RUN):"
    cat $RUN
    say "plan done; nothing changed. Next: C=$C M=$M bash $HOME/container_rebuild.sh go"
    ;;
  go)
    [ -s $RUN ] || { say "no $RUN: run step plan first"; exit 1; }
    docker inspect $OLD > /dev/null 2>&1 && { say "$OLD already exists (a rebuild today already ran?): stop"; exit 1; }
    nvidia-smi -L > /dev/null 2>&1 || { say "nvidia-smi fails on the HOST: stop (nothing changed)"; exit 1; }
    if nvidia-smi --query-gpu=index,memory.used --format=csv,noheader | grep -qiE 'reset|N/A|ERR'; then
      say "a GPU on the HOST needs a reset or reads N/A: stop (nothing changed)"; exit 1; fi
    busy_check || exit 1
    make_run || exit 1
    docker inspect $C --format '{{.HostConfig.RestartPolicy.Name}}' > $D/${C}_restart_policy.txt
    say "1 docker commit $C $IMG"
    docker commit -m "before the 12-07 rebuild (explicit GPU device nodes)" $C $IMG > /dev/null || { say "commit FAILED: stop (nothing else changed)"; exit 1; }
    docker image inspect $IMG --format '[rebuild] image {{.Id}} {{.Size}} bytes' || exit 1
    say "2 docker stop $C"
    docker stop -t 60 $C > /dev/null || { say "stop FAILED: stop"; exit 1; }
    say "3 docker rename $C $OLD (kept; deleting it later needs the user's yes)"
    docker rename $C $OLD || { say "rename FAILED: starting $C again"; docker start $C; exit 1; }
    docker update --restart=no $OLD > /dev/null
    say "4 new container:"; tail -n 1 $RUN
    if ! bash $RUN; then
      say "docker run FAILED. Roll back: C=$C M=$M bash $HOME/container_rebuild.sh rollback"; exit 1; fi
    sleep 20
    say "5 inside the new $C:"
    docker inspect $C --format 'devices {{len .HostConfig.Devices}}, gpus {{json .HostConfig.DeviceRequests}}, mounts {{len .Mounts}}'
    n_in=$(inside "nvidia-smi -L 2>/dev/null | grep -c '^GPU '"); n_host=$(gpu_count_host)
    inside "nvidia-smi --query-gpu=index,name,memory.used --format=csv,noheader" 2>&1 | head -10
    if [ "${n_in:-0}" -lt 1 ] || [ "${n_in:-0}" -ne "$n_host" ]; then
      say "inside sees ${n_in:-0} GPUs, the host $n_host: stop (daemons NOT started). Roll back: C=$C M=$M bash $HOME/container_rebuild.sh rollback"; exit 1; fi
    inside "ls $R/scripts > /dev/null && git -c safe.directory='*' -C $R log --oneline -1 | cut -c1-70" || { say "repository not visible inside: stop"; exit 1; }
    say "6 daemons"
    inside "bash $R/scripts/fullft/auto_pull.sh start"
    case $M in
      a40)  inside "bash $R/scripts/fullft/results_push.sh start"; inside "bash $R/scripts/memory_v2/jobs/a40_start.sh";;
      *)    inside "bash $R/scripts/fullft/results_push.sh restart"; inside "bash $R/scripts/fullft/ensure_runner.sh $M";;
    esac
    say "7 status in 2 min"
    sleep 120
    case $M in
      a40) inside "cd $R && PYTHONPATH=src /opt/mwam/bin/python scripts/memory_v2/pool5.py status" | head -n 20;;
      h100)  inside "tail -n 8 \$(ls -t $R/outputs/fullft/H100_QUEUE_*.txt | head -1)";;
      h200o) inside "tail -n 8 \$(ls -t $R/outputs/fullft/H200_QUEUE_*.txt | head -1)";;
    esac
    inside "bash $R/scripts/fullft/results_push.sh status | head -2; pgrep -fa 'scripts/fullft/auto_pull' | cut -c1-100"
    say "done: $C rebuilt from $IMG with $(docker inspect $C --format '{{len .HostConfig.Devices}}') device nodes; old container kept as $OLD (stopped); log $LOG"
    ;;
  rollback)
    docker inspect $OLD > /dev/null 2>&1 || { say "no $OLD to roll back to: stop"; exit 1; }
    if docker inspect $C > /dev/null 2>&1; then
      F=$C-failed-$(TZ=Asia/Shanghai date +%H%M)
      docker stop -t 30 $C > /dev/null; docker rename $C $F && say "new container stopped and renamed $F (kept)"
    fi
    docker rename $OLD $C && docker update --restart=$(cat $D/${C}_restart_policy.txt 2>/dev/null || echo unless-stopped) $C > /dev/null && docker start $C > /dev/null \
      && say "old container back as $C and started; now run the machine's usual recovery command" || say "rollback FAILED"
    ;;
  *) say "step must be plan, go or rollback"; exit 2;;
esac
