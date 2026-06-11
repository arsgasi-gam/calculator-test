import unittest
from calc import *


class ExecuteTestCase(unittest.TestCase):
    def test_execute_available(self):
        app = Calculator()
        try:
            app.execute("2 + 3")
        except AttributeError:
            self.fail("function execute doesn't exist")

    def test_addition(self):
        app = Calculator()
        self.assertEqual(app.execute("2 + 3"), 5)
        self.assertEqual(app.execute("-2 + 3"), 1)
        self.assertEqual(app.execute("2 + -3"), -1)
        self.assertEqual(app.execute("-2 + -3"), -5)

    def test_subtraction(self):
        app = Calculator()
        self.assertEqual(app.execute("2 - 3"), -1)
        self.assertEqual(app.execute("-2 - 3"), -5)
        self.assertEqual(app.execute("2 - -3"), 5)
        self.assertEqual(app.execute("-2 - -3"), 1)

    def test_multiplication(self):
        app = Calculator()
        self.assertEqual(app.execute("2 * 3"), 6)
        self.assertEqual(app.execute("-2 * 3"), -6)
        self.assertEqual(app.execute("2 * -3"), -6)
        self.assertEqual(app.execute("-2 * -3"), 6)

    def test_division(self):
        app = Calculator()
        self.assertEqual(app.execute("6 / 3"), 2)
        self.assertEqual(app.execute("-6 / 3"), -2)
        self.assertEqual(app.execute("6 / -3"), -2)
        self.assertEqual(app.execute("-6 / -3"), 2)


class InputTestCase(unittest.TestCase):
    def test_availible_input(self):
        app = Calculator()
        try:
            app.input("2 + 3")
        except AttributeError:
            self.fail("function input doesn't exist")

    def test_valid(self):
        app = Calculator()
        self.assertEqual(app.input("2 + 3"), [2, "+", 3])
        self.assertEqual(app.input("-2 - 3"), [-2, "-", 3])
        self.assertEqual(app.input("2 * -3"), [2, "*", -3])
        self.assertEqual(app.input("-2 / -3"), [-2, "/", -3])

    def test_invalid(self):
        app = Calculator()
        with self.assertRaises(ValueError):
            app.input("a b")
        with self.assertRaises(TypeError):
            app.input("a + b")
        with self.assertRaises(TypeError):
            app.input("1.1 + 2.3")
        with self.assertRaises(TypeError):
            app.input("-7a + 6.7")
        with self.assertRaises(ValueError):
            app.input("2 % 2")
        with self.assertRaises(ZeroDivisionError):
            app.input("1 / 0")




if __name__ == '__main__':
    unittest.main()
