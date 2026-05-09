import unittest
from check_pwd import check_pwd


class TestCase(unittest.TestCase):

    def test1(self):
        input = ''
        self.assertFalse(check_pwd(input))

    def test2(self):
        input = 'A2z_000'
        self.assertFalse(check_pwd(input))


if __name__ == "__main__":
    unittest.main()
