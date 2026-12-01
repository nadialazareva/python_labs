class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def ll_prepend(head: Node | None, value) -> Node:
    '''Добавить узел в начало(за O(1) ) и вернуть голову'''
    return Node(value, head)


def ll_from_list(values: list) -> Node | None:
    '''Собрать связный список из обычного списка с сохранением порядка. O(n)'''
    head = None
    for value in reversed(values):
        head = ll_prepend(head, value)
    return head


def ll_to_list(head: Node | None) -> list:
    '''Вернуть значения узлов от головы к хвосту обычным списком. O(n)'''
    values = []
    current = head
    while current is not None:
        values.append(current.value)
        current = current.next
    return values


def ll_length(head: Node | None) -> int:
    '''Количество узлов, проходом от головы ( O(n) )'''
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count


def ll_append(head: Node | None, value) -> Node:
    '''Добавить элемент в конец( проходом от головы, O(n) ) и вернуть голову'''
    new_node = Node(value)
    if head is None:
        return new_node
    current = head
    while current.next is not None:
        current = current.next
    current.next = new_node
    return head


def ll_insert(head: Node | None, idx: int, value) -> Node:
    '''Вставить элемент, чтобы он оказался на позиции idx, и вернуть голову
    Индекс от нуля и до длины. O(n)
    '''
    if idx<0 or idx>ll_length(head):
        raise IndexError(f'Индекс {idx} вне диапазона для списка длины {ll_length(head)}')
    if idx == 0:
        return ll_prepend(head, value)
    
    # идем к индексу, который будет стоять перед новым
    current = head
    for _ in range(idx - 1):
        if current is None:
            raise IndexError('Индекс вставки вне диапазона')
        current = current.next

    if current is None:
        raise IndexError('Индекс вставки вне диапазона')
    new_node = Node(value, current.next)
    current.next = new_node
    return head


def ll_remove(head: Node | None, value) -> Node | None:
    '''Удалить первое вхождение value и вернуть голову
    Если удаляемый элемент - сама голова, то новой головой становится след. узел. O(n).
    '''
    if head is None:
        raise ValueError('Значение не найдено')

    if head.value == value:
        return head.next
    current = head
    while current.next is not None and current.next.value != value:
        current = current.next
    if current.next is None:
        raise ValueError('Значение не найдено')
    
    #перепрыгиваем через ненужный узел
    current.next = current.next.next
    return head

def ll_reverse(head: Node | None) -> Node | None:
    '''Разворачивает список на месте(без копий)
    Возвращает новую голову(бывший последний узел). O(n)
    '''
    prev = None #предыдущий
    cur = head #текущий ставим на старую голову
    while cur is not None:
        nxt = cur.next #запоминаем следующий узел
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def ll_repr(head: Node | None) -> str:
    '''Строковое представление: "[1] -> [2] -> [3] -> None"; для пустого списка "None".'''
    parts = []
    current = head
    while current is not None:
        parts.append(f'[{current.value}]')
        current = current.next
    parts.append('None')
    return ' -> '.join(parts)


if __name__ == "__main__":
    head = ll_from_list([1, 2, 3])
    print("from_list([1, 2, 3]):", ll_repr(head))
    print("to_list:", ll_to_list(head), "| length:", ll_length(head))

    head = ll_prepend(head, 0)
    print("prepend 0:", ll_repr(head))
    head = ll_append(head, 4)
    print("append 4:", ll_repr(head))
    head = ll_insert(head, 2, 67)
    print("insert(2, 67):", ll_repr(head))
    head = ll_remove(head, 67)
    print("remove 67:", ll_repr(head))

    print("ll_reverse")
    print("до:   ", ll_repr(head))
    head = ll_reverse(head)
    print("после:", ll_repr(head))

    print("Ошибки:")
    try:
        ll_insert(head, 10, 5)
    except IndexError as e:
        print("insert вне диапазона -> IndexError:", e)
    try:
        ll_remove(head, 52)
    except ValueError as e:
        print("remove отсутствующего -> ValueError:", e)
    print("пустой список:", ll_repr(None), "| from_list([]) is None:", ll_from_list([]) is None)
