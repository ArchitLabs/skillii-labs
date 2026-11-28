# A benchmark score is a pass rate: the tasks passed, out of one fixed set of tasks.
# Plain Python: nothing to install, no network, no key. The output is the same on every run.
import time

# the fixed set: five tasks, each with its own tests, as (input, expected answer)
TASKS = [
    ("add", [((2, 3), 5), ((-1, 1), 0)]),
    ("largest", [(([3, 9, 4],), 9), (([-5, -2],), -2)]),
    ("reverse", [(("abc",), "cba"), (("",), "")]),
    ("is_even", [((4,), True), ((7,), False)]),
    ("count_a", [(("banana",), 3), (("sky",), 0)]),
]

# two submissions: one answer (a small function) for each task
A = {"add": lambda a, b: a + b, "largest": lambda xs: max(xs),
     "reverse": lambda s: s[::-1] if s else None,
     "is_even": lambda n: n % 2 == 0, "count_a": lambda s: s.count("an")}
B = {"add": lambda a, b: a + b, "largest": lambda xs: xs[-1],
     "reverse": lambda s: s[::-1],
     "is_even": lambda n: n > 0, "count_a": lambda s: s.count("a")}

def passes(answer, tests):  # a task counts only if every one of its tests passes
    return all(answer(*args) == want for args, want in tests)

def word(ok):
    return "pass" if ok else "fail"

passed = {"A": 0, "B": 0}
print("task      A     B")
for name, tests in TASKS:
    time.sleep(0.4)  # a short pause, so each task prints on its own
    a, b = passes(A[name], tests), passes(B[name], tests)
    passed["A"] += a
    passed["B"] += b
    print(f"{name:<9} {word(a):<5} {word(b)}")
time.sleep(0.4)
for label, n in passed.items():  # the score: tasks passed, out of the whole fixed set
    print(f"score {label}: {n} of {len(TASKS)} tasks passed = {n / len(TASKS):.0%}")
