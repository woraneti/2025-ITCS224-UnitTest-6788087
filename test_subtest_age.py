import unittest
from age import categorize_by_age

class TestCategorizeByAgeSubTest(unittest.TestCase):

    def test_child(self):
        for age in range(0, 10):
            with self.subTest(age=age):
                print(f"{age} is considered as a child.")
                self.assertEqual(categorize_by_age(age), "Child")

    def test_adult(self):
        for age in range(19, 66):
            with self.subTest(age=age):
                print(f"{age} is considered as an adult.")
                self.assertEqual(categorize_by_age(age), "Adult")

    def test_golden_age(self):
        for age in range(66, 151):
            with self.subTest(age=age):
                print(f"{age} is considered as a golden age.")
                self.assertEqual(categorize_by_age(age), "Golden age")
                
if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestCategorizeByAgeSubTest)
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)