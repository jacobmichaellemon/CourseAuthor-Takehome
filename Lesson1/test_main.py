from incomplete_main import transform_and_filter

run_cases = [
    (['cabbage', 'dragon dagger', 'dragon scimitar', 'santa hat', 'twisted bow'], ['DRAGON DAGGER', 'DRAGON SCIMITAR']),
]

submit_cases = run_cases + [
    ([], []),
    (['black bead', 'red bead', 'yellow bead', 'white bead'], []),
    (["dragon full helm", "dragon square shield", "black full helm", "dragon dagger poison plus", "dragon scimitar"], ["DRAGON FULL HELM", "DRAGON SQUARE SHIELD", "DRAGON DAGGER POISON PLUS", 'DRAGON SCIMITAR'])
]


def test(items, expected_output):
    print("---------------------------------")
    print(f"Inputs: {items}")
    print(f"Expected:  {expected_output}")
    result = transform_and_filter(items)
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
