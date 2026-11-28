# импортируем функции
import json
import os

# загружаем список записей из JSON.
def load_records(path):
    if not os.path.exists(path):
        return [], None, True

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except UnicodeDecodeError as e:
        return None, f"файл не в кодировке UTF-8: {e}", False
    except json.JSONDecodeError as e:
        return None, f"JSON повреждён: {e}", False
    except OSError as e:
        return None, f"ошибка чтения: {e}", False

    return data, None, False

# cохраняем список в JSON UTF-8.
# возвращаем (True, None) при успехе или (False, "причина") при ошибке.
def save_records(path, records):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=2)
        return True, None
    except OSError as e:
        return False, f"ошибка записи: {e}"

