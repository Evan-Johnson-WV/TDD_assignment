import unittest
from check_pwd import check_pwd


class TestCase(unittest.TestCase):

    def test1(self):
        input = ''
        self.assertFalse(check_pwd(input))

    def test2(self):
        input = 'A2z_0000'
        self.assertTrue(check_pwd(input))

    def test3(self):
        input = 'B98--ahtb'
        self.assertTrue(check_pwd(input))

    def test4(self):
        input = 'abcd_1234_ABCD+OOOOOO'
        self.assertFalse(check_pwd(input))

    def test5(self):
        input = 'ABCDE_12345'
        self.assertFalse(check_pwd(input))

    def test6(self):
        input = 'abcde_12345'
        self.assertFalse(check_pwd(input))

    def test7(self):
        input = 'abcde_ABCDE'
        self.assertFalse(check_pwd(input))

    def test8(self):
        input = 'ABC1234abc'
        self.assertFalse(check_pwd(input))


if __name__ == "__main__":
    unittest.main()
