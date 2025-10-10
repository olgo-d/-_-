from src.constants import priority_op, CalcError, Token
from src.tok import tokenize
import re


def correctness_expr(expr: str):
    """
    проверяет правильность записи выражения при его вводе
    :param expr: Строка, содержащие исходное выражение
                 которое проверяется на отсутствие запрещенных символов
                 и на корректное выражение в скобках ((NUM operand NUM), (NUM))
    :return: 1 или ошибку
    """

    if re.search(r'[^0-9*/\-+%(). ]', expr) is not None:
        raise CalcError('ERROR: введен запрещенный символ', re.finditer(r'[^0-9*/\-+%(). ]', expr))

    if re.search(r'\([+\-*%/]?\)', expr) is not None:
        raise CalcError('ERROR: введено некорректное выражение в скобках')

    if re.search(r'\(.\d[+\-*%/]+\)', expr) is not None:
        raise CalcError('ERROR: введено некорректное выражение в скобках')

    if expr == ' ':
        raise CalcError('ERROR: пустой ввод')

    return 1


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
                raise CalcError('ERROR: возведение 0 в отрицательную степень')

            return (num_1) ** num_2

        case '//':
            if num_2 == 0:
                raise CalcError('ERROR: целочисленное деление на ноль')

            if num_1.is_integer() and num_2.is_integer():
                return (num_1) // num_2

            raise CalcError('ERROR: нецелые значения при целочисленном делении')

        case '/':
            if num_2 == 0:
                raise CalcError('ERROR: деление на ноль')
            return (num_1) / (num_2)

        case '%':
            if num_2 == 0:
                raise CalcError('ERROR: остаток от деления на ноль')
            if num_1.is_integer() and num_2.is_integer():
                return (num_1) % num_2

            raise CalcError('ERROR: нецелые значения при вычислении остатка от деления')

        case '*':
            return (num_1) * (num_2)

        case '+':
            return (num_1) + (num_2)

        case '-':
            return (num_1) - (num_2)

    return 0


def forming_str_rpn(expr: str):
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
                    raise CalcError('незакрытая скобка')
            elif isinstance(stack_op[-1][1], str) and priority_op[stack_op[-1][1]] > priority_op[val_el]:
                """
                если приоритет новой операции ниже предидущей,
                то предидущую операцию переносим в st_rpn,
                а новую кладем в stack_op
                если нет, то складываем новую операцию в stack_op
                """
                st_rpn.append(stack_op.pop())
                stack_op.append(val)
            else:

                stack_op.append(val)
    # проверяем все ли скобки закрыты
    if (None, '(') in stack_op:
        raise CalcError('незакрытая скобка')
    for op in stack_op:
        st_rpn.append(op)
    return st_rpn


def calcul_expr(st_rpn: list):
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
