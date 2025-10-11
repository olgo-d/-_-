from src.constants import priority_op, CalcError, Token, \
    ERROR_INVALID_INPUT, ERROR_BRACKETS, ERROR_ZERO_NEGATIVE_POWER, ERROR_INT_DIVISION_BY_ZERO, \
    ERROR_NOT_INT_DIV, ERROR_NOT_INT_OST_DIV, ERROR_ZERO_OST_DIV, ERROR_DIVISION_BY_ZERO, \
    ERROR_BRACKETS_OPEN
from src.tok import tokenize
import re


def correctness_expr(expr: str) -> bool | CalcError:
    """
    проверяет правильность записи выражения при его вводе
    :param expr: Строка, содержащие исходное выражение
                 которое проверяется на отсутствие запрещенных символов
                 и на корректное выражение в скобках ((NUM operand NUM), (NUM))
    :return: 1 или ошибку
    """

    if re.search(r'[^0-9*/\-+%().\s]', expr) is not None:
        raise CalcError(ERROR_INVALID_INPUT)

    if re.search(r'\([+\-*%/]?\)', expr) is not None:
        raise CalcError(ERROR_BRACKETS)

    if re.search(r'.\d\s?[+\-*%/]\s?\)', expr) is not None:
        raise CalcError(ERROR_BRACKETS)

    return True


def execution_op (num_1: float, num_2: float, op: str) -> float:
    """
    выполнение математических операций
    :param num_1: Число, первый операнд (над которым выполняется действие)
    :param num_2: Число, второй операнд
    :param op: Строка, содержащая операцию
    :return: Число, результат операции
    """
    match op:

        case '**':
            if num_2 < 0 and num_1 == 0:
                raise CalcError(ERROR_ZERO_NEGATIVE_POWER)

            return (num_1) ** num_2

        case '//':
            if num_2 == 0:
                raise CalcError(ERROR_INT_DIVISION_BY_ZERO)

            if num_1.is_integer() and num_2.is_integer():
                return (num_1) // num_2

            raise CalcError(ERROR_NOT_INT_DIV)

        case '/':
            if num_2 == 0:
                raise CalcError(ERROR_DIVISION_BY_ZERO)
            return (num_1) / (num_2)

        case '%':
            if num_2 == 0:
                raise CalcError(ERROR_ZERO_OST_DIV)
            if num_1.is_integer() and num_2.is_integer():
                return (num_1) % num_2

            raise CalcError(ERROR_NOT_INT_OST_DIV)

        case '*':
            return (num_1) * (num_2)

        case '+':
            return (num_1) + (num_2)

        case '-':
            return (num_1) - (num_2)

    return 0


def forming_str_rpn(expr: str) -> list[Token]:
    """
    формирования массива в RPN для дальнейших вычислений (функции calcul_expr)
    :param expr: Строка, исходное выражение
    :return: Массив, содержащий токенезированое выражение в постфиксной записи
    """
    st_rpn: list[Token] = []  # массив с операциями и операндами, лежащими в постфиксной записи
    stack_op: list[Token] = []  # стек для операций

    # пересобирает выражение в инфиксной записи, разбитое на токены, в постфиксную
    for val in tokenize(expr):
        if val[0] == 'NUM':
            # если число, то записываем значение сразу в массив
            st_rpn.append(val)
        else:
            val_form, val_el = val
            if len(stack_op) == 0:
                stack_op.append(val)
            elif val_el == '(':
                stack_op.append(val)
            elif val_el == ')':
                """
                если встречаем ")",
                то достаем все операции из stack_op до "(" не включительно
                и складываем в st_rpn.
                если не встретили "(", то выводим ошибку
                """
                term = stack_op.pop()
                term_form, term_el = term
                while term_el != '(' and len(stack_op) != 0:
                    st_rpn.append(term)
                    term = stack_op.pop()
                    term_form, term_el = term
                if len(stack_op) == 0 and term_el != '(':
                    raise CalcError(ERROR_BRACKETS_OPEN)
            elif isinstance(stack_op[-1][1], str) and priority_op[stack_op[-1][1]] >= priority_op[val_el]:
                # чтобы операция '**' оставалась Право-ассоциативной
                if stack_op[-1][1] == val_el == '**':
                    stack_op.append(val)
                else:
                    """
                    если приоритет новой операции ниже или равен предидущей,
                    то предидущую операцию переносим в st_rpn, до тех пор,
                    пока новая операция не станет наибольшей или стек stack_op не опустеет
                    после новую кладем в stack_op
                    """
                    while len(stack_op) > 0 and priority_op[stack_op[-1][1]] >= priority_op[val_el]:
                        st_rpn.append(stack_op.pop())
                    stack_op.append(val)
            else:
                # если новая операция наибольшая, то просто кладем в стек
                stack_op.append(val)
    # проверяем все ли скобки закрыты
    if ('OP', '(') in stack_op:
        raise CalcError(ERROR_BRACKETS_OPEN)
    for _ in range(len(stack_op)):
        st_rpn.append(stack_op.pop())
    return st_rpn


def calcul_expr(st_rpn: list) -> float:
    """
    вычисление выражения
    :param st_rpn: Список, содержащий выражение в постфиксной записи, которое вычисляется
    :return: Вещественное число - результат выражения
    """
    stack: list[float] = []
    for el in st_rpn:

        if el[0] == 'NUM':
            stack.append(el[1])
        else:
            op2, op1 = stack.pop(), stack.pop()
            payload = execution_op(op1, op2, el[1])
            stack.append(payload)

    return stack[0]
