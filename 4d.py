import unittest

def tambah(a,b):
    return a+b

def kurang(a,b):
    return a-b

def kali(a,b):
    return a*b

def bagi(a,b):
    return a/b


# Unit test
class TestKalkulator(unittest.TestCase):

    def test_tambah(self):
        self.assertEqual(tambah(2,3),5)

    def test_kurang(self):
        self.assertEqual(kurang(5,3),2)

    def test_kali(self):
        self.assertEqual(kali(3,4),12)

    def test_bagi(self):
        self.assertEqual(bagi(8,2),4)


if __name__ == "__main__":
    unittest.main()