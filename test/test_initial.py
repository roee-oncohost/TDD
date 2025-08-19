import unittest
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from mymodule import *

class TestInitial(unittest.TestCase):
    def test_double(self):
        self.assertTrue(double(2) == 4)
    def test_double_negative(self):
        self.assertTrue(double(-3) == -6)

    def test_divide(self):
        self.assertTrue(divide(6, 3) == 2)
        self.assertTrue(divide(5, 2) == 2.5)
        self.assertTrue(divide(5, -2) == -2.5)

    def test_divide_by_zero(self):
        # divide(3, 0)
        with self.assertRaises(ZeroDivisionError):
            divide(3, 0)

if __name__ == '__main__':
    unittest.main()
    # print(f'{os.getcwd()}')
    # print('hi')