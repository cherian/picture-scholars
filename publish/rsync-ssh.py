#!/usr/bin/env python3
"""SSH transport with a 60-second bound on the first rsync protocol byte.

Rsync can start its own idle timer late while waiting for the initial greeting.
After that greeting, rsync's --timeout handles idle transfers; there is no limit
on the total duration of a transfer that is making progress.
"""
import os
import select
import signal
import subprocess
import sys
import time


def run_ssh(args, startup_timeout=60):
    child = subprocess.Popen(["ssh", *args], stdout=subprocess.PIPE,
                             bufsize=0, start_new_session=True)

    def interrupted(signum, _frame):
        raise SystemExit(128 + signum)

    signals = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP, signal.SIGUSR1)
    previous = {sig: signal.signal(sig, interrupted) for sig in signals}
    deadline = time.monotonic() + startup_timeout
    parent = os.getppid()
    greeted = False
    try:
        while True:
            if os.getppid() != parent:
                return 1
            wait = 1 if greeted else max(0, min(1, deadline - time.monotonic()))
            ready, _, _ = select.select([child.stdout], [], [], wait)
            if not ready:
                if not greeted and time.monotonic() >= deadline:
                    print(f"SSH/rsync startup timeout after {startup_timeout:g} seconds", file=sys.stderr)
                    return 124
                continue
            data = os.read(child.stdout.fileno(), 65536)
            if not data:
                return child.wait()
            greeted = True
            # ssh can make the socket it shares with us non-blocking, so a full
            # buffer means wait for rsync to read, not fail.
            while data:
                try:
                    data = data[os.write(sys.stdout.fileno(), data):]
                except BlockingIOError:
                    if os.getppid() != parent:
                        return 1
                    select.select([], [sys.stdout.fileno()], [], 1)
    except BrokenPipeError:
        return 1
    finally:
        # Kill the dedicated SSH group, including any local proxy subprocess.
        try:
            os.killpg(child.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        try:
            child.wait(timeout=1)
        except subprocess.TimeoutExpired:
            os.killpg(child.pid, signal.SIGKILL)
            child.wait()
        child.stdout.close()
        for sig, handler in previous.items():
            signal.signal(sig, handler)


if __name__ == "__main__":
    sys.exit(run_ssh(sys.argv[1:]))
