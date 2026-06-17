def logger_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Функция {func.__name__} вызвана с аргументами:")
        print(f"Позиционные аргументы: {args}")
        print(f"Именованные аргументы: {kwargs}")
        return func(*args, **kwargs)
    return wrapper

@logger_decorator
def calculate_area(length: float, width: float) -> float:
    return length * width

area = calculate_area(5, 10)
print(f"Площадь прямоугольника: {area}")