import argparse
import shutil
from pathlib import Path

# Створюємо унікальну назву файлу.
def get_unique_filename(destination_folder: Path, filename: str) -> Path:
    destination_path = destination_folder / filename

    if not destination_path.exists():
        return destination_path
    
    file_stem = destination_path.stem
    file_suffix = destination_path.suffix

    counter =1

    # Додаємо до назви файлу номер
    while True:
        new_filename = f"{file_stem}_{counter}{file_suffix}"
        new_path = destination_folder / new_filename

        if not new_path.exists():
            return new_path
        
        counter += 1

# Ф-я рекурсивно проходить папку/підпапку, копіює файл
def copy_files_recursively(source_dir: Path, destination_dir: Path) -> None:
    try:
        for item in source_dir.iterdir():
            try:
                if item.is_dir():
                    copy_files_recursively(item, destination_dir)

                elif item.is_file():
                    extension = item.suffix[1:].lower()

                    if extension == "":
                        extension = "no_extension"

                    target_folder = destination_dir / extension
                    target_folder.mkdir(parents=True, exist_ok=True)

                    target_path = get_unique_filename(target_folder, item.name)

                    shutil.copy2(item, target_path)

                    print(f"Скопійовано: {item} -> {target_path}")

            except PermissionError:
                print(f"Немає доступу до файлу або папки: {item}")

            except OSError as error:
                print(f"Помилка під час обробки {item}: {error}")

    except FileNotFoundError:
        print(f"Вихідну директорію не знайдено: {source_dir}")

    except PermissionError:
        print(f"Немає доступу до директорії: {source_dir}")

    except OSError as error:
        print(f"Помилка під час читаня директорії {source_dir}: {error}")

# Ф-я читає аргументи з cli і запускає копіювання
def main() -> None:
    parser = argparse.ArgumentParser(
        description="Рекурсивне копіювання файлів та сортування за роширенням."
    )
    # Перш. арг папка з якої беремо
    parser.add_argument(
        "source", help="Шлях до вихідної директорії"
    )

    # Друг. арг. папка результат, default-dist
    parser.add_argument(
        "destination",
        type=str,
        nargs="?",
        default="dist",
        help="Шлях до директорії призначення. За замовчуванням - dist"
    )

    args = parser.parse_args()

    source_dir = Path(args.source)
    destination_dir = Path(args.destination)

    # Перевірка чи існує вихідна папка
    if not source_dir.exists():
        print(f"Помилка: директорія {source_dir} не існує.")
        return
    
    if not source_dir.is_dir():
        print(f"Помилка: {source_dir} не є директорією.")
        return
    
    # Створюємо папку призначення
    destination_dir.mkdir(parents=True, exist_ok=True)

    # Запуск рекурсивного копіювання
    copy_files_recursively(source_dir, destination_dir)

    print("\nУсі доступні файли скопійовано та розсортовано.")

if __name__ == "__main__":
    main()