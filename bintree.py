class Node:
    def __init__(self):
        self.value = None
        self.left = None
        self.right = None
def is_integer_token(token):
    if len(token) == 0:
        return False
    start = 0
    if token[0] == '-' or token[0] == '+':
        start = 1
        if len(token) == 1:
            return False
    i = start
    while i < len(token):
        if token[i] < '0' or token[i] > '9':
            return False
        i += 1
    return True
def is_valid_code(code):
    if len(code) == 0:
        return False
    i = 0
    while i < len(code):
        if code[i] != '0' and code[i] != '1':
            return False
        i += 1
    return True
def parse_pairs(text):
    tokens = text.split()

    if len(tokens) % 2 != 0:
        raise ValueError(
            "нечётное количество элементов - каждому числу должен соответствовать код"
        )
    pairs = []
    i = 0
    while i < len(tokens):
        value_token = tokens[i]
        code_token = tokens[i + 1]
        if not is_integer_token(value_token):
            raise ValueError("значение '" + value_token + "' не является целым числом")
        if not is_valid_code(code_token):
            raise ValueError("код '" + code_token + "' содержит символы, кроме 0 и 1")
        pairs.append((int(value_token), code_token))
        i += 2
    return pairs
def insert(root, code, value):
    current = root
    i = 0
    while i < len(code):
        bit = code[i]
        if bit == '0':
            if current.left is None:
                current.left = Node()
            current = current.left
        else:
            if current.right is None:
                current.right = Node()
            current = current.right
        i += 1
    if current.value is not None:
        return False
    current.value = value
    return True
def build_tree(pairs):
    root = Node()
    root.value = 0
    conflicts = []
    i = 0
    while i < len(pairs):
        value, code = pairs[i]
        if not insert(root, code, value):
            conflicts.append("на код '" + code + "' претендует более одного значения")
        i += 1
    return root, conflicts
def collect_missing_codes(node, code, missing):
    if node is None:
        return
    if node.value is None:
        missing.append(code)
    collect_missing_codes(node.left, code + "0", missing)
    collect_missing_codes(node.right, code + "1", missing)
def print_tree(node, code):
    if node is None:
        return
    label = code
    if code == "":
        label = "корень"
    print("  " + label + " -> " + str(node.value))
    print_tree(node.left, code + "0")
    print_tree(node.right, code + "1")
def load_tree_from_file(filename):
    try:
        file = open(filename, 'r')
        text = file.read()
        file.close()
    except FileNotFoundError:
        return None, "файл '" + filename + "' не найден"
    except OSError:
        return None, "не удалось прочитать файл '" + filename + "'"
    try:
        pairs = parse_pairs(text)
    except ValueError as error:
        return None, "ошибка формата данных: " + str(error)
    if len(pairs) == 0:
        return None, "файл не содержит данных"
    root, conflicts = build_tree(pairs)
    missing = []
    collect_missing_codes(root, "", missing)
    if len(conflicts) > 0 or len(missing) > 0:
        message = "дерево построить нельзя:\n"
        i = 0
        while i < len(conflicts):
            message += "  - " + conflicts[i] + "\n"
            i += 1
        i = 0
        while i < len(missing):
            message += "  - отсутствует значение для промежуточного кода '" + missing[i] + "'\n"
            i += 1
        return None, message
    return root, None
def show_menu():
    """Печатает пункты меню."""
    print()
    print("=== Построение бинарного дерева по двоичным кодам ===")
    print("1. Загрузить данные из файла и построить дерево")
    print("2. Показать построенное дерево")
    print("3. Выход")
def run():
    """Основной цикл программы: меню в while-цикле, без выхода по умолчанию."""
    current_root = None
    while True:
        show_menu()
        choice = input("Выберите пункт: ")
        if choice == "1":
            filename = input("Введите путь к файлу с данными: ")
            root, error = load_tree_from_file(filename)
            print()
            if error is not None:
                print("Ошибка: " + error)
                current_root = None
            else:
                current_root = root
                print("Дерево построено")
        elif choice == "2":
            print()
            if current_root is None:
                print("Дерева пока нет, сначала выберите пункт 1")
            else:
                print("Структура дерева (код -> значение):")
                print_tree(current_root, "")
        elif choice == "3":
            print()
            print("Завершение программы")
            break
        else:
            print()
            print("Некорректный ввод")
run()
