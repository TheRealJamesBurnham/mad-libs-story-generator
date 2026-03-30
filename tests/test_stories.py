"""
Mad Libs tests — python tests/test_stories.py
"""
import sys, os, unittest.mock as mock
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
passed=0; failed=0
def test(n,r):
    global passed,failed
    if r: print(f"  [PASS] {n}"); passed+=1
    else: print(f"  [FAIL] {n}"); failed+=1
def safe(fn,*args):
    try: return fn(*args)
    except NotImplementedError as e: print(f"\n  [SKIP] {e}\n"); return None
from stories import get_words, build_adventure, build_mystery, build_sci_fi

REQUIRED_KEYS = ["noun","verb","adjective","plural_noun","name","place","number","animal","food","body_part"]
SAMPLE = {"noun":"rocket","verb":"stumbled","adjective":"wobbly","plural_noun":"penguins",
          "name":"Professor Crumble","place":"the cheese factory","number":"7",
          "animal":"platypus","food":"spaghetti","body_part":"kneecap"}

print("\n--- Student 1: get_words() ---")
fake_inputs = ["rocket","stumbled","wobbly","penguins","Professor Crumble",
               "the cheese factory","7","platypus","spaghetti","kneecap"]
with mock.patch("builtins.input", side_effect=fake_inputs):
    r = safe(get_words)
if r:
    test("Returns a dict",                    isinstance(r, dict))
    test("Has exactly 10 keys",               len(r) == 10)
    test("Has all required keys",             all(k in r for k in REQUIRED_KEYS))
    test("All values are non-empty strings",  all(isinstance(v,str) and v.strip() for v in r.values()))
    test("noun value matches input",          r.get("noun") == "rocket")
    test("name value matches input",          r.get("name") == "Professor Crumble")
    test("number value matches input",        r.get("number") == "7")

print("\n--- Student 2: build_adventure() ---")
r = safe(build_adventure, SAMPLE)
if r:
    test("Returns a string",                  isinstance(r, str))
    test("String is not empty",               len(r.strip()) > 0)
    test("Story is at least 50 characters",   len(r) >= 50)
    test("Contains all 10 words",             all(SAMPLE[k] in r for k in REQUIRED_KEYS))
    test("Contains name 'Professor Crumble'", "Professor Crumble" in r)
    test("Contains place 'cheese factory'",   "cheese factory" in r)
    test("Contains animal 'platypus'",        "platypus" in r)

print("\n--- Student 3: build_mystery() ---")
r = safe(build_mystery, SAMPLE)
if r:
    test("Returns a string",                  isinstance(r, str))
    test("String is not empty",               len(r.strip()) > 0)
    test("Story is at least 50 characters",   len(r) >= 50)
    test("Contains all 10 words",             all(SAMPLE[k] in r for k in REQUIRED_KEYS))
    test("Contains name 'Professor Crumble'", "Professor Crumble" in r)
    test("Contains noun 'rocket'",            "rocket" in r)
    test("Contains food 'spaghetti'",         "spaghetti" in r)

print("\n--- Student 4: build_sci_fi() ---")
r = safe(build_sci_fi, SAMPLE)
if r:
    test("Returns a string",                  isinstance(r, str))
    test("String is not empty",               len(r.strip()) > 0)
    test("Story is at least 50 characters",   len(r) >= 50)
    test("Contains all 10 words",             all(SAMPLE[k] in r for k in REQUIRED_KEYS))
    test("Contains name 'Professor Crumble'", "Professor Crumble" in r)
    test("Contains place 'cheese factory'",   "cheese factory" in r)
    test("Contains number '7'",               "7" in r)

print(f"\n{'='*44}")
print(f"  Results: {passed} passed, {failed} failed")
if failed==0 and passed>0: print("  All tests passed! Ready for Pull Request.")
elif passed==0:             print("  Implement your function first.")
else:                       print("  Fix failing tests before Pull Request.")
print(f"{'='*44}\n")
