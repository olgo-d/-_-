from src.constants import CalcError, TOKEN_RE_EXT, Token, \
    ERROR_INVALID_EXPRESSION, ERROR_NOT_OP, ERROR_NOT_NUM, ERROR_END
from src.funk_correct_set import correctness_set_op


def tokenize(src: str):
    """
    создает список из токенов элементов выражения
    :param src: Строка, исходное выражение
    :return: Список, токены элементов выражения в инфиксной записи
    """
    pos = 0
    out: list[Token] = []

    while pos < len(src):
        m = TOKEN_RE_EXT.match(src, pos)
        if not m:
            # Покажем "хвост" строки, на котором застряли
            raise CalcError(ERROR_INVALID_EXPRESSION.format(src[pos:]))

        t = m.group(1)
        pos = m.end()

        # Если токен заканчивается цифрой — это число → сразу превращаем в float
        if t[-1].isdigit():

            '''
            если в списке последнее значение NUM и у анализируемого числа есть унарный знак
            поставим '+' между ними,
            чтобы сохранялась логика операций и правильность выражения
            '''

            if len(out)!= 0 and out[-1][0] == 'NUM' and t[0] in '+-':
                out.append(("OP", '+'))

            '''
            если в списке последнее значение NUM,
            но у анализируемого числа нет унарного знака - выводим ошибку
            '''

            if len(out)!= 0 and out[-1][0] == 'NUM' and t[0].isdigit():
                raise CalcError(ERROR_NOT_OP)

            out.append(("NUM", float(t)))

        else:
            # проверка того что выражение начинается с числа или скобки
            if len(out) == 0:
                if t != '(':
                    raise CalcError(ERROR_NOT_NUM)
                out.append(("OP", t))

            elif out[-1][0] != 'NUM' and isinstance(out[-1][1], str):

                if correctness_set_op(t, out[-1][1]):
                    out.append(("OP", t))
            else:
                out.append(("OP", t))

    if out[-1][0] == 'OP' and out[-1][1] != ')':
        raise CalcError(ERROR_END)

    return out
