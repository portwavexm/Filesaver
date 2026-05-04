import os

def display_menu():
    print("\nМеню:")
    print("1. Создать файл")
    print("2. Выход")
    
    
def create_file():
    print("\n--- Создание нового файла ---")
    print("Введите содержимое файла(для завершения ввода оставьте пустую строку):")
    1
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
        
    if not lines:
        print("Содержимое файла пусто.Файл не будет создан.")
        return
    
    file_path = input("Введите путь для сохранения файл: ").strip()
    if not file_path:
        print("Путь не указан.")
        return
    
    directory = os.path.dirname(file_path)
    if directory and not os.path.exists(directory):
        try:
            os.makedirs(directory)
        except Exception as e:
            print(f"Ошибка при создании директорий:{e}")
            return
        
    try:
        with open(file_path, "w", encoding= 'utf-8') as f:
            f.write("\n".join(lines))
        print(f"Файл успешно сохранен: {file_path}")
    except Exception as e:
        print(f"Ошибка при сохранении файла:{e}")
        
def main():
    while True:
        display_menu()
        choice = input("Выберите пункт меню: ").strip()
        if choice == "1":
            create_file()
        elif choice == "2":
            print("Выход из программы.")
            break
        else:
            print("Неверный ввод,пожалуйста выберите 1 или 2.")
            
if __name__ == "__main__":
    main()