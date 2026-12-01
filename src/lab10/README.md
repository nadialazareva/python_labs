# ЛР10 - Структуры данных: Stack, Queue, Linked List и бенчмарки

## Теория

**Стек** - структура данных, работающая по принципу LIFO(Last In, First Out - "Последним пришел, первым ушел"). Элементы кладут и забирают только с одного конца. Стек сделан на обычном `list`: вершина - это последний элемент, поэтому `append` и `pop` с конца работают быстро, за O(1). 

**Очередь** - структура данных, работающая по принципу FIFO(First In, First Out - "Первым пришел, первым ушел"). Элементы добавляются в конец, берутся с начала. Очередь сделана на `collections.deque`: и добавить справа, и забрать слева можно за O(1). На обычном `list` забрать первый элемент (pop(0)) долго, за O(n), потому что все остальные элементы приходится сдвигать.

**Связный список** - цепочка узлов. В каждом узле лежит значение(`value`) и ссылка(`next`) на следующий узел, а у последнего узла ссылка равна `None`. Весь список задаётся ссылкой на первый узел (голову). Узлы лежат в памяти где угодно, поэтому добавить элемент в начало просто (O(1)), а добраться до элемента по номеру тяжело (O(n)): нужно идти от головы по ссылкам.

Сложность операций:
- стек на `list`: добавить, снять, посмотреть вершину, проверить на пустоту - O(1)
- очередь на `deque`: добавить в конец, взять из начала - O(1)
- очередь на `list`: взять из начала через `pop(0)` - O(n)
- связный список: добавить в начало - O(1); добавить в конец, удалить, вставить по индексу, развернуть, узнать длину - O(n)

## Задание A - Стек и очередь (structures.py)

### Стек

Стек - это функции над `list`

**stack_push(st: list, item) -> None** - просто кладёт новый элемент на самый верх.
```python
def stack_push(st: list, item) -> None:
    st.append(item)
```

**stack_pop(st: list)** - Снимает верхний элемент, удаляет и выводит. Если в списке пусто, выводит ошибку.
```python
def stack_pop(st: list):
    if not st:
        raise IndexError('Стек пустой')
    return st.pop()
```

**stack_peek(st: list)** - показывает, что лежит на самом верху, но не удаляет.
```python
def stack_peek(st: list):
    return st[-1] if st else None
```

**stack_is_empty(st: list) -> bool** - вернуть `True`, если стек пуст, иначе `False`.
```python
def stack_is_empty(st: list) -> bool:
    return not st
```

### Очередь

Структура данных «очередь» (FIFO) на базе `collections.deque`.

**queue_enqueue(q: deque, item) -> None** - добавляет элемент в конец очереди.
```python
def queue_enqueue(q: deque, item) -> None:
    q.append(item)
```

**queue_dequeue(q: deque)** - взять элемент из начала очереди и вернуть его. если очередь пустая - выведет ошибку.
```python
def queue_dequeue(q: deque):
    if not q:
        raise IndexError('Очередь пустая')
    return q.popleft()
```

**queue_peek(q: deque)** - вернуть первый элемент `без удаления`.
```python
def queue_peek(q: deque):
    return q[0] if q else None
```

**queue_is_empty(q: deque) -> bool** - проверка на пустоту.
```python
def queue_is_empty(q: deque) -> bool:
    return not q
```

### Задача на стек

- Правильная ли скобочная последовательность для скобок (), [], {}.
- Проверка за один проход со стеком
- Остальные символы игнорируются.

Открывающую скобку кладём в стек, а когда встречаем закрывающую, снимаем верхнюю скобку из стека и смотрим, подходит ли она по паре.Если не подходит или стек уже пуст - последовательность неправильная. В конце стек должен быть пустым.

```python
def is_balanced(s: str) -> bool:
    st = []

    # закрывающая скобка: какая открывающая должна быть на вершине стека
    pairs=  {")": "(", "]": "[", "}": "{"}
    for char in s:
        if char in '({[':
            stack_push(st, char)
        elif char in pairs:
            #стек не должен быть пуст, а на вершине - пара скобки
            if stack_is_empty(st) or stack_peek(st)!=pairs[char]:
                return False
            stack_pop(st)

    # если стек не пустой - есть незакрытые скобки
    return stack_is_empty(st)
```
![](/image/lab10/lab10_1.png)
![](/image/lab10/lab10_2.png)


## Задание B - Односвязный список (linked_list.py)

**class Node** - Единственный класс в работе. У него два поля (`value` и `next`) и только конструктор. Всё остальное сделано функциями. Список задаётся ссылкой на голову: это либо `Node`, либо `None` (пустой список).
```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
```

**ll_prepend(head: Node | None, value) -> Node** - создает новый узел и ставит его перед текущей головой(первым элементом). Сложность O(1).
```python
def ll_prepend(head: Node | None, value) -> Node:
    return Node(value, head)
```

**ll_from_list(values: list) -> Node | None** - собирает связный список из обычного списка и возвращает голову; из пустого списка получается `None`. Сложность O(n).
```python
def ll_from_list(values: list) -> Node | None:
    head = None
    for value in reversed(values):
        head = ll_prepend(head, value)
    return head
```

**ll_to_list(head: Node | None) -> list** - превращает связный список обратно в обычный список. Сложность O(n).
```python
def ll_to_list(head: Node | None) -> list:
    values = []
    current = head
    while current is not None:
        values.append(current.value)
        current = current.next
    return values
```

**ll_length(head: Node | None) -> int** - считает узлы проходом от головы. Сложность O(n).
```python
def ll_length(head: Node | None) -> int:
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count
```

**ll_append(head: Node | None, value) -> Node** - добавляет элемент в конец (доходит до последнего узла). Сложность O(n).
```python
def ll_append(head: Node | None, value) -> Node:
    new_node = Node(value)
    if head is None:
        return new_node
    current = head
    while current.next is not None:
        current = current.next
    current.next = new_node
    return head
```

**ll_insert(head: Node | None, idx: int, value) -> Node** - вставляет элемент на позицию `idx`; можно вставить в начало (`idx = 0`) и в конец (idx равен длине), при других индексах - `IndexError`. Сложность O(n).
```python
def ll_insert(head: Node | None, idx: int, value) -> Node:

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
```

**ll_remove(head: Node | None, value) -> Node | None** - удаляет первое вхождение значения; если такого значения нет - `ValueError`. Сложность O(n).
```python
def ll_remove(head: Node | None, value) -> Node | None:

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
```

**ll_reverse(head: Node | None) -> Node | None** - разворачивает список на месте тремя ссылками prev, cur, nxt, без копирования значений. Сложность: O(n) по времени(нужно пройти весь список) и O(1) по памяти(создали всего 3 переменные, никаких копий списка).
```python
def ll_reverse(head: Node | None) -> Node | None:

    prev = None #предыдущий(перед головой)
    cur = head #текущий ставим на старую голову
    while cur is not None:
        nxt = cur.next #запоминаем следующий узел
        cur.next = prev
        prev = cur
        cur = nxt
    return prev
```

**ll_repr(head: Node | None) -> str** - возвращает строку вида `[1] -> [2] -> [3] -> None`, для пустого списка - `None`.
```python
def ll_repr(head: Node | None) -> str:
    parts = []
    current = head
    while current is not None:
        parts.append(f'[{current.value}]')
        current = current.next
    parts.append('None')
    return ' -> '.join(parts)
```

![](/image/lab10/lab10_3.png)
![](/image/lab10/lab10_4.png)


## Задание C - Бенчмарки (bench.py)

Через timeit измеряется время всей серии из n операций, для n = 10 000 и n = 100 000. Время указано в секундах за `n` операций:

- `list.pop(0)` сдвигает ссылки на все оставшиеся элементы, поэтому n удалений занимают O(n²). `deque.popleft()` снимает один элемент с края за O(1), и весь замер занимает O(n). 
- `list.insert(0, x)` сдвигает ссылки вправо. `ll_prepend` создаёт один узел и связывает его с прежней головой, поэтому отдельная вставка стоит O(1) независимо от длины. Для n вставок получаем O(n²) у `list` и O(n) у связного списка.

```text
operation,n,list_seconds,deque_or_ll_seconds,speedup
queue,10000,0.004663,0.000325,14.34
prepend,10000,0.015404,0.001137,13.55
queue,100000,0.576931,0.003201,180.25
prepend,100000,1.140518,0.009205,123.90
```

![](/image/lab10/lab10_5.png)

Результат в `data/lab10/bench.csv`
![Таблица замеров CSV](/data/lab10/bench.csv)

## Выводы по бенчмаркам

**Почему pop(0) медленный.** Обычный list хранит ссылки на элементы в одном непрерывном массиве. Когда убирают первый элемент, все остальные приходится сдвинуть на одно место влево. Поэтому одна операция занимает время, пропорциональное длине списка (O(n)).

**Почему ll_prepend не замедляется с ростом n.** Для добавления в начало не нужно трогать остальные узлы. Функция создаёт один новый узел, записывает в его next старую голову и возвращает этот узел как новую голову. Количество действий всегда одинаковое и не зависит от длины списка (O(1)).