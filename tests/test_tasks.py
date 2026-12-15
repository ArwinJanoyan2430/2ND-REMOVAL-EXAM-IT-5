"""Run from the repository root with python -m unittest -v."""
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]


def run(script, *answers):
    """Send one value per line to a script and return its nonblank output lines."""
    result = subprocess.run(
        [sys.executable, "-I", "-B", str(ROOT / script)],
        cwd=ROOT,
        input="\n".join(map(str, answers)) + "\n",
        capture_output=True, text=True, timeout=5, errors="replace",
    )
    if result.returncode:
        raise AssertionError(f"{script} stopped with an error:\n{result.stderr[-1200:]}")
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


class Task1BugHunt(unittest.TestCase):
    def check(self, minutes, label):
        self.assertEqual(run("task1_bughunt.py", minutes), [label])

    def test_quick_minimum(self):
        self.check(1, "Quick")

    def test_quick_last(self):
        self.check(30, "Quick")

    def test_standard_first(self):
        self.check(31, "Standard")

    def test_standard_last(self):
        self.check(180, "Standard")

    def test_extended_first(self):
        self.check(181, "Extended")

    def test_extended_long(self):
        self.check(480, "Extended")


class Task2Strings(unittest.TestCase):
    A = ("  jessa ", " FLORES ", " klt-4815 ", " north lot ", " b07 ")
    B = ("rico", " DE LEON ", "abc 007", "east", "c2")
    C = ("LiZa", "sy", "A-1 2 3", " SOUTH GATE ", "a03")

    def line(self, i, first, second, third):
        for data, expected in ((self.A, first), (self.B, second), (self.C, third)):
            output = run("task2_strings.py", *data)
            self.assertEqual(output[i:i+1], [expected], f"Inputs {data}")
            if i == 3:
                self.assertEqual(len(output), 4, "Print exactly four lines.")

    def test_driver(self):
        self.line(0, "Driver: Jessa Flores", "Driver: Rico De Leon", "Driver: Liza Sy")

    def test_plate(self):
        self.line(1, "Plate: KLT4815", "Plate: ABC007", "Plate: A123")

    def test_location(self):
        self.line(2, "Location: North Lot / B07", "Location: East / C2", "Location: South Gate / A03")

    def test_ticket(self):
        self.line(3, "Ticket: JF-815", "Ticket: RD-007", "Ticket: LS-123")


class Task3Numbers(unittest.TestCase):
    A = ("PHP 32.50", 125, 100)
    B = ("PHP20", 60, 20)
    C = ("PHP 18.75", 1, 20)
    D = ("PHP20", 61, 50)

    def line(self, i, *expected_lines):
        for data, expected in zip((self.A, self.B, self.C, self.D), expected_lines):
            output = run("task3_numbers.py", *data)
            self.assertEqual(output[i:i+1], [expected], f"Inputs {data}")
            if i == 4:
                self.assertEqual(len(output), 5, "Print exactly five lines.")

    def test_duration(self):
        self.line(0, "Duration: 2h 5m", "Duration: 1h 0m", "Duration: 0h 1m", "Duration: 1h 1m")

    def test_hours_billed(self):
        self.line(1, "Hours billed: 3", "Hours billed: 1", "Hours billed: 1", "Hours billed: 2")

    def test_parking_fee(self):
        self.line(2, "Parking fee: 97.50", "Parking fee: 20.00", "Parking fee: 18.75", "Parking fee: 40.00")

    def test_paid(self):
        self.line(3, "Paid: 100.00", "Paid: 20.00", "Paid: 20.00", "Paid: 50.00")

    def test_change(self):
        self.line(4, "Change: 2.50", "Change: 0.00", "Change: 1.25", "Change: 10.00")


class Task4Conditions(unittest.TestCase):
    def check(self, inputs, discount, due, message):
        self.assertEqual(run("task4_conditions.py", *inputs), [
            f"Discount: {discount}", f"Amount due: {due}", message
        ])

    def test_student(self):
        self.check(("student", 97.50, 100), "19.50", "78.00", "Payment OK")

    def test_faculty_mixed_case(self):
        self.check((" fAcUlTy ", 120, 83), "36.00", "84.00", "Insufficient payment")

    def test_staff_rounding(self):
        self.check(("Staff", 85.42, 60), "25.63", "59.79", "Payment OK")

    def test_unrecognized_permit(self):
        self.check(("alumni", 260, 260), "0.00", "260.00", "Payment OK")

    def test_faculty_limit_exact_payment(self):
        self.check(("faculty", 180, 140), "40.00", "140.00", "Payment OK")

    def test_one_centavo_short(self):
        self.check(("visitor", 49, 48.99), "0.00", "49.00", "Insufficient payment")

    def test_student_at_limit(self):
        self.check((" STUDENT ", 200, 160), "40.00", "160.00", "Payment OK")

    def test_student_over_limit(self):
        self.check(("student", 260, 210), "40.00", "220.00", "Insufficient payment")


class Task5Receipt(unittest.TestCase):
    def test_student_partial_hour(self):
        self.assertEqual(run("task5_receipt.py", "  jessa ", " FLORES ", " klt-4815 ",
                             "PHP 32.50", 125, "student", 100), [
            "Driver: Jessa Flores", "Plate: KLT4815", "Duration: 2h 5m", "Hours billed: 3",
            "Parking fee: 97.50", "Discount: 19.50", "Amount due: 78.00",
            "Paid: 100.00", "Change: 22.00"
        ])

    def test_faculty_limit_whole_hours(self):
        self.assertEqual(run("task5_receipt.py", "rico", "de leon", "ABC 007",
                             "PHP45", 240, " FACULTY ", 150), [
            "Driver: Rico De Leon", "Plate: ABC007", "Duration: 4h 0m", "Hours billed: 4",
            "Parking fee: 180.00", "Discount: 40.00", "Amount due: 140.00",
            "Paid: 150.00", "Change: 10.00"
        ])

    def test_visitor_short_payment(self):
        self.assertEqual(run("task5_receipt.py", "liza", "SY", "abc-123",
                             "PHP 24.50", 61, "guest", 48.99), [
            "Driver: Liza Sy", "Plate: ABC123", "Duration: 1h 1m", "Hours billed: 2",
            "Parking fee: 49.00", "Discount: 0.00", "Amount due: 49.00",
            "Paid: 48.99", "Balance due: 0.01"
        ])

    def test_rounding_and_exact_payment(self):
        self.assertEqual(run("task5_receipt.py", "james", "tan", "xkl 0310",
                             "PHP42.71", 65, "Staff", 59.79), [
            "Driver: James Tan", "Plate: XKL0310", "Duration: 1h 5m", "Hours billed: 2",
            "Parking fee: 85.42", "Discount: 25.63", "Amount due: 59.79",
            "Paid: 59.79", "Change: 0.00"
        ])


if __name__ == "__main__":
    unittest.main()
