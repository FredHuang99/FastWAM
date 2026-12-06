#!/usr/bin/env python3
"""The `docker run` command equivalent to an existing container, plus explicit GPU device nodes (12-07, Opus; used by
container_rebuild.sh step plan / go, plan v24b 5.1). Reads `docker inspect <container>` JSON on stdin; runs with any
python 3 (inside the container: the host may have no python). Carries over: --gpus, existing devices, mounts (named
volumes with their subpath, binds), network / ipc / pid / uts mode, restart policy, tty / stdin, privileged, init,
capabilities, security options, groups, extra hosts, ulimits, memory / cpu limits, a non-default shm size. Env,
command, entrypoint, user and working dir are not repeated: `docker commit` keeps them in the image the new container
is started from. Exit 1 (with the reason) when a mount cannot be reproduced.
  docker inspect C | python3 container_runcmd.py <new name> <image> "<device paths>"
"""
import json
import shlex
import sys


def build(c, name, img, devs):
    h, cfg = c["HostConfig"], c["Config"]
    a = ["docker", "run", "-d", "--name", name]
    if cfg.get("Tty"):
        a.append("-t")
    if cfg.get("OpenStdin"):
        a.append("-i")
    rp = h.get("RestartPolicy") or {}
    if (rp.get("Name") or "no") != "no":
        n = rp.get("MaximumRetryCount") or 0
        a += ["--restart", rp["Name"] + (":%d" % n if rp["Name"] == "on-failure" and n else "")]
    skip = {"NetworkMode": ("", "default", "bridge"), "IpcMode": ("", "private", "shareable"),
            "PidMode": ("",), "UTSMode": ("",)}
    for k, flag in (("NetworkMode", "--network"), ("IpcMode", "--ipc"), ("PidMode", "--pid"), ("UTSMode", "--uts")):
        v = h.get(k) or ""
        if v not in skip[k]:
            a += [flag, v]
    if (h.get("IpcMode") or "") != "host" and h.get("ShmSize") and h["ShmSize"] != 67108864:
        a += ["--shm-size", str(h["ShmSize"])]
    if (h.get("Runtime") or "runc") != "runc":
        a += ["--runtime", h["Runtime"]]
    if h.get("Privileged"):
        a.append("--privileged")
    if h.get("Init"):
        a.append("--init")
    for key, flag in (("CapAdd", "--cap-add"), ("CapDrop", "--cap-drop"), ("SecurityOpt", "--security-opt"),
                      ("GroupAdd", "--group-add"), ("ExtraHosts", "--add-host")):
        for x in h.get(key) or []:
            a += [flag, x]
    for u in h.get("Ulimits") or []:
        a += ["--ulimit", "%s=%s:%s" % (u["Name"], u["Soft"], u["Hard"])]
    if h.get("Memory"):
        a += ["--memory", str(h["Memory"])]
    if h.get("NanoCpus"):
        a += ["--cpus", str(h["NanoCpus"] / 1e9)]
    if h.get("CpusetCpus"):
        a += ["--cpuset-cpus", h["CpusetCpus"]]
    for r in h.get("DeviceRequests") or []:
        if ["gpu"] in (r.get("Capabilities") or []):
            if r.get("DeviceIDs"):
                a += ["--gpus", "device=" + ",".join(r["DeviceIDs"])]
            else:
                a += ["--gpus", "all" if r.get("Count") == -1 else str(r.get("Count"))]
    have = set()
    for d in h.get("Devices") or []:
        have.add(d["PathOnHost"])
        a += ["--device", "%s:%s:%s" % (d["PathOnHost"], d["PathInContainer"], d.get("CgroupPermissions") or "rwm")]
    for d in devs:
        if d not in have:
            a += ["--device", d]
    targets = set()
    for b in h.get("Binds") or []:
        a += ["-v", b]
        parts = b.split(":")
        if len(parts) > 1:
            targets.add(parts[1])
    for m in h.get("Mounts") or []:
        s = ["type=" + m["Type"], "src=" + m["Source"], "dst=" + m["Target"]]
        if m.get("ReadOnly"):
            s.append("readonly")
        sub = (m.get("VolumeOptions") or {}).get("Subpath")
        if sub:
            s.append("volume-subpath=" + sub)
        if m["Type"] not in ("volume", "bind"):
            raise SystemExit("mount type %s at %s not handled" % (m["Type"], m["Target"]))
        a += ["--mount", ",".join(s)]
        targets.add(m["Target"])
    missing = [m["Destination"] for m in c.get("Mounts") or [] if m["Destination"] not in targets]
    if missing:
        raise SystemExit("mounts not reproduced (anonymous volumes?): " + " ".join(missing))
    a.append(img)
    return a


def main():
    name, img, devs = sys.argv[1], sys.argv[2], sys.argv[3].split()
    c = json.load(sys.stdin)[0]
    try:
        a = build(c, name, img, devs)
    except SystemExit as e:
        print("# ERROR: %s" % e)
        return 1
    print("# generated %s from docker inspect %s (image %s); env, command, entrypoint, user and working dir come from "
          "the committed image" % (__import__("time").strftime("%F %T"), c["Name"].lstrip("/"), c["Config"].get("Image")))
    print(" ".join(shlex.quote(x) for x in a))
    return 0


if __name__ == "__main__":
    sys.exit(main())
