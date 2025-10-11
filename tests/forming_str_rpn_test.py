# type: ignore
import pytest
from src.functions import forming_str_rpn
from src.constants import CalcError, ERROR_BRACKETS_OPEN


class TestFormingStrRPN:
    """Тесты для функции преобразования в обратную польскую запись"""

    def test_simple_addition(self):
        """Тест простого сложения"""
        result = forming_str_rpn('2 + 3')
        expected = [('NUM', 2.0), ('NUM', 3.0), ('OP', '+')]
        assert result == expected

    def test_operator_precedence(self):
        """Тест приоритета операций"""
        result = forming_str_rpn('2 + 3 * 4')
        expected = [('NUM', 2.0), ('NUM', 3.0), ('NUM', 4.0), ('OP', '*'), ('OP', '+')]
        assert result == expected

    def test_parentheses_change_precedence(self):
        """Тест изменения приоритета скобками"""
        result = forming_str_rpn('(2 + 3) * 4')
        expected = [('NUM', 2.0), ('NUM', 3.0), ('OP', '+'), ('NUM', 4.0), ('OP', '*')]
        assert result == expected

    def test_complex_expression(self):
        """Тест сложного выражения"""
        result = forming_str_rpn('2 + 3 * 4 - 5 / 2')
        expected = [('NUM', 2.0), ('NUM', 3.0), ('NUM', 4.0), ('OP', '*'), ('OP', '+'),
                    ('NUM', 5.0), ('NUM', 2.0), ('OP', '/'), ('OP', '-')]
        assert result == expected

    def test_exponentiation_right_associative(self):
        """Тест право-ассоциативного возведения в степень"""
        result = forming_str_rpn('2 ** 3 ** 2')
        expected = [('NUM', 2.0), ('NUM', 3.0), ('NUM', 2.0), ('OP', '**'), ('OP', '**')]
        assert result == expected

    def test_mixed_operations_with_same_precedence(self):
        """Тест операций с одинаковым приоритетом"""
        result = forming_str_rpn('2 * 3 / 4')
        expected = [('NUM', 2.0), ('NUM', 3.0), ('OP', '*'), ('NUM', 4.0), ('OP', '/')]
        assert result == expected

    def test_nested_parentheses(self):
        """Тест вложенных скобок"""
        result = forming_str_rpn('(2 + (3 * 4)) - 5')
        expected = [('NUM', 2.0), ('NUM', 3.0), ('NUM', 4.0), ('OP', '*'), ('OP', '+'),
                    ('NUM', 5.0), ('OP', '-')]
        assert result == expected

    def test_unary_operators(self):
        """Тест унарных операторов"""
        result = forming_str_rpn('-2 + +3')
        expected = [('NUM', -2.0), ('NUM', 3.0), ('OP', '+')]
        assert result == expected

    def test_single_number(self):
        """Тест одного числа"""
        result = forming_str_rpn('42')
        expected = [('NUM', 42.0)]
        assert result == expected

    def test_single_number_in_parentheses(self):
        """Тест одного числа в скобках"""
        result = forming_str_rpn('(42)')
        expected = [('NUM', 42.0)]
        assert result == expected

    def test_complex_expression_with_all_operations(self):
        """Тест комплексного выражения со всеми операциями"""
        result = forming_str_rpn('(2 + 3) * 4 ** 2 // 5 - 6 % 3')
        expected = [('NUM', 2.0), ('NUM', 3.0), ('OP', '+'), ('NUM', 4.0),
                    ('NUM', 2.0), ('OP', '**'), ('OP', '*'), ('NUM', 5.0),
                    ('OP', '//'), ('NUM', 6.0), ('NUM', 3.0), ('OP', '%'), ('OP', '-')]
        assert result == expected

    def test_expression_with_decimal_numbers(self):
        """Тест выражения с десятичными числами"""
        result = forming_str_rpn('2.5 * 3.14 + 1.1')
        expected = [('NUM', 2.5), ('NUM', 3.14), ('OP', '*'), ('NUM', 1.1), ('OP', '+')]
        assert result == expected

    def test_multiple_parentheses(self):
        """Тест множественных скобок"""
        result = forming_str_rpn('((2 + 3) * (4 - 1))')
        expected = [('NUM', 2.0), ('NUM', 3.0), ('OP', '+'), ('NUM', 4.0),
                    ('NUM', 1.0), ('OP', '-'), ('OP', '*')]
        assert result == expected

    def test_operation_sequence_same_precedence(self):
        """Тест последовательности операций одинакового приоритета"""
        result = forming_str_rpn('1 - 2 + 3')
        expected = [('NUM', 1.0), ('NUM', 2.0), ('OP', '-'), ('NUM', 3.0), ('OP', '+')]
        assert result == expected


class TestFormingStrRPNErrors:
    """Тесты обработки ошибок для функции forming_str_rpn"""

    def test_unclosed_brackets_error(self):
        """Тест ошибки незакрытых скобок"""
        with pytest.raises(CalcError, match=ERROR_BRACKETS_OPEN):
            forming_str_rpn('(2 + 3')

    def test_unclosed_nested_brackets_error(self):
        """Тест ошибки незакрытых вложенных скобок"""
        with pytest.raises(CalcError, match=ERROR_BRACKETS_OPEN):
            forming_str_rpn('((2 + 3)')


class TestFormingStrRPNParametrized:
    """Параметризованные тесты для функции forming_str_rpn"""

    @pytest.mark.parametrize("expr, expected", [
        # Простые выражения
        ("1 + 2", [('NUM', 1.0), ('NUM', 2.0), ('OP', '+')]),
        ("3 - 4", [('NUM', 3.0), ('NUM', 4.0), ('OP', '-')]),
        ("5 * 6", [('NUM', 5.0), ('NUM', 6.0), ('OP', '*')]),
        ("7 / 8", [('NUM', 7.0), ('NUM', 8.0), ('OP', '/')]),

        # Приоритет операций
        ("1 + 2 * 3", [('NUM', 1.0), ('NUM', 2.0), ('NUM', 3.0), ('OP', '*'), ('OP', '+')]),
        ("1 * 2 + 3", [('NUM', 1.0), ('NUM', 2.0), ('OP', '*'), ('NUM', 3.0), ('OP', '+')]),

        # Со скобками
        ("(1 + 2) * 3", [('NUM', 1.0), ('NUM', 2.0), ('OP', '+'), ('NUM', 3.0), ('OP', '*')]),
        ("1 * (2 + 3)", [('NUM', 1.0), ('NUM', 2.0), ('NUM', 3.0), ('OP', '+'), ('OP', '*')]),

        # Унарные операторы
        ("-1 + 2", [('NUM', -1.0), ('NUM', 2.0), ('OP', '+')]),
        ("+3 * -4", [('NUM', 3.0), ('NUM', -4.0), ('OP', '*')]),

        # Специальные операции
        ("5 // 2", [('NUM', 5.0), ('NUM', 2.0), ('OP', '//')]),
        ("7 % 3", [('NUM', 7.0), ('NUM', 3.0), ('OP', '%')]),
        ("2 ** 3", [('NUM', 2.0), ('NUM', 3.0), ('OP', '**')]),
    ])
    def test_various_valid_expressions(self, expr, expected):
        """Параметризованный тест различных валидных выражений"""
        result = forming_str_rpn(expr)
        assert result == expected
