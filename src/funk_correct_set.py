from src.constants import priority_op, CalcError, ERROR_OPERATION, ERROR_OPERATION_1


def correctness_set_op(op1: str, op2: str):
    """
    проверяет правильность постановки знаков при токенизации ()
    :param op1: Строка, содержащая оператор
    :param op2: Строка, содержащая оператор, идущий перед op1
    :return: "1", если правила постановки соблюдены, и ошибку, если нет
    """

    if priority_op[op1] >= 2 and priority_op[op2] >= 2:
        raise CalcError(ERROR_OPERATION_1.format(op2+op1))

    if op2 == '(' and (priority_op[op1] > 2):
        raise CalcError(ERROR_OPERATION.format(op1))

    return 1
