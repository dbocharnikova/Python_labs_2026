# проверяем весь список записей, не изменяя исходный список
def validate_records(records):
    if not isinstance(records, list):
        return False, "корень JSON должен быть списком"

    seen_ids = set()  # собранные id, чтобы ловить дубликаты
    for index, record in enumerate(records, start=1):
        where = f"запись #{index}"

        if not isinstance(record, dict):
            return False, f"{where}: должна быть словарём"

        for key in ("id", "title", "category", "amount", "completed"):
            if key not in record:
                return False, f"{where}: нет обязательного ключа '{key}'"

        rid = record["id"]
        # bool — подкласс int в Python, поэтому проверяем bool отдельно:
        if isinstance(rid, bool) or not isinstance(rid, int) or rid <= 0:
            return False, f"{where}: id должен быть положительным целым"
        if rid in seen_ids:
            return False, f"{where}: повторяющийся id={rid}"
        seen_ids.add(rid)

        for key in ("title", "category"):
            value = record[key]
            if not isinstance(value, str) or not value.strip():
                return False, f"{where}: {key} должен быть непустой строкой"

        amount = record["amount"]
        if isinstance(amount, bool) or not isinstance(amount, int) or amount < 0:
            return False, f"{where}: amount должен быть целым >= 0"

        if not isinstance(record["completed"], bool):
            return False, f"{where}: completed должен быть bool"

    return True, ""

# вернули следующий свободный id (max+1 или 1 для пустого списка).
def next_id(records):
    if not records:
        return 1
    return max(r["id"] for r in records) + 1

# добавили новую запись.
def add_record(records, title, category, amount):
    record = {
        "id": next_id(records),
        "title": title.strip(),            # title/category обрезаются по краям (strip). Предполагается, что
        "category": category.strip(),      # вызывающий код уже проверен, что строки не пустые и amount — int >= 0
        "amount": amount,
        "completed": False, # статус — False возвращает добавленный словарь.
    }
    records.append(record)
    return record            # список records изменяется на месте.

# находим записи по подстроке названия без учёта регистра.
def find_records(records, query):
    q = query.strip().lower()
    if not q:
        return []            # пустой запрос -> [] возвращает новый список, исходные записи не изменяются.
    return [r for r in records if q in r["title"].lower()]

# устанавливаем статус completed у записи с id=record_id.
def set_completed(records, record_id, completed):
    for r in records:
        if r["id"] == record_id:
            r["completed"] = completed
            return True    # возвращаем True при успехе и False, если такого id нет.
    return False           # список изменяется на месте.

# удаляем запись по id: True — удалили, False — id не найден.
def delete_record(records, record_id):
    for i, r in enumerate(records):
        if r["id"] == record_id:
            del records[i]
            return True
    return False

# подсчитываем статистику, ничего не меняем.
def statistics(records):
    total_amount = 0
    completed_count = 0
    by_category = {}

    for r in records:
        total_amount += r["amount"]
        if r["completed"]:
            completed_count += 1
        cat = r["category"].strip()
        by_category[cat] = by_category.get(cat, 0) + r["amount"]

    return {
        "total": len(records),
        "completed": completed_count,
        "pending": len(records) - completed_count,
        "total_amount": total_amount,
        "by_category": by_category,
    }

# фильтр
# вернули новый список невыполненных записей (порядок сохраняется).
# def only_pending(records):
#     return [r for r in records if not r["completed"]]