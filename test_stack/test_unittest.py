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
        """
        #Тест для удаления элемента из пустого стека
        """
        self.assertEqual(self.stack_obj.pop(), "Стэк пуст")

    def test_03_1_is_empty(self):
        """
        Тест для проверки, является ли стек пустым. Стек заполнен данными
        """
        self.stack_obj.push(1)
        self.assertEqual(self.stack_obj.is_empty(), False)

    def test_03_2_is_empty(self):
        """
        Тест для проверки, является ли стек пустым. Стек данных пуст
        """
        self.assertEqual(self.stack_obj.is_empty(), True)

    def test_04_01_if_full(self):
        """
        Тест для проверки, является ли стек полностью заполненным
        Стек данных полностью заполнен данными
        """
        for i in range(4):
            self.stack_obj.push(i)
        self.assertEqual(self.stack_obj.is_full(), True)

    def test_04_02_if_full(self):
        """
        Тест для проверки, является ли стек полностью заполненным
        Стек данных пуст
        """
        self.assertEqual(self.stack_obj.is_full(), False)


    def test_05_01_clear_stack(self):
        """
        Тест для проверки удаление всех данных стека.
        """
        for i in range(4):
            self.stack_obj.push(i)
        self.assertEqual(self.stack_obj.clear_stack(), None)

    def test_06_01_get_data(self):
        """
        Тест для проверки возращение данных по индексу, и проверка
        находиться ли индекс в не диапазона
        """
        for i in range(4):
            self.stack_obj.push(i)
        self.assertEqual(self.stack_obj.get_data(0),3)
        self.assertEqual(self.stack_obj.get_data(4), "Out of range")

    def test_07_01_size_stack(self):
        """
        Тест для подсчета количество элементов в стеке
        """
        for i in range(4):
            self.stack_obj.push(i)
        self.assertEqual(self.stack_obj.size_stack(), 4)

    def test_08_01_counter_int(self):
        """
         Тест для подсчета количество целых чисел в стеке
        """
        self.stack_obj.push(1)
        self.stack_obj.push('str')
        self.stack_obj.push(2)
        self.stack_obj.push('str')
        self.assertEqual(self.stack_obj.counter_int(), 2)