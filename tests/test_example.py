import unittest

from dependenciesandcasingreproduction.example import hello


class MyTests(unittest.TestCase):
    def test_hello(self):
        assert hello() == "Hello from dependenciesandcasingreproduction!"


if __name__ == "__main__":
    unittest.main()
