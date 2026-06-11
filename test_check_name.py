from check_name import *
import unittest

class TestName(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(check_name("arsenii"), True)
    def test_invalid(self):
        self.assertEqual(check_name("arsenii1"), False)


class TestDivision(unittest.TestCase):
    def test_zero(self):
        with self.assertRaises(ZeroDivisionError):
            division(1,0)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            division(a=1,b="check")
    def test_valid(self):
        self.assertEqual(first=division(2,1), second=2)

text = "агпни кгпи гмгмыл"



if __name__ == '__main__':
    unittest.main()
