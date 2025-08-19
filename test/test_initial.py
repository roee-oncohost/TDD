import unittest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from mymodule import double

class TestInitial(unittest.TestCase):
    def test_double(self):
        self.assertTrue(double(2) == 4)

if __name__ == '__main__':
    unittest.main()
