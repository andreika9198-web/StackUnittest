import unittest

from main.Stack import Stack
class TestStack(unittest.TestCase):
    def setUp(self):
       self.stack_obj = Stack(stack_size=4)

    def test_01_1_push(self):
        self.stack_obj.push(42)
        self.assertEqual(self.stack_obj.top.data, 42)

    def test_01_2_push(self):
        for i in range(4):
            self.stack_obj.push(i)
        self.assertEqual(self.stack_obj.push(5), "Стэк переполнен")
