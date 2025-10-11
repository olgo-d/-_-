import re

class CalcError(Exception):
    """Понятные ошибки калькулятора"""
    pass

priority_op = {'**': 4, '*': 3, '//': 3, '/': 3, '%': 3, '+': 2, '-': 2, '(': 1, ')': 1}


Token = tuple[str, float | str]  # ("NUM", 12.5) или ("OP", '+') и т.д.

TOKEN_RE_EXT = re.compile(r"""
    \s*
    (
        [+-]?(?:[0-9]|([1-9][0-9]*))\.[0-9]+    # число с плавующей точкой (возможен унарный '+' или '-')
      | [+-]?[1-9][0-9]*       # число (возможен унарный '+' или '-')
      | 0                      # ноль
      | \*\*                   # **
      | //                     # //
      | [%()+\-*/]             # одиночные токены
    )\s*
""", re.VERBOSE)

ERROR_EMPTY_INPUT = "Пустой ввод"
ERROR_INVALID_INPUT = "ERROR: введен запрещенный символ"
ERROR_BRACKETS = "ERROR: введено некорректное выражение в скобках"
ERROR_ZERO_NEGATIVE_POWER = "ERROR: возведение 0 в отрицательную степень"
ERROR_DIVISION_BY_ZERO = "ERROR: деление на ноль"
ERROR_INT_DIVISION_BY_ZERO = "ERROR: целочисленное деление на ноль"
ERROR_NOT_INT_DIV = "ERROR: нецелые значения при целочисленном делении"
ERROR_NOT_INT_OST_DIV = "ERROR: нецелые значения при вычислении остатка от деления делении"
ERROR_ZERO_OST_DIV = "ERROR: берется остаток от деления на ноль"
ERROR_BRACKETS_OPEN = "ERROR: незакрытая скобка"
ERROR_INVALID_EXPRESSION = "Некорректный ввод около: '{}'"
ERROR_OPERATION = 'ERROR: неверно поставлена операция "{}" после "("'
ERROR_OPERATION_1 = 'ERROR: неверно поставлена операция "{}"'
ERROR_NOT_OP = "ERROR: два числа подряд без математической операции"
ERROR_NOT_NUM = "ERROR: выражение начинается с операции, а не с числа"
ERROR_END = "ERROR: заканчивается операцией, а не числом"
