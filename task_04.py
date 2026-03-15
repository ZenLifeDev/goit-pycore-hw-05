def parse_input(user_input: str) -> tuple:
    """
    Розбити введений рядок на команду та список аргументів.

    Args:
        user_input (str): Рядок, введений користувачем.

    Returns:
        tuple: Кортеж (команда, [аргументи]), де команда — рядок у нижньому регістрі.
    """
    # Розбити введення на частини та виділити команду
    cmd, *args = user_input.split()
    return cmd.strip().lower(), args


def input_error(func):
    """
    Декоратор для обробки помилок введення користувача.

    Перехоплює KeyError, ValueError та IndexError і повертає
    відповідне повідомлення замість завершення програми.
    """
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            # Контакт не знайдено у словнику
            return "Contact not found."
        except ValueError:
            # Неправильна кількість аргументів або неправильний формат
            return "Enter the argument for the command"
        except IndexError:
            # Аргументів менше ніж потрібно
            return "Enter the argument for the command"

    return inner


@input_error
def add_contact(args: list, contacts: dict) -> str:
    """
    Додати новий контакт або оновити існуючий.
    Команда: add [ім'я] [номер телефону]

    Args:
        args (list): Список аргументів — очікується [name, phone].
        contacts (dict): Словник контактів.

    Returns:
        str: Повідомлення про результат операції.
    """
    # Розпакувати аргументи — якщо їх не вистачає, виникне ValueError
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args: list, contacts: dict) -> str:
    """
    Змінити номер телефону існуючого контакту.
    Команда: change [ім'я] [новий номер]

    Args:
        args (list): Список аргументів — очікується [name, phone].
        contacts (dict): Словник контактів.

    Returns:
        str: Повідомлення про результат операції.
    """
    # Розпакувати аргументи
    name, phone = args

    # Перевірити існування контакту — якщо немає, виникне KeyError
    if name not in contacts:
        raise KeyError

    # Оновити номер телефону
    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args: list, contacts: dict) -> str:
    """
    Показати номер телефону контакту.
    Команда: phone [ім'я]

    Args:
        args (list): Список аргументів — очікується [name].
        contacts (dict): Словник контактів.

    Returns:
        str: Номер телефону або повідомлення про помилку.
    """
    # Отримати ім'я з аргументів
    name = args[0]

    # Повернути номер телефону — якщо немає, виникне KeyError
    return contacts[name]


def show_all(contacts: dict) -> str:
    """
    Показати всі збережені контакти.
    Команда: all

    Args:
        contacts (dict): Словник контактів.

    Returns:
        str: Список всіх контактів або повідомлення що контактів немає.
    """
    # Перевірити чи є хоч один контакт
    if not contacts:
        return "No contacts saved."

    # Зібрати всі контакти у рядок
    lines = [f"{name}: {phone}" for name, phone in contacts.items()]
    return "\n".join(lines)


def main() -> None:
    """
    Запустити головний цикл роботи бота-помічника.
    """
    # Ініціалізувати порожній словник контактів
    contacts = {}

    print("Welcome to the assistant bot!")

    while True:
        # Зчитати команду від користувача
        user_input = input("Enter a command: ").strip()

        # Захистити програму від порожнього вводу
        if not user_input:
            continue

        # Розібрати ввід на команду та аргументи
        command, args = parse_input(user_input)

        # Обробити команди виходу
        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
