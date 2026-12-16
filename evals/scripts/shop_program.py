"""The shop program of an attempt's arm, `scripts/shop` of its plugin, run as a program in the attempt's checkout with
the attempt's environment: nothing of it is imported. Each request is a process group of its own, so that ending it
(`ended`) ends every agent it started; `stop` ends every one running and starts no other."""
import contextlib
import json
import os
import signal
import subprocess
import sys
import threading

import prepare

RUNNING, STOP = set(), threading.Event()


def shop(place, *words, timeout=900):
    """The envelope a request of the attempt's shop program answers; one that answers none is a fault, one given no
    answer in `timeout` seconds is ended and TimedOut, and one stopped by `stop` is KeyboardInterrupt."""
    if STOP.is_set():
        raise KeyboardInterrupt
    process = subprocess.Popen([sys.executable, str(place.plugin / "scripts" / "shop"), *words, "--json"],
                               cwd=place.notes, env=prepare.environment(place.env), stdin=subprocess.DEVNULL,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
    RUNNING.add(process)
    try:
        out, err = process.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        ended(process)
        raise prepare.TimedOut("shop %s: no answer in %d s" % (" ".join(words), timeout)) from None
    finally:
        RUNNING.discard(process)
    if STOP.is_set():
        raise KeyboardInterrupt
    try:
        return json.loads(out)
    except ValueError:
        raise prepare.Fault("shop %s: %s" % (" ".join(words), ((err or out).strip()[-400:]) or "no answer")) from None


def ended(process):
    """The process and every process it started ended, and waited for."""
    with contextlib.suppress(ProcessLookupError):
        os.killpg(process.pid, signal.SIGTERM)
    with contextlib.suppress(subprocess.TimeoutExpired):
        process.communicate(timeout=30)
        return
    with contextlib.suppress(ProcessLookupError):
        os.killpg(process.pid, signal.SIGKILL)
    process.communicate()


def stop():
    """Every shop program the evaluation runs ended, and no other started."""
    STOP.set()
    for process in list(RUNNING):
        ended(process)
