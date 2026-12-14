import sys
import os
import json
import unittest

# Get the application directory
app_path = os.path.abspath(sys.argv[1])

# Add application directory to Python path
sys.path.insert(0, app_path)

from calculator import add, subtract, multiply, divide


class CalculatorTests(unittest.TestCase):

    def test_add_positive(self):
        self.assertEqual(add(10, 5), 15)

    def test_add_negative(self):
        self.assertEqual(add(-10, -5), -15)

    def test_subtract(self):
        self.assertEqual(subtract(10, 5), 5)

    def test_subtract_negative(self):
        self.assertEqual(subtract(5, 10), -5)

    def test_multiply(self):
        self.assertEqual(multiply(10, 5), 50)

    def test_multiply_zero(self):
        self.assertEqual(multiply(10, 0), 0)

    def test_divide(self):
        self.assertEqual(divide(10, 5), 2)

    def test_divide_decimal(self):
        self.assertEqual(divide(5, 2), 2.5)

    def test_divide_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_add_zero(self):
        self.assertEqual(add(10, 0), 10)


# Load all test cases
suite = unittest.defaultTestLoader.loadTestsFromTestCase(
    CalculatorTests
)

# Execute test cases
result = unittest.TextTestRunner(verbosity=2).run(suite)

# Calculate evaluation score
total = result.testsRun
failed = len(result.failures) + len(result.errors)
passed = total - failed

score = int((passed / total) * 100) if total else 0

status = "PASS" if score >= 70 else "FAIL"

# Generate evaluation report
report = {
    "total_tests": total,
    "passed_tests": passed,
    "failed_tests": failed,
    "score": score,
    "threshold": 70,
    "status": status
}

# Save report in JSON format
with open("evaluation_report.json", "w") as file:
    json.dump(report, file, indent=4)

# Display evaluation summary
print("\n========== EVALUATION REPORT ==========")
print("Total Tests:", total)
print("Passed Tests:", passed)
print("Failed Tests:", failed)
print("Evaluation Score:", score)
print("Required Score: 70")
print("Final Status:", status)
print("=======================================")

# Return exit code based on evaluation
sys.exit(0 if score >= 70 else 1)