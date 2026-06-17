def append_to_file(text: str, filename: str) -> None:
    with open(filename, "a", encoding="utf-8") as f:
        f.write("\n" + text)
        
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    for index, line in enumerate(lines):
        if (index + 1) % 2 == 0:
            print(line.strip())


with open("example.txt", "w", encoding="utf-8") as f:
    f.write("Первая строка\nВторая строка\nТретья строка\nЧетвертая строка")

print("--- Вывод четных строк после добавления Пятой ---")
append_to_file("Пятая строка", "example.txt")