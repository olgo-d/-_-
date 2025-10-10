from src.constants import ERROR_EMPTY_INPUT, CalcError
from src.functions import correctness_expr, calcul_expr, forming_str_rpn

def main() -> None:
    """
    точка входа в приложение калькулятора
    :return: обрабатывает пользовательский ввод и выводит результат
    """
    print('Hi! Вы запустили калькулятор :)')
    print('-' * 100)
    print('Обратите внимание:', '1. В записи выражения можно использовать только цифры и перечисленные символы', '   "+"  - сложение', '   "-"  - вычитание', '   "*"  - умножение', '   "/"  - деление', '   "//" - целочисленное деление (только с целыми числами)', '   "%"  - остаток от деления (только с целыми числами)', '   "**" - возведение в степень', '   "()" - круглые скобки для изменения приоритета', sep='\n')
    print('2. Вещественные числа записываются через "."')
    print('3. Унарные знаки с числами записываются без пробела')
    print('4. Чтобы завершить программу, напишите "стоп"')
    print('-' * 100)

    expr = input('Введите выражение: ')
    while expr.lower() != 'стоп':
        try:
            # проверка на пустой ввод
            if not expr.strip():
                raise CalcError(ERROR_EMPTY_INPUT)

            correctness_expr(expr)
            result = calcul_expr(forming_str_rpn(expr))
            if result.is_integer():
                print(f'Результат: {int(result)}')
            else:
                print(f'Результат: {result}')

        except Exception as e:
            print(f"Ошибка: {e}")
            print("Попробуйте еще раз")
            print("-" * 100)

        expr = input('Введите выражение: ')

    print('Выход из калькулятора')
    print('Bye :3')



if __name__ == '__main__':
    main()
