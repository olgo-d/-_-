# type: ignore
import pytest
from src.functions import calcul_expr
from src.constants import CalcError


class TestCalculExpr:
    """Тесты для функции вычисления выражения в RPN"""

    def test_simple_addition(self):
        """Тест простого сложения"""
        rpn = [('NUM', 2.0), ('NUM', 3.0), ('OP', '+')]
        result = calcul_expr(rpn)
        assert result == 5.0

    def test_simple_subtraction(self):
        """Тест простого вычитания"""
        rpn = [('NUM', 5.0), ('NUM', 3.0), ('OP', '-')]
        result = calcul_expr(rpn)
        assert result == 2.0

    def test_simple_multiplication(self):
        """Тест простого умножения"""
        rpn = [('NUM', 4.0), ('NUM', 3.0), ('OP', '*')]
        result = calcul_expr(rpn)
        assert result == 12.0

    def test_simple_division(self):
        """Тест простого деления"""
        rpn = [('NUM', 6.0), ('NUM', 2.0), ('OP', '/')]
        result = calcul_expr(rpn)
        assert result == 3.0

    def test_complex_expression(self):
        """Тест сложного выражения"""
        # (2 + 3) * 4 = 20
        rpn = [('NUM', 2.0), ('NUM', 3.0), ('OP', '+'), ('NUM', 4.0), ('OP', '*')]
        result = calcul_expr(rpn)
        assert result == 20.0

    def test_expression_with_priority(self):
        """Тест выражения с приоритетом операций"""
        # 2 + 3 * 4 = 14
        rpn = [('NUM', 2.0), ('NUM', 3.0), ('NUM', 4.0), ('OP', '*'), ('OP', '+')]
        result = calcul_expr(rpn)
        assert result == 14.0

    def test_expression_with_exponentiation(self):
        """Тест выражения с возведением в степень"""
        # 2 ** 3 = 8
        rpn = [('NUM', 2.0), ('NUM', 3.0), ('OP', '**')]
        result = calcul_expr(rpn)
        assert result == 8.0

    def test_expression_with_integer_division(self):
        """Тест выражения с целочисленным делением"""
        # 7 // 2 = 3
        rpn = [('NUM', 7.0), ('NUM', 2.0), ('OP', '//')]
        result = calcul_expr(rpn)
        assert result == 3.0

    def test_expression_with_modulo(self):
        """Тест выражения с остатком от деления"""
        # 7 % 3 = 1
        rpn = [('NUM', 7.0), ('NUM', 3.0), ('OP', '%')]
        result = calcul_expr(rpn)
        assert result == 1.0

    def test_expression_with_decimal_numbers(self):
        """Тест выражения с десятичными числами"""
        # 2.5 * 1.5 = 3.75
        rpn = [('NUM', 2.5), ('NUM', 1.5), ('OP', '*')]
        result = calcul_expr(rpn)
        assert result == 3.75

    def test_expression_with_negative_numbers(self):
        """Тест выражения с отрицательными числами"""
        # -5 + 3 = -2
        rpn = [('NUM', -5.0), ('NUM', 3.0), ('OP', '+')]
        result = calcul_expr(rpn)
        assert result == -2.0

    def test_expression_with_multiple_operations(self):
        """Тест выражения с несколькими операциями"""
        # 10 - 3 * 2 + 5 = 9
        rpn = [('NUM', 10.0), ('NUM', 3.0), ('NUM', 2.0), ('OP', '*'), ('OP', '-'), ('NUM', 5.0), ('OP', '+')]
        result = calcul_expr(rpn)
        assert result == 9.0

    def test_single_number(self):
        """Тест одного числа"""
        rpn = [('NUM', 42.0)]
        result = calcul_expr(rpn)
        assert result == 42.0

    def test_complex_nested_expression(self):
        """Тест сложного вложенного выражения"""
        # ((2 + 3) * (4 - 1)) / 2 = 7.5
        rpn = [('NUM', 2.0), ('NUM', 3.0), ('OP', '+'), ('NUM', 4.0), ('NUM', 1.0), ('OP', '-'), ('OP', '*'),
               ('NUM', 2.0), ('OP', '/')]
        result = calcul_expr(rpn)
        assert result == 7.5

    def test_expression_with_exponentiation_chain(self):
        """Тест цепочки возведений в степень"""
        # 2 ** 3 ** 2 = 512 (право-ассоциативно)
        rpn = [('NUM', 2.0), ('NUM', 3.0), ('NUM', 2.0), ('OP', '**'), ('OP', '**')]
        result = calcul_expr(rpn)
        assert result == 512.0

    def test_expression_with_mixed_operations(self):
        """Тест выражения со смешанными операциями"""
        # 10 // 3 + 5.5 * 2 = 14.0
        rpn = [('NUM', 10.0), ('NUM', 3.0), ('OP', '//'), ('NUM', 5.5), ('NUM', 2.0), ('OP', '*'), ('OP', '+')]
        result = calcul_expr(rpn)
        assert result == 14.0


class TestCalculExprErrors:
    """Тесты обработки ошибок для функции calcul_expr"""

    def test_division_by_zero_propagates(self):
        """Тест что деление на ноль передает ошибку"""
        rpn = [('NUM', 5.0), ('NUM', 0.0), ('OP', '/')]
        with pytest.raises(CalcError):
            calcul_expr(rpn)

    def test_integer_division_by_zero_propagates(self):
        """Тест что целочисленное деление на ноль передает ошибку"""
        rpn = [('NUM', 5.0), ('NUM', 0.0), ('OP', '//')]
        with pytest.raises(CalcError):
            calcul_expr(rpn)

    def test_modulo_by_zero_propagates(self):
        """Тест что взятие остатка от деления на ноль передает ошибку"""
        rpn = [('NUM', 5.0), ('NUM', 0.0), ('OP', '%')]
        with pytest.raises(CalcError):
            calcul_expr(rpn)

    def test_zero_to_negative_power_propagates(self):
        """Тест что возведение нуля в отрицательную степень передает ошибку"""
        rpn = [('NUM', 0.0), ('NUM', -1.0), ('OP', '**')]
        with pytest.raises(CalcError):
            calcul_expr(rpn)

    def test_float_numbers_in_integer_division_propagates(self):
        """Тест что вещественные числа в целочисленном делении передают ошибку"""
        rpn = [('NUM', 5.5), ('NUM', 2.0), ('OP', '//')]
        with pytest.raises(CalcError):
            calcul_expr(rpn)

    def test_float_numbers_in_modulo_propagates(self):
        """Тест что вещественные числа в операции остатка передают ошибку"""
        rpn = [('NUM', 5.0), ('NUM', 2.5), ('OP', '%')]
        with pytest.raises(CalcError):
            calcul_expr(rpn)


class TestCalculExprEdgeCases:
    """Тесты граничных случаев для функции calcul_expr"""

    def test_zero_operations(self):
        """Тест операций с нулем"""
        rpn = [('NUM', 0.0), ('NUM', 5.0), ('OP', '+')]
        assert calcul_expr(rpn) == 5.0

        rpn = [('NUM', 5.0), ('NUM', 0.0), ('OP', '*')]
        assert calcul_expr(rpn) == 0.0

    def test_large_numbers(self):
        """Тест больших чисел"""
        rpn = [('NUM', 1e6), ('NUM', 1e6), ('OP', '*')]
        result = calcul_expr(rpn)
        assert result == 1e12

    def test_small_numbers(self):
        """Тест маленьких чисел"""
        rpn = [('NUM', 1e-6), ('NUM', 1e-6), ('OP', '*')]
        result = calcul_expr(rpn)
        assert result == 1e-12

    def test_order_of_operations(self):
        """Тест порядка операций (проверка что op2 и op1 берутся правильно)"""
        # 5 - 3 = 2 (правильный порядок операндов)
        rpn = [('NUM', 5.0), ('NUM', 3.0), ('OP', '-')]
        result = calcul_expr(rpn)
        assert result == 2.0

        # 3 - 5 = -2 (правильный порядок операндов)
        rpn = [('NUM', 3.0), ('NUM', 5.0), ('OP', '-')]
        result = calcul_expr(rpn)
        assert result == -2.0


class TestCalculExprParametrized:
    """Параметризованные тесты для функции calcul_expr"""

    @pytest.mark.parametrize("rpn, expected", [
        # Простые операции
        ([('NUM', 2.0), ('NUM', 2.0), ('OP', '+')], 4.0),
        ([('NUM', 5.0), ('NUM', 3.0), ('OP', '-')], 2.0),
        ([('NUM', 3.0), ('NUM', 4.0), ('OP', '*')], 12.0),
        ([('NUM', 8.0), ('NUM', 2.0), ('OP', '/')], 4.0),

        # Комплексные выражения
        ([('NUM', 2.0), ('NUM', 3.0), ('OP', '+'), ('NUM', 4.0), ('OP', '*')], 20.0),  # (2+3)*4
        ([('NUM', 2.0), ('NUM', 3.0), ('NUM', 4.0), ('OP', '*'), ('OP', '+')], 14.0),  # 2+3*4

        # Специальные операции
        ([('NUM', 7.0), ('NUM', 2.0), ('OP', '//')], 3.0),
        ([('NUM', 7.0), ('NUM', 3.0), ('OP', '%')], 1.0),
        ([('NUM', 2.0), ('NUM', 3.0), ('OP', '**')], 8.0),
    ])
    def test_various_expressions(self, rpn, expected):
        """Параметризованный тест различных выражений"""
        result = calcul_expr(rpn)
        assert result == expected
