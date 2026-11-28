# проверяем структуру списка задач, при ошибке выводим ValueError.
def validate_todos(data):
    if not isinstance(data, list):
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()  # сюда складываем уже встреченные id
    for index, item in enumerate(data):
        if not isinstance(item, dict):
            raise ValueError(f"Запись #{index}: ожидался объект (словарь)")

        if "id" not in item:
            raise ValueError(f"Запись #{index}: нет поля id")
        if type(item["id"]) is not int or item["id"] <= 0:
            raise ValueError(f"Запись #{index}: id должен быть положительным целым")
        if item["id"] in seen_ids:
            raise ValueError(f"Запись #{index}: id={item['id']} повторяется")
        seen_ids.add(item["id"])

        if "userId" not in item:
            raise ValueError(f"Запись #{index}: нет поля userId")
        if type(item["userId"]) is not int or item["userId"] <= 0:
            raise ValueError(f"Запись #{index}: userId должен быть положительным целым")

        if "title" not in item:
            raise ValueError(f"Запись #{index}: нет поля title")
        if not isinstance(item["title"], str) or not item["title"].strip():
            raise ValueError(f"Запись #{index}: title должен быть непустой строкой")

        if "completed" not in item:
            raise ValueError(f"Запись #{index}: нет поля completed")
        if type(item["completed"]) is not bool:
            raise ValueError(f"Запись #{index}: completed должен быть true/false")

# сколько выполненных задач у каждого пользователя (включая 0).
def completion_counts(todos):
    counts = {}
    for item in todos:
        user = item["userId"]
        if user not in counts:
            counts[user] = 0
        if item["completed"]:
            counts[user] += 1
    return counts

# список id пользователей с максимальным числом выполненных задач.
def top_users(counts):
    if not counts:
        return []
    best = max(counts.values())
    if best == 0:
        return []
    return sorted(user for user, count in counts.items() if count == best)

# индивидуальный вариант 5
def select_tasks(todos, user_id, parameter=None):
    if type(parameter) is not int or parameter < 0:
        raise ValueError("Нужен целый неотрицательный порог id")
    return [item for item in todos if item["userId"] == user_id and item["id"] <= parameter]

# выполненные задачи лидеров в исходном порядке.
def leader_completed_tasks(todos, leaders):
    leaders_set = set(leaders)
    return [item for item in todos if item["completed"] and item["userId"] in leaders_set]
