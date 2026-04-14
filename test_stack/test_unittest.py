import unittest

from main.Stack import Stack
class TestStack(unittest.TestCase):
    def setUp(self):
       self.stack_obj = Stack(stack_size=4)

    def test_01_1_push(self):
        """
        Тест для проверки добавления элемента в стек, и сравниваем с вершиной
        """
        self.stack_obj.push(42)
        self.assertEqual(self.stack_obj.top.data, 42)

    def test_01_2_push(self):
        """
        Тест для проверки, переполнение стека
        """
        for i in range(4):
            self.stack_obj.push(i)
        self.assertEqual(self.stack_obj.push(5), "Стэк переполнен")

    def test_02_1_pop(self):
        """
        Тест для удаления элемента из стека, и переназначение вершины
        """
        for i in range(4):
            self.stack_obj.push(i)
        self.assertEqual(self.stack_obj.pop(), 3)
        self.assertEqual(self.stack_obj.top.data, 2)

    def test_02_2_pop(self):
        self.assertEqual(self.stack_obj.pop(), "Стэк пуст")