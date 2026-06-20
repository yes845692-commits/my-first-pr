def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다.")
    return a / b


def run_tests():
    passed = 0
    failed = 0

    tests = [
        ("add(2, 3) == 5",              add(2, 3) == 5),
        ("add(-1, 1) == 0",             add(-1, 1) == 0),
        ("add(0, 0) == 0",              add(0, 0) == 0),
        ("subtract(10, 4) == 6",        subtract(10, 4) == 6),
        ("subtract(0, 5) == -5",        subtract(0, 5) == -5),
        ("multiply(3, 4) == 12",        multiply(3, 4) == 12),
        ("multiply(-2, 3) == -6",       multiply(-2, 3) == -6),
        ("multiply(0, 100) == 0",       multiply(0, 100) == 0),
        ("divide(10, 2) == 5.0",        divide(10, 2) == 5.0),
        ("divide(7, 2) == 3.5",         divide(7, 2) == 3.5),
        ("divide(-9, 3) == -3.0",       divide(-9, 3) == -3.0),
    ]

    for name, result in tests:
        status = "PASS" if result else "FAIL"
        print(f"  [{status}] {name}")
        if result:
            passed += 1
        else:
            failed += 1

    # divide by zero raises ValueError
    try:
        divide(1, 0)
        print("  [FAIL] divide(1, 0) should raise ValueError")
        failed += 1
    except ValueError:
        print("  [PASS] divide(1, 0) raises ValueError")
        passed += 1

    print(f"\n결과: {passed} passed, {failed} failed")


if __name__ == "__main__":
    print("=== Python 함수 테스트 ===\n")
    run_tests()
