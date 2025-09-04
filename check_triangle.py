
def check_triangle(side1: int, side2: int, side3: int):
    """Дополните код ниже"""
    sides = (side1, side2, side3)
    if max(sides) > sum(sides) - max(sides) or max(sides) <= 0: # условие, что треугольник существует
        result = "Треугольник не существует"
    elif sides.count(side1) == 3: # условие, что треугольник равносторонний
        result = "Равносторонний треугольник"
    elif len(set(sides)) == 2: # условие, что треугольник равнобедренный
        result = "Равнобедренный треугольник"
    else: # во всех остальных случаях треугольник разносторонний
        result = "Разносторонний треугольник"
    return result




