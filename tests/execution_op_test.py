# type: ignore
import pytest
from src.functions import execution_op
from src.constants import CalcError, ERROR_ZERO_NEGATIVE_POWER, ERROR_INT_DIVISION_BY_ZERO, ERROR_DIVISION_BY_ZERO, \
    ERROR_ZERO_OST_DIV, ERROR_NOT_INT_DIV, ERROR_NOT_INT_OST_DIV


class TestExecutionOp:
    """Тесты для функции выполнения математических операций"""

    def test_addition(self):
        """Тест операции сложения"""
        assert execution_op(5.0, 3.0, '+') == 8.0
        assert execution_op(2.5, 3.5, '+') == 6.0

    def test_subtraction(self):
        """Тест операции вычитания"""
        assert execution_op(3.0, 5.0, '-') == -2.0
        assert execution_op(-2.0, -3.0, '-') == 1.0
        assert execution_op(5.5, 2.5, '-') == 3.0

    def test_multiplication(self):
        """Тест операции умножения"""
        assert execution_op(-2.0, 3.0, '*') == -6.0
        assert execution_op(2.5, 4.0, '*') == 10.0
        assert execution_op(0.0, 5.0, '*') == 0.0

    def test_division(self):
        """Тест операции деления"""
        assert execution_op(5.0, 2.0, '/') == 2.5
        assert execution_op(-6.0, 3.0, '/') == -2.0
        assert execution_op(0.0, 5.5, '/') == 0.0

    def test_division_by_zero(self):
        """Тест деления на ноль"""
        with pytest.raises(CalcError, match=ERROR_DIVISION_BY_ZERO):
            execution_op(5.0, 0.0, '/')

        with pytest.raises(CalcError, match=ERROR_DIVISION_BY_ZERO):
            execution_op(0.0, 0.0, '/')

    def test_integer_division(self):
        """Тест целочисленного деления"""
        assert execution_op(7.0, 3.0, '//') == 2.0
        assert execution_op(8.0, 4.0, '//') == 2.0
        assert execution_op(-7.0, 3.0, '//') == -3.0
        assert execution_op(10.0, 2.0, '//') == 5.0

    def test_integer_division_by_zero(self):
        """Тест целочисленного деления на ноль"""
        with pytest.raises(CalcError, match=ERROR_INT_DIVISION_BY_ZERO):
            execution_op(5.0, 0, '//')

    def test_integer_division_float_numbers(self):
        """Тест целочисленного деления с вещественными числами"""
        with pytest.raises(CalcError, match=ERROR_NOT_INT_DIV):
            execution_op(5.5, 2.0, '//')

        with pytest.raises(CalcError, match=ERROR_NOT_INT_DIV):
            execution_op(5.0, 2.5, '//')


    def test_modulo_operation(self):
        """Тест операции остатка от деления"""
        assert execution_op(7.0, 3.0, '%') == 1
        assert execution_op(-7, 3, '%') == 2
        assert execution_op(10.0, 3.0, '%') == 1

    def test_modulo_by_zero(self):
        """Тест взятия остатка от деления на ноль"""
        with pytest.raises(CalcError, match=ERROR_ZERO_OST_DIV):
            execution_op(5.0, 0.0, '%')

    def test_modulo_float_numbers(self):
        """Тест операции остатка с вещественными числами"""
        with pytest.raises(CalcError, match=ERROR_NOT_INT_OST_DIV):
            execution_op(5.5, 2.0, '%')

        with pytest.raises(CalcError, match=ERROR_NOT_INT_OST_DIV):
            execution_op(5.0, 2.5, '%')

    def test_exponentiation(self):
        """Тест операции возведения в степень"""
        assert execution_op(2.0, 3.0, '**') == 8.0
        assert execution_op(4.0, 0.5, '**') == 2.0  # квадратный корень
        assert execution_op(2.0, -1.0, '**') == 0.5

    def test_exponentiation_zero_to_negative_power(self):
        """Тест возведения нуля в отрицательную степень"""
        with pytest.raises(CalcError, match=ERROR_ZERO_NEGATIVE_POWER):
            execution_op(0.0, -1.0, '**')

        with pytest.raises(CalcError, match=ERROR_ZERO_NEGATIVE_POWER):
            execution_op(0.0, -5.0, '**')

    def test_exponentiation_zero_to_positive_power(self):
        """Тест возведения нуля в положительную степень"""
        assert execution_op(0.0, 5.0, '**') == 0.0

    def test_exponentiation_zero_to_zero(self):
        """Тест возведения нуля в нулевую степень"""
        # В Python 0**0 = 1
        assert execution_op(0.0, 0.0, '**') == 1.0

    def test_edge_cases(self):
        """Тест граничных случаев"""
        # Большие числа
        assert execution_op(1e6, 1e6, '*') == 1e12

        # Маленькие числа
        assert execution_op(1e-6, 1e-6, '*') == 1e-12

        # Отрицательные числа
        assert execution_op(-5.0, -3.0, '+') == -8.0
        assert execution_op(-5.0, -3.0, '*') == 15.0
