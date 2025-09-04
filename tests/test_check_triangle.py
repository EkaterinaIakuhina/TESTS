from check_triangle import check_triangle
import pytest 

@pytest.mark.parametrize(
        'a, b, c',
        (
            (-1, -2, -3),
            (0, 0, 0), 
            (1, 2, 4),
            (6, 2, 2)
        )
)
def test_check_if_triangle_not_exists(a, b, c):
    assert check_triangle(a, b, c) == "Треугольник не существует"



@pytest.mark.parametrize(
        'a, b, c, result',
        (
            (5, 5, 5, 'Равносторонний треугольник'), 
            (2, 2, 3, 'Равнобедренный треугольник'),
            (6, 5, 2, 'Разносторонний треугольник')
        )
)
def test_check_if_(a, b, c, result):
    assert check_triangle(a, b, c) == result 


