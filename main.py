def read_set_from_file(file_path):
    """Читает множество из файла (элементы через запятую, пробел или с новой строки)"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read().strip()
    
    # Пробуем разные разделители
    if ',' in content:
        elements = [x.strip() for x in content.split(',')]
    elif '\n' in content:
        elements = [x.strip() for x in content.split('\n')]
    else:
        elements = content.split()
    
    # Убираем пустые строки
    elements = [x for x in elements if x]
    return set(elements)

def set_calculator(file1_path, file2_path):
    """Калькулятор множеств с интерактивным меню"""
    try:
        set1 = read_set_from_file(file1_path)
        set2 = read_set_from_file(file2_path)
    except FileNotFoundError as e:
        print(f"Ошибка: {e}")
        return
    
    print(f"Множество A из '{file1_path}': {set1}")
    print(f"Множество B из '{file2_path}': {set2}")
    print()
    
    while True:
        print("=" * 50)
        print("Операции над множествами (из реляционной алгебры):")
        print("1. Объединение (A ∪ B)")
        print("2. Пересечение (A ∩ B)")
        print("3. Разность A - B")
        print("4. Разность B - A")
        print("5. Симметрическая разность (A △ B)")
        print("6. Декартово произведение (A × B)")
        print("7. Проверка: A ⊆ B (A является подмножеством B)")
        print("8. Проверка: A ⊇ B (A является надмножеством B)")
        print("9. Проверка: A = B")
        print("0. Выход")
        print("=" * 50)
        
        choice = input("Выберите операцию (0-9): ").strip()
        
        if choice in ['0', 'exit', 'quit', 'выход', 'q']:
            print("Выход из программы. До свидания!")
            break
        
        try:
            if choice == '1':
                result = set1 | set2
                print(f"\nРезультат объединения: {result}")
            elif choice == '2':
                result = set1 & set2
                print(f"\nРезультат пересечения: {result}")
            elif choice == '3':
                result = set1 - set2
                print(f"\nРезультат разности A - B: {result}")
            elif choice == '4':
                result = set2 - set1
                print(f"\nРезультат разности B - A: {result}")
            elif choice == '5':
                result = set1 ^ set2
                print(f"\nРезультат симметрической разности: {result}")
            elif choice == '6':
                result = set1 × set2 if hasattr(set1, '__mul__') else {(a, b) for a in set1 for b in set2}
                print(f"\nРезультат декартова произведения:")
                for item in result:
                    print(f"  {item}")
            elif choice == '7':
                result = set1.issubset(set2)
                print(f"\nA ⊆ B: {result}")
            elif choice == '8':
                result = set1.issuperset(set2)
                print(f"\nA ⊇ B: {result}")
            elif choice == '9':
                result = set1 == set2
                print(f"\nA = B: {result}")
            else:
                print("\nНеверный выбор. Попробуйте снова.")
                continue
            
        except Exception as e:
            print(f"\nОшибка при выполнении операции: {e}")
        
        print()
        input("Нажмите Enter для продолжения...")
        print()

# Пример использования:
if __name__ == "__main__":
    print("Калькулятор множеств")
    print("Введите пути к двум файлам с множествами")
    print("(элементы могут быть разделены запятыми, пробелами или переносами строк)\n")
    
    file1 = input("Путь к первому файлу: ").strip()
    file2 = input("Путь ко второму файлу: ").strip()
    
    set_calculator(file1, file2)