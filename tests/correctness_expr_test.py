# type: ignore
import pytest
from src.functions import correctness_expr
from src.constants import CalcError, ERROR_INVALID_INPUT, ERROR_BRACKETS


class TestCorrectnessExpr:
    """Тесты для функции проверки корректности выражения"""

    def test_valid_expressions(self):
        """Тест корректных выражений"""
        valid_expressions = [
            "2 + 2",
            "3 * 4 - 5",
            "10 // 2 + 3.5",
            "5 ** 2 % 3",
            "(2 + 3) * 4",
            "(-5 + 3) * 2",
            "(3.14) * 2",
            "1 + (2) * 3",
            "0 * 5",
            "123.456",
        ]

        for expr in valid_expressions:
            assert correctness_expr(expr) == 1

    def test_invalid_characters(self):
        """Тест недопустимых символов"""
        invalid_expressions = [
            "2 + a",  # буквы
            "3 @ 4",  # недопустимый символ
            "5 # 2",  # недопустимый символ
            "hello",  # только буквы
            "2 + 3;",  # точка с запятой
            "2,5 + 3",  # запятая вместо точки
        ]

        for expr in invalid_expressions:
            with pytest.raises(CalcError, match=ERROR_INVALID_INPUT):
                correctness_expr(expr)

    def test_empty_brackets(self):
        """Тест пустых скобок"""
        empty_brackets_expressions = [
            "()",
            "2 + ()",
            "() * 3",
            "5 + () - 2",
            "(+)",
            "(-)",
            "(*)",
            "(/)",
            "(%)",
        ]

        for expr in empty_brackets_expressions:
            with pytest.raises(CalcError, match=ERROR_BRACKETS):
                correctness_expr(expr)

    def test_invalid_brackets_content(self):
        """Тест некорректного содержимого в скобках"""
        invalid_brackets_expressions = [
            "(2+)",
            "(3-)",
            "(5*)",
            "(7/)",
            "(9%)",
            "(2 3 +)",  # неправильный порядок
        ]

        for expr in invalid_brackets_expressions:
            with pytest.raises(CalcError, match=ERROR_BRACKETS):
                correctness_expr(expr)

    def test_complex_valid_expressions(self):
        """Тест сложных корректных выражений"""
        complex_valid = [
            "(2 + 3) * (4 - 1)",
            "((2 + 3) * 4) - 5",
            "1 + (2 * (3 + 4))",
            "-5 + (3 * 2)",
            "+3 * -2",
            "1.5 * (2.3 + 4.7)",
            "10 % 3 + 5 // 2",
            "2 ** 3 * 4",
        ]

        for expr in complex_valid:
            assert correctness_expr(expr) == 1

    def test_whitespace_handling(self):
        """Тест обработки пробелов"""
        expressions_with_spaces = [
            "2+2",  # без пробелов
            "   2   +   3  ",  # много пробелов
            "2+ 3",  # смешанные пробелы
            "( 2 + 3 )",  # пробелы в скобках
        ]

        for expr in expressions_with_spaces:
            assert correctness_expr(expr) == 1

    def test_edge_cases(self):
        """Тест граничных случаев"""
        edge_cases = [
            "0",  # только ноль
            "(0)",  # ноль в скобках
            "-0",  # отрицательный ноль
            "+0",  # положительный ноль
            "1",  # одно число
            "(1)",  # одно число в скобках
            "1.0",  # вещественное число
            "(1.0)",  # вещественное в скобках
        ]

        for expr in edge_cases:
            assert correctness_expr(expr) == 1
