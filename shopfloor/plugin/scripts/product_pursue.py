"""The goal run of a job (product r143-r147, r154, r164, r165, i1696, i1694, i1717; decisions 0219, 0220),
product.pursue's graph in the product's shop, run in the mode the person chooses, `involved` by default, so that the
behaviour of each entry use case is the person's unless they delegate it, with no person node: the job and each
slice of it whose status is `open` set to that mode, then a slice run (product_run) for each slice of the job whose
status is `open`, every one that waits for no earlier slice at once (r143), each other one once each of its
earlier slices is closed (r144, product_slice's `waits_for`); the run ends done once no slice of the job is `open`
(r145, r147: at once for a job with none), and refused naming each slice whose run ended open (r146), once every
slice that can still run has run: a slice after one that ended open never runs. A slice left open that waits for an
earlier slice no run closes ends the run refused naming it.

The slice runs are threads of this process, each closing its slice under product_run's lock. The run of a slice and
where each step is said are the caller's to give, product_run's `run` and print by default."""
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait

import product_run
import product_slice
import product_store
from plumbing.shop_refused import Refused
from product_use_case import change

DEFAULT_MODE = "involved"


def ready(product, job, closed, started):
    """The slices of the job `job` whose status is `open`, not run yet in this goal run, that wait for no earlier
    slice; a slice among `closed` counts as closed."""
    slices = product.get("slices", {})
    return [s for s in product_slice.of_job(product, job) if s not in started and s not in closed
            and slices[s].get("status") == "open" and not product_slice.waits_for(product, s, closed)]


def pursue(root, job, run=None, said=print, mode=DEFAULT_MODE):
    """The goal run of the job `job` to its end, the job and each open slice of it set to `mode` first (r154, r164, r165):
    the job, else refused naming each slice whose run ended open."""
    product = product_store.read(root)
    if job not in product.get("jobs", {}):
        raise Refused("{names} %s is no job of the product: spec job declares one" % job,
                      reason="job outside the product", names=["parameter:job"])
    change(root, "spec pursue: %s %s" % (job, mode), product_slice.mode_job, job, mode)
    said("the goal run of %s is %s, and each open slice of it" % (job, mode))
    run = run or (lambda at, ident: product_run.run(at, ident, said=said))
    closed, started, ended = set(), set(), {}
    with ThreadPoolExecutor(max_workers=max(len(product_slice.of_job(product, job)), 1)) as pool:
        running = {}
        while True:
            for ident in ready(product_store.read(root), job, closed, started):
                said("the goal run of %s runs the slice %s" % (job, ident))
                started.add(ident)
                running[pool.submit(run, root, ident)] = ident
            if not running:
                break
            finished, _ = wait(running, return_when=FIRST_COMPLETED)
            for future in finished:
                ident = running.pop(future)
                try:
                    future.result()
                    closed.add(ident)
                    said("the goal run of %s: the slice %s is closed" % (job, ident))
                except Refused as why:
                    ended[ident] = why
                    said("the goal run of %s: the slice %s ends its run open: %s" % (job, ident, why))
    if ended:
        raise Refused("{names}: the goal run of %s ends open, each slice's run ending open: %s" % (
            job, "; ".join("%s: %s" % (s, why) for s, why in sorted(ended.items()))),
            reason="slice run refused", names=["slice:%s" % s for s in sorted(ended)])
    product = product_store.read(root)
    left = [s for s in product_slice.of_job(product, job)
            if s not in closed and product["slices"][s].get("status") == "open"]
    if left:      # an earlier slice the product no longer holds: never closed, so its later slice never runs
        raise Refused("{names}: the goal run of %s ends open, these slices waiting for an earlier slice that never "
                      "closes" % job, reason="slice waiting", names=["slice:%s" % s for s in left])
    said("the goal run of %s is done: no slice of it is open" % job)
    return job
