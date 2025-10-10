import re

class CalcError(Exception):
    """Понятные ошибки калькулятора"""
    pass

priority_op = {'**': 4, '*': 3, '//': 3, '/': 3, '%': 3, '+': 2, '-': 2, '(': 1, ')': 1}


Token = tuple[str, float | str]  # ("NUM", 12.5) или ("OP", '+') и т.д.

TOKEN_RE_EXT = re.compile(r"""
    \s*
    (
        [+-]?(?:[0-9]|([1-9][0-9]*))\.[0-9]+     # число с плавующей точкой (возможен унарный '+' или '-')
      | [+-]?[1-9][0-9]*       # число (возможен унарный '+' или '-')
      | 0                      # ноль
      | \*\*                   # **
      | //                     # //
      | [%()+\-*/]             # одиночные токены
    )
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
# ERROR_INTEGER_DIVISION_FLOAT = "Операндами операции {} не могут быть числа с плавающей точкой"
# ERROR_MODULO_BY_ZERO = "Деление по модулю на ноль"
# ERROR_UNMATCHED_CLOSING_BRACKET = "Непарная закрывающая скобка на позиции {}"
# ERROR_UNCLOSED_BRACKETS = "Незакрытые скобки на позициях {}"
# ERROR_INVALID_EXPRESSION_IN_BRACKETS = "В скобках должно быть ровно одно выражение (сейчас {}) на позиции {}"
# ERROR_INVALID_FINAL_EXPRESSION = "Должно остаться одно выражение (сейчас {})"
ERROR_INVALID_EXPRESSION = "Некорректный ввод около: '{}'"
ERROR_OPIRATION = 'ERROR: неверно поставлена операция "{}" после "("'
ERROR_NOT_OP = "ERROR: два числа подряд без математической операции"
ERROR_NOT_NUM = "ERROR: выражение начинается с операции, а не с числа"
