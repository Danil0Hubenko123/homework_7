import argparse
import shutil
from pathlib import Path

def recursive_copy_and_sort(source_path: Path, destination_path: Path):
    """
    Рекурсивно обробляє файли у вихідній директорії, копіює їх 
    до директорії призначення та сортує за розширенням.
    """
    
    # Створення директорії призначення, якщо вона не існує
    destination_path.mkdir(exist_ok=True)
    
    print(f"--- Обробка директорії: {source_path} ---")

    try:
        # Перебір усіх елементів у поточній директорії
        for item in source_path.iterdir():
            
            try:
                if item.is_dir():
                    # 2. Рекурсивне читання директорій
                    
                    # Перевіряємо, чи це не директорія призначення, щоб уникнути нескінченної рекурсії
                    if item.resolve() != destination_path.resolve():
                        print(f"  Рекурсивно викликаю для директорії: {item.name}")
                        recursive_copy_and_sort(item, destination_path)
                    else:
                        print(f"  Пропускаю директорію призначення: {item.name}")
                        
                elif item.is_file():
                    # 3. Копіювання файлів
                    
                    # Отримуємо розширення файлу (з крапкою, наприклад, ".jpg")
                    # Якщо розширення відсутнє, використовуємо "no_extension"
                    extension = item.suffix.lstrip('.').lower() or "no_extension"
                    
                    # Створення шляху до піддиректорії (наприклад, dist/images)
                    target_subdir = destination_path / extension
                    target_subdir.mkdir(exist_ok=True)
                    
                    # Створення повного шляху до нового файлу
                    target_file = target_subdir / item.name
                    
                    # Копіювання файлу
                    shutil.copy2(item, target_file)
                    print(f"Копія: {item.name} -> {extension}/")
                
            except PermissionError:
                # 4. Обробка винятків (наприклад, помилки доступу)
                print(f"Помилка доступу до елемента: {item}. Пропущено.")
            except OSError as e:
                # Обробка інших помилок файлової системи
                print(f"Помилка операції з елементом: {item}: {e}")
                
    except FileNotFoundError:
        print(f"\n Помилка: Вихідна директорія не знайдена: {source_path}")
        return
    except PermissionError:
        print(f"\n Помилка: Немає доступу до вихідної директорії: {source_path}")
        return

def main():
    # 1. Парсинг аргументів
    
    parser = argparse.ArgumentParser(description="Рекурсивно копіює та сортує файли за розширенням.")
    
    parser.add_argument(
        "source", 
        type=str, 
        help="Шлях до вихідної директорії, з якої копіюватимуться файли."
    )
    
    parser.add_argument(
        "-d", "--destination", 
        type=str, 
        default="dist", 
        help="Шлях до директорії призначення (за замовчуванням: 'dist')."
    )

    args = parser.parse_args()

    source_path = Path(args.source)
    destination_path = Path(args.destination)

    print("=" * 50)
    print(f"Джерело (Source): {source_path.resolve()}")
    print(f"Призначення (Destination): {destination_path.resolve()}")
    print("=" * 50)
    
    # Запуск основної функції
    recursive_copy_and_sort(source_path, destination_path)
    
    print("\n" + "=" * 50)
    print("Копіювання та сортування завершено.")
    print("=" * 50)

if __name__ == "__main__":
    main()
    
    