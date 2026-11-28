# импортируем функции
import json
from pathlib import Path

from analysis import (validate_todos, completion_counts, top_users, leader_completed_tasks, select_tasks,)

# указываем папку, где лежит этот файл, так программа работает из любого каталога запуска.
BASE_DIR = Path(__file__).resolve().parent

# читаем JSON и проверяем структуру, ничего не записываем.
def load_todos(path):
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    validate_todos(data)
    return data


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

# спрашиваем целое > 0, пока не введут корректно.
def ask_positive_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Нужно целое число, попробуйте ещё раз.")
            continue
        if value <= 0:
            print("Число должно быть положительным (больше нуля).")
            continue
        return value

# спрашиваем целое >= 0, пока не введут корректно.
def ask_non_negative_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Нужно целое число, попробуйте ещё раз.")
            continue
        if value < 0:
            print("Число должно быть неотрицательным (0 или больше).")
            continue
        return value


def main():
    path = BASE_DIR / "todos.json"

    try:
        todos = load_todos(path)
    except FileNotFoundError:
        print(f"Файл не найден: {path.name}")
        return
    except UnicodeDecodeError:
        print(f"Файл {path.name} не в кодировке UTF-8")
        return
    except json.JSONDecodeError as error:  # JSONDecodeError — подкласс ValueError, поэтому его ставим РАНЬШЕ ValueError
        print(f"Файл {path.name} — не корректный JSON: {error}")
        return
    except ValueError as error:
        print(f"Неверная структура данных: {error}")
        return
    except OSError as error:
        print(f"Ошибка доступа к файлу: {error}")
        return

    counts = completion_counts(todos)
    leaders = top_users(counts)

    print("Количество выполненных задач по пользователям:")
    for user, count in sorted(counts.items()):
        print(f"  пользователь {user}: {count}")
    if leaders:
        print("Лидеры по выполненным задачам:", ", ".join(str(u) for u in leaders))
    else:
        print("Лидеров нет: ни у кого нет выполненных задач")

    leaders_tasks = leader_completed_tasks(todos, leaders)
    try:
        save_json(BASE_DIR / "leaders.json", leaders_tasks)
    except OSError as error:
        print(f"Не удалось сохранить leaders.json: {error}")
        return
    print(f"leaders.json сохранён, id задач: {[t['id'] for t in leaders_tasks]}")

# индивидуальный вариант 5: задачи пользователя с id не больше порога
    user_id = ask_positive_int("Введите user_id: ")
    threshold = ask_non_negative_int("Введите порог id (целое ≥ 0): ")

    selected = select_tasks(todos, user_id, threshold)
    print(f"Найдено задач: {len(selected)}")
    for item in selected:
        print(f"  id={item['id']}  title={item['title']!r}  completed={item['completed']}")

    try:
        save_json(BASE_DIR / "selected.json", selected)
    except OSError as error:
        print(f"Не удалось сохранить selected.json: {error}")
        return
    print("Результат сохранён в selected.json")


if __name__ == "__main__":
    main()