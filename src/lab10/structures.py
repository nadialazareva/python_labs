from collections import deque

#--------------------------СТЕК------------------------------------

def stack_push(st: list, item) -> None:
    '''Добавить элемент на вершину стека'''
    st.append(item)


def stack_pop(st: list):
    '''Снять верхний элемент стека и вернуть его'''
    if not st:
        raise IndexError('Стек пустой')
    return st.pop()


def stack_peek(st: list):
    '''Вернуть вершину без удаления'''
    return st[-1] if st else None


def stack_is_empty(st: list) -> bool:
    '''Проверить пустоту стека'''
    return not st

#---------------------------ОЧЕРЕДЬ--------------------------------

def queue_enqueue(q: deque, item) -> None:
    '''Добавить элемент в конец очереди'''
    q.append(item)


def queue_dequeue(q: deque):
    '''Снять первый элемент очереди и вернуть его'''
    if not q:
        raise IndexError('Очередь пустая')
    return q.popleft()


def queue_peek(q: deque):
    '''Вернуть первый элемент без удаления'''
    return q[0] if q else None


def queue_is_empty(q: deque) -> bool:
    '''Проверить пустоту очереди'''
    return not q

#---------------------------Проверка скобок---------------------------

def is_balanced(s: str) -> bool:
    '''Проверить скобки через стек'''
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


if __name__ == "__main__":
    print('Стек')
    st = []
    stack_push(st, 1)
    stack_push(st, 2)
    stack_push(st, 3)
    print('после push 1, 2, 3:', st)
    print('peek:', stack_peek(st))
    print('pop:', stack_pop(st), '->', st)
    print('is_empty:', stack_is_empty(st))
    print('peek пустого стека:', stack_peek([]))
    try:
        stack_pop([])
    except IndexError as e:
        print('pop пустого стека -> IndexError:', e)

    print("="*60)

    print('Очередь')
    q = deque()
    queue_enqueue(q, '4')
    queue_enqueue(q, '5')
    queue_enqueue(q, '6')
    print('после enqueue 4, 5, 6:', list(q))
    print('peek:', queue_peek(q))
    print('dequeue:', queue_dequeue(q), '->', list(q))
    print('is_empty:', queue_is_empty(q))
    try:
        queue_dequeue(deque())
    except IndexError as e:
        print('dequeue пустой очереди -> IndexError:', e)

    print("="*60)
    
    print('Последовательность скобок')
    for text in ["([]{})", "([)]", "((", "", "a*(b)*[c]", ")("]:
        print(f"{text} -> {is_balanced(text)}")



