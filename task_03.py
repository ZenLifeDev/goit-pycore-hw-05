import sys


def parse_log_line(line: str) -> dict:
    """
    Розібрати один рядок лог-файлу на складові частини.

    Args:
        line (str): Рядок лог-файлу у форматі "YYYY-MM-DD HH:MM:SS LEVEL Message".

    Returns:
        dict: Словник з ключами date, time, level, message.
    """
    # Розділити рядок на 4 частини: дата, час, рівень, повідомлення
    parts = line.split(" ", 3)
    return {
        "date": parts[0],
        "time": parts[1],
        "level": parts[2],
        "message": parts[3].strip()
    }


def load_logs(file_path: str) -> list:
    """
    Завантажити лог-файл та повернути список словників.

    Args:
        file_path (str): Шлях до файлу логів.

    Returns:
        list: Список словників з розібраними рядками логу.
    """
    logs = []

    try:
        # Відкрити файл та прочитати кожен рядок
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                # Пропустити порожні рядки
                stripped = line.strip()
                if not stripped:
                    continue

                # Розібрати рядок та додати до списку
                logs.append(parse_log_line(stripped))

    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    """
    Відфільтрувати записи логу за рівнем логування.

    Args:
        logs (list): Список словників із записами логу.
        level (str): Рівень логування для фільтрації (INFO, ERROR, DEBUG, WARNING).

    Returns:
        list: Список записів, що відповідають вказаному рівню.
    """
    # Використати filter() для відбору записів із потрібним рівнем
    return list(filter(lambda log: log["level"] == level.upper(), logs))


def count_logs_by_level(logs: list) -> dict:
    """
    Підрахувати кількість записів для кожного рівня логування.

    Args:
        logs (list): Список словників із записами логу.

    Returns:
        dict: Словник виду {рівень: кількість}.
    """
    counts = {}

    # Пройтись по всіх записах та підрахувати кожен рівень
    for log in logs:
        level = log["level"]
        # Збільшити лічильник або створити новий
        counts[level] = counts.get(level, 0) + 1

    return counts


def display_log_counts(counts: dict) -> None:
    """
    Вивести таблицю зі статистикою по рівнях логування.

    Args:
        counts (dict): Словник виду {рівень: кількість}.
    """
    # Вивести заголовок таблиці
    print("Рівень логування | Кількість")
    print("-----------------|----------")

    # Вивести рядок для кожного рівня
    for level, count in counts.items():
        print(f"{level:<17}| {count}")


def main() -> None:
    """
    Запустити аналіз лог-файлу з аргументами командного рядка.
    """
    # Перевірити наявність аргументу зі шляхом до файлу
    if len(sys.argv) < 2:
        print("Usage: python task_03.py <path_to_logfile> [level]")
        sys.exit(1)

    # Отримати шлях до файлу з аргументів
    file_path = sys.argv[1]

    # Завантажити та проаналізувати логи
    logs = load_logs(file_path)
    counts = count_logs_by_level(logs)

    # Вивести загальну статистику
    display_log_counts(counts)

    # Якщо вказано рівень — вивести деталі
    if len(sys.argv) >= 3:
        level = sys.argv[2]
        filtered = filter_logs_by_level(logs, level)

        print(f"\nДеталі логів для рівня '{level.upper()}':")
        # Вивести кожен відфільтрований запис
        for log in filtered:
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()
