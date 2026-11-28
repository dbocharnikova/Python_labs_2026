# импортируем функции
import sys

import logic
import storage

DATA_FILE = "data.json"


# вспомогательные функции ввода
def input_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Значение не должно быть пустым. Попробуйте ещё раз.")    # спрашиваем, пока не введут непустую строку, возвращаем её без пробелов по краям.

# спрашиваем целое число >= 0.
def input_int_non_negative(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Нужно целое число. Попробуйте ещё раз.")
            continue
        if value < 0:
            print("Число должно быть не меньше 0.")
            continue
        return value

# cпрашиваем целое число (id).
def input_id(prompt="Введите ID: "):
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("ID должен быть целым числом.")


# пункты меню
def show_records(records):
    if not records:
        print("Нет записей.")
        return
    print(f"{'ID':>3} | {'Название':<30} | {'Категория':<12} | {'Минут':>5} | Статус")
    print("-" * 80)
    for r in sorted(records, key=lambda x: x["id"]):
        status = "выполнено" if r["completed"] else "не выполнено"
        print(f"{r['id']:>3} | {r['title']:<30} | {r['category']:<12} | {r['amount']:>5} | {status}")


def cmd_add(records):
    title = input_non_empty("Название занятия: ")
    category = input_non_empty("Категория (гитара/вокал/пианино/…): ")
    amount = input_int_non_negative("Длительность в минутах: ")
    record = logic.add_record(records, title, category, amount)
    print(f"Добавлена запись с ID {record['id']}.")


def cmd_find(records):
    query = input_non_empty("Подстрока названия: ")
    found = logic.find_records(records, query)
    if not found:
        print("Ничего не найдено.")
        return
    print(f"Найдено: {len(found)}")
    for r in sorted(found, key=lambda x: x["id"]):
        status = "выполнено" if r["completed"] else "не выполнено"
        print(f"  {r['id']}. {r['title']} [{r['category']}], {r['amount']} мин — {status}")


def cmd_toggle(records):
    rid = input_id()
    target = next((r for r in records if r["id"] == rid), None)
    if target is None:
        print(f"Запись с ID {rid} не найдена. Ничего не изменено.")
        return
    while True:
        answer = input("Новый статус (1 — выполнено, 0 — не выполнено): ").strip()
        if answer in ("0", "1"):
            new_status = (answer == "1")
            break
        print("Введите 0 или 1.")
    logic.set_completed(records, rid, new_status)
    print(f"Статус записи {rid}: {'выполнено' if new_status else 'не выполнено'}.")


def cmd_delete(records):
    rid = input_id()
    target = next((r for r in records if r["id"] == rid), None)
    if target is None:
        print(f"Запись с ID {rid} не найдена. Ничего не удалено.")
        return
    answer = input(f"Удалить «{target['title']}»? (да/нет): ").strip().lower()
    if answer != "да":
        print("Удаление отменено.")
        return
    logic.delete_record(records, rid)
    print(f"Запись {rid} удалена.")


def cmd_stats(records):
    s = logic.statistics(records)
    print(f"Всего записей:       {s['total']}")
    print(f"Выполнено:           {s['completed']}")
    print(f"Не выполнено:        {s['pending']}")
    print(f"Суммарная длительность: {s['total_amount']} мин")
    if s["by_category"]:
        print("По категориям:")
        for cat in sorted(s["by_category"]):
            print(f"  {cat}: {s['by_category'][cat]} мин")


def cmd_save(records):
    ok, error = storage.save_records(DATA_FILE, records)
    if ok:
        print(f"Данные сохранены в {DATA_FILE}.")
    else:
        print(f"Не удалось сохранить: {error}")

# cпрашиваем про сохранение при выходе: True — можно выходить, False — остаться.
def ask_save_on_exit(records):
    while True:
        answer = input("Сохранить данные перед выходом? (да/нет): ").strip().lower()
        if answer == "да":
            ok, error = storage.save_records(DATA_FILE, records)
            if ok:
                print("Сохранено.")
                return True
            print(f"Ошибка сохранения: {error}. Остаёмся в меню.")
            return False
        if answer == "нет":
            return True
        print("Ответьте «да» или «нет».")


# основной цикл

MENU = (
    "\n=== План музыкальных занятий ===\n"
    "1. Показать записи\n"
    "2. Добавить запись\n"
    "3. Найти записи\n"
    "4. Изменить статус\n"
    "5. Удалить запись\n"
    "6. Показать статистику\n"
    "7. Сохранить данные\n"
    "8. Выйти\n"
)


def main():
    # загрузка
    records, error, missing = storage.load_records(DATA_FILE)
    if error:
        print(f"Не удалось загрузить {DATA_FILE}: {error}")
        print("Запуск прекращён. Файл не будет перезаписан.")
        sys.exit(1)

    if missing:
        print(f"Файл {DATA_FILE} не найден. Начинаем с пустого списка.")
    else:
        ok, reason = logic.validate_records(records)
        if not ok:
            print(f"Файл {DATA_FILE} содержит некорректные данные: {reason}")
            print("Запуск прекращён. Файл не будет перезаписан.")
            sys.exit(1)
        print(f"Загружено записей: {len(records)}.")

    # цикл меню
    while True:
        print(MENU)
        choice = input("Ваш выбор: ").strip()
        if choice == "1":
            show_records(records)
        elif choice == "2":
            cmd_add(records)
        elif choice == "3":
            cmd_find(records)
        elif choice == "4":
            cmd_toggle(records)
        elif choice == "5":
            cmd_delete(records)
        elif choice == "6":
            cmd_stats(records)
        elif choice == "7":
            cmd_save(records)
        elif choice == "8":
            if ask_save_on_exit(records):
                print("До свидания!")
                return
        # фильтр
        # показать только невыполненные
#       elif choice == "9":
#             pending = logic.only_pending(records)
#             if not pending:
#                 print("Невыполненных записей нет.")
#             else:
#                 for r in pending:
#                     print(f"  {r['id']}. {r['title']} [{r['category']}] {r['amount']} мин")
        else:
            print("Неизвестная команда. Введите число от 1 до 8.")


if __name__ == "__main__":
    main()