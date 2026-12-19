import unittest

from basics import add, subtract, multiply, divide, power, modulus


class TestBasics(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(6, 7), 42)

    def test_divide(self):
        self.assertEqual(divide(10, 4), 2.5)

    def test_divide_by_zero(self):
        self.assertEqual(divide(1, 0), "Error! Division by zero.")

    def test_power(self):
        self.assertEqual(power(2, 10), 1024)

    def test_modulus(self):
        self.assertEqual(modulus(10, 3), 1)
        self.assertEqual(modulus(5, 0), "Error! Modulus by zero.")


if __name__ == "__main__":
    unittest.main()
