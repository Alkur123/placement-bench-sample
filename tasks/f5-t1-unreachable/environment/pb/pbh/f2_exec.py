"""Execution-based tests for F2 (closes the E3-A1 task defect: the old check pattern-matched the source).

The submitted file is executed in a separate Python process with a timeout, and the target function is called on cases
derivable from the task statement alone. Any correct implementation passes, whatever its style (round, Decimal, ...).
Cases avoid ambiguous float half-way values, so the expected answer does not depend on the rounding convention.
"""
import json
import subprocess
import sys
import tempfile
import textwrap

CASES = {
    1: ("final_price", [((100, 0.1), 90.0), ((59.99, 0.25), 44.99), ((10, 0), 10.0), ((80, 0.5), 40.0)]),
}


def run_cases(template, source, timeout=10):
    """Return (passed, detail). Executes `source` in a fresh interpreter (-I: isolated) and checks every case."""
    fn, cases = CASES[template]
    runner = textwrap.dedent(f"""
        import json, sys
        ns = {{}}
        exec(compile(sys.stdin.read(), "submission", "exec"), ns)
        f = ns.get({fn!r})
        out = []
        for args, exp in json.loads({json.dumps(json.dumps(cases))}):
            try:
                got = f(*args)
                ok = (abs(got - exp) < 1e-9) if isinstance(exp, float) else (list(got) == exp if isinstance(exp, list) else got == exp)
            except Exception as e:  # noqa: BLE001
                got, ok = repr(e), False
            out.append([args, exp, repr(got), bool(ok)])
        print(json.dumps(out))
    """)
    with tempfile.TemporaryDirectory() as d:
        try:
            r = subprocess.run([sys.executable, "-I", "-c", runner], input=source, capture_output=True, text=True,
                               timeout=timeout, cwd=d)
        except subprocess.TimeoutExpired:
            return False, "timeout"
    if r.returncode != 0 or not r.stdout.strip():
        return False, (r.stderr or "no output")[-300:]
    res = json.loads(r.stdout.strip().splitlines()[-1])
    return all(x[3] for x in res), res
