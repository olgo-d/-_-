# type: ignore
import pytest
from src.tok import tokenize
from src.constants import CalcError


def test_true_token_1():
    res = tokenize('10 + -5 * 3 ** 2')
    assert len(res) == 7
    assert res == [('NUM', 10.0), ("OP", '+'), ('NUM', -5.0), ("OP", '*'), ('NUM', 3.0), ("OP", '**'), ('NUM', 2.0)]

def test_true_token_2():
    res = tokenize('1234 // 5 + 12.5 /(-45 -22)')
    assert len(res) == 11
    assert res == [('NUM', 1234.0), ("OP", '//'), ('NUM', 5.0), ("OP", '+'), ('NUM', 12.5), ("OP", '/'), ("OP", '('), ('NUM', -45.0), ("OP", '+'), ('NUM', -22.0), ("OP", ')')]

def test_true_token_3():
    with pytest.raises(CalcError):
        tokenize('3 55 / 2')

def test_true_token_4():
    with pytest.raises(CalcError):
        tokenize('4 + * 5')

def test_true_token_5():
    with pytest.raises(CalcError):
        tokenize('4 * + -5')
