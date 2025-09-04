def discriminant(a, b, c):
    """
    функция для нахождения дискриминанта
    """
    return b ** 2 - 4 * a * c 

def solution(a, b, c):
    """
    функция для нахождения корней уравнения
    """
    d = discriminant(a, b, c)
    if d < 0:
        return 'корней нет'
    elif d == 0:
         result = (-b + d ** 0.5) / (2 * a)
         return result
    else:
        result = (-b + d ** 0.5) / (2 * a), (-b - d ** 0.5) / (2 * a)
        return result
        