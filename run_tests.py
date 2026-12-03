from logic_ops import my_and, my_or, my_not, my_implies, evaluate
import importlib.util

# I-load ang EXPR gikan sa IT405_A01_2310163-2.py
spec = importlib.util.spec_from_file_location("param_file", "IT405_A01_2310163-2.py")
param_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(param_mod)
EXPR = param_mod.EXPR

print("=== STEP 3: TRUTH TABLES ===")
for a in [False, True]:
    for b in [False, True]:
        print(f"my_and({a}, {b}) -> {my_and(a, b)}")

for a in [False, True]:
    for b in [False, True]:
        print(f"my_or({a}, {b}) -> {my_or(a, b)}")

for a in [False, True]:
    print(f"my_not({a}) -> {my_not(a)}")

for a in [False, True]:
    for b in [False, True]:
        print(f"my_implies({a}, {b}) -> {my_implies(a, b)}")

print("\n=== STEP 5: EVALUATE TESTS (6+ EXPRESSIONS) ===")
tests = [
    ("and", True, False),
    ("or", False, True),
    ("not", True),
    ("implies", True, False),
    ("implies", False, False),
    ("and", ("or", False, True), ("not", False)),
    EXPR,
]

for i, t in enumerate(tests, 1):
    print(f"Test {i}: {t} => {evaluate(t)}")

print("\n=== STEP 6/7: SHORT-CIRCUIT TEST ===")
try:
    bad_expr = ("or", True, ("and", 1 / 0, False))
    print(evaluate(bad_expr))
except Exception as e:
    print(f"Error type: {type(e).__name__}")
    print(f"Error message: {e}")