# импортируем функции
import json
import socket
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

# указываем папку, где лежит этот файл, так программа работает из любого каталога запуска.
BASE_DIR = Path(__file__).resolve().parent

# минимальная проверка, что это словарь и в нём есть логин-строка.
def check_profile(data):
    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Ответ не похож на профиль пользователя")

# сходили в сеть и вернули словарь профиля.
def fetch_profile(login):
    if not login.strip():
        raise ValueError("Логин не должен быть пустым")
    url = "https://api.github.com/users/" + quote(login.strip(), safe="")
    request = Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "python-course-lab11", })
    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))
    check_profile(data)
    return data

# прочитали локальный пример профиля из файла.
def load_profile_sample(path):
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    check_profile(data)
    return data

# общая функция вывода для сети и локального файла.
def show_profile(data):
    print("Профиль пользователя:")
    for field in ("login", "id", "name", "company", "blog", "public_repos"):
        print(f"  {field}: {data.get(field)!r}")


def save_profile(data):
    output = BASE_DIR / "profile.json"
    with open(output, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    print(f"Профиль сохранён в {output.name}")

# консольное меню выбора источника.
def choose_source():
    print("Выберите источник профиля:")
    print("  1 — сеть (api.github.com)")
    print("  2 — локальный пример profile_sample.json")
    while True:
        choice = input("Ваш выбор [1/2]: ").strip()
        if choice in {"1", "2"}:
            return choice
        print("Введите 1 или 2.")


def main():
    choice = choose_source()
    try:
        if choice == "1":
            login = input("Логин GitHub: ")
            data = fetch_profile(login)
        else:
            data = load_profile_sample(BASE_DIR / "profile_sample.json")

        # общая обработка результата для обоих источников
        show_profile(data)
        save_profile(data)

    except HTTPError as error:
        print(f"Сервер вернул HTTP {error.code}")
    except (URLError, TimeoutError, socket.timeout):
        print("Не удалось получить ответ по сети")
    except (ValueError, UnicodeError) as error:
        print(f"Ошибка данных: {error}")
    except OSError as error:
        print(f"Ошибка доступа: {error}")


if __name__ == "__main__":
    main()