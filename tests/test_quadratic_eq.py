from quadratic_eq_solution import solution
import pytest


@pytest.mark.parametrize(
        'a, b, c, expected', 
         (
             (1, 8, 15, (-3.0, -5.0)),
             (1, -13, 12, (12.0, 1.0)),
             (-4, 28, -49, 3.5 ),
             (1, 1, 1, 'корней нет')
         )
)
def test_quadratic_eq_solution(a, b, c, expected):
    assert solution(a, b, c) == expected 