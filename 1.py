import math

task1 = [x**2 for x in range(1, 11)]

days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
task2 = {day: i + 1 for i, day in enumerate(days)}

libs = ["Django", "FastAPI", "Numpy", "PYTHON", "Pandas", "FASTAPI", "Python", "random"]
task3 = {lib.lower() for lib in libs}

nums = [1, 3, 4, 87, 98, 15, 7, 4]
task4 = [x for x in nums if x % 2 == 0]

task5 = {x: math.factorial(x) for x in range(1, 6)}

print(f"1. {task1}")
print(f"2. {task2}")
print(f"3. {task3}")
print(f"4. {task4}")
print(f"5. {task5}")