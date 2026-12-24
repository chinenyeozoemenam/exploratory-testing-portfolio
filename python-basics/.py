test_cases = [
    ("chinenye", "python123"),
    ("chinenye", "wrong123"),
    ("wronguser", "python123")
]

passed_tests = 0
failed_tests = 0

for username, password in test_cases:
    if username == "chinenye" and password == "python123":
        print("Login Passed")
        passed_tests = passed_tests + 1
    else:
        print("Login Failed")
        failed_tests = failed_tests + 1

print("Total Passed:", passed_tests)
print("Total Failed:", failed_tests)
total_tests = passed_tests + failed_tests

pass_rate = (passed_tests / total_tests) * 100

print("Total Tests:", total_tests)
print(f"Pass Rate: {pass_rate:.2f}%")
