from incomplete_main import find_errors

run_cases = [
    (("INFO: System started", "WARNING: Low memory", "ERROR: Connection failed"), [(3, "ERROR: Connection failed")]),
]

submit_cases = run_cases + [
    (["ERROR: System corrupted"], [(1, "ERROR: System corrupted")]),
    (("INFO: System started", "ERROR: No memory remaining", "ERROR: Connection failed"), [(2, "ERROR: No memory remaining"), (3, "ERROR: Connection failed")]),
    (("INFO: System started", "INFO: 10mb remaining", "INFO: Connection started", "INFO: Waiting clients request", "ERROR: Malformed request"), [(5, "ERROR: Malformed request")]),
]


def test(items, expected_output):
    print("---------------------------------")
    print(f"Inputs: {items}")
    print(f"Expected:  {expected_output}")
    result = find_errors(items)
    print(f"Actual: {result}")
    if result == expected_output:
        print("Pass")
        return True
    print("Fail")
    return False


def main():
    passed = 0
    failed = 0
    skipped = len(submit_cases) - len(test_cases)
    for test_case in test_cases:
        correct = test(*test_case)
        if correct:
            passed += 1
        else:
            failed += 1
    if failed == 0:
        print("============= PASS ==============")
    else:
        print("============= FAIL ==============")
    if skipped > 0:
        print(f"{passed} passed, {failed} failed, {skipped} skipped")
    else:
        print(f"{passed} passed, {failed} failed")


test_cases = submit_cases
if "__RUN__" in globals():
    test_cases = run_cases

main()
