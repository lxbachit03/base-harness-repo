"""A fresh single-member replica set with loopback access, temporary keys and ephemeral data."""
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import time

IMAGE = "mongo@sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c"
BOOT = """set -eu
umask 077
printf '%s\\n' "$INTERNAL_KEY" > /key/replica
chown mongodb:mongodb /key/replica
unset INTERNAL_KEY
exec /usr/local/bin/docker-entrypoint.sh mongod --bind_ip_all --replSet rs0 --keyFile /key/replica --setParameter transactionLifetimeLimitSeconds=5
"""
INIT = """const admin=db.getSiblingDB('admin');
if(!admin.auth('observer',process.env.MONGO_INITDB_ROOT_PASSWORD)) quit(2);
const ans=rs.initiate({_id:'rs0',members:[{_id:0,host:'localhost:27017'}]});
if(!ans.ok) quit(3);
for(let i=0;i<150;i++){
 if(admin.runCommand({hello:1}).isWritablePrimary) quit(0);
 sleep(100);
}
quit(4);"""


def docker(*args, env=None):
    result = subprocess.run(["docker", *args], capture_output=True, text=True, timeout=90, env=env)
    if result.returncode:
        raise RuntimeError("Docker " + args[0] + " exited " + str(result.returncode))
    return result.stdout.strip()


def observe(out):
    password = secrets.token_hex(32)
    cid = docker("run", "--rm", "--detach", "--pull=never", "--tmpfs", "/data/db:rw",
                 "--tmpfs", "/data/configdb:rw", "--tmpfs", "/key:rw",
                 "--publish", "127.0.0.1::27017", "--entrypoint", "/bin/bash",
                 "-e", "MONGO_INITDB_ROOT_USERNAME=observer", "-e", "MONGO_INITDB_ROOT_PASSWORD",
                 "-e", "INTERNAL_KEY", IMAGE, "-c", BOOT,
                 env={**os.environ, "MONGO_INITDB_ROOT_PASSWORD":password, "INTERNAL_KEY":secrets.token_hex(48)})
    if not re.fullmatch("[0-9a-f]{64}", cid):
        raise ValueError("unexpected container ID")
    try:
        binding = docker("port", cid, "27017/tcp")
        if not re.fullmatch(r"127\.0\.0\.1:\d+", binding):
            raise ValueError("unexpected port binding")
        for _ in range(65):
            if docker("exec", cid, "cat", "/proc/1/comm") == "mongod":
                break
            time.sleep(0.4)
        else:
            raise TimeoutError("MongoDB initialization")
        time.sleep(0.45)
        docker("exec", cid, "mongosh", "--quiet", "--eval", INIT)
        run = subprocess.run(["dotnet", "--roll-forward", "Major", "bin/Release/net8.0/Observer.dll",
                              binding.split(":")[-1]], cwd=out/"Observer", text=True, capture_output=True,
                             input=password+"\n", timeout=255)
        if run.returncode:
            raise RuntimeError(run.stderr.replace(password, "<redacted>")[:1550])
        return json.loads(run.stdout)
    finally:
        docker("rm", "-f", cid)


if __name__ == "__main__":
    print(len(observe(Path(__file__).resolve().parent)), "workloads")
