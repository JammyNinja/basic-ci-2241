# pylint: disable-all

import unittest

class TestSample(unittest.TestCase):
    def test_sample(self):
        # We are simply checking whether 42==42!
        self.assertEqual(42, 42)

    # def test_my_code(self):
        #import your function
        # my_result = myfunc(test_input)
        # desired_result = 1
        # #check the result
        # self.assertEqual(my_result, desired_result)
