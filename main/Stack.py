class Node:
    """
    Узел односвязного списка для использования в стеке
    data:
        Хранимые данные
    next_node:
        Ссылка на следующий узел
    """
    def __init__(self, data, next_node=None):
        self.data = data
        self.next_node = next_node


class Stack:
    """
    Класс создан для работы со структурой данных Стек
    Помимо стандартных методов push и pop
    Используются: is_empty, is_full, clear_stack, get_data, size_stack,
    counter_int
    """
    def __init__(self, stack_size=5, top=None):
        self.stack_size = stack_size
        self.top = top  # через топ обращаемся к атрибутам ноды

    def push(self, data):
        """
        Метод для добавления в стек данные с переназначением вершины
        Данные будут добавлены только если пройдет проверку на размер стека
        :param data:
            Данные любого типа
        :return:
           возвращает строку "Стек переполнен" либо ничего не возвращает
        """
        if self.size_stack() < self.stack_size:
            new_node = Node(data)
            new_node.next_node = self.top  # та вершина которая была
            self.top = new_node  # переназначаем вершину
        else:
            print("Стэк переполнен")
            return "Стэк переполнен"

    def pop(self):
        """
        Метод для удаления данных из стека
        Данные будут удаленны если пройдет проверку на наличие данных
        :return:
            возвращает строку "Стэк пуст" либо ничего не возвращает
        """
        if self.top:
            remove_last = self.top
            self.top = self.top.next_node
            return remove_last.data
        else:
            return "Стэк пуст"

    def is_empty(self):
        """
        Метод для проверки, что новый стек пустой
        :return:
            True или False
        """
        if self.top:
            return False
        else:
            return True

    def is_full(self):
        """
        Метод для определения является ли стек полностью заполненным
        :return:
            True или False
        """
        if self.stack_size == self.size_stack():
            return True
        else:
            return False

    def clear_stack(self):
        """
        Метод для удаления содержимого всего стека
        """
        while self.top:
            self.pop()

    def get_data(self, index):
        """
        Метод для возращения данных по индексу
        Данные возвращаются только если находятся в диапазоне
        иначе будет ошибка Out of range
        :param index:
            Принимает только целое число
            (думаю не помешала бы проверка if isinstance(index, int)
        :return:
            stack_item(данные заданного индекса) или Out of range
        """
        counter = 0
        stack_item = self.top
        while stack_item:
            if counter == index:
                return stack_item.data
            stack_item = stack_item.next_node
            counter += 1
        return f"Out of range"

    def size_stack(self):
        """
        Метод для подсчета количество элементов в стэке,
        Элементы подсчитываются с помощью цикла while до
        тех пор, пока не закончиться содержимое стека
        :return:
            counter
        """
        #next_noda_3 - next_noda_2 - next_noda_1 - None пример работы
        counter = 0
        stack_item = self.top
        while stack_item:
            counter += 1
            stack_item = stack_item.next_node
        return counter

    def counter_int(self):
        """
        Метод для подсчета количество целых чисел в стеке
        с проверкой на тип
        :return:
            counter
        """
        counter = 0
        stack_item = self.top
        while stack_item:
            if isinstance(stack_item.data, int):
                counter += 1
            stack_item = stack_item.next_node
        return counter


