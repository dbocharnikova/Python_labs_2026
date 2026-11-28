# окно поиска музыкальных занятий (дополнительное задание).
# импортируем функции
import tkinter as tk
from tkinter import ttk

import logic
import storage

DATA_FILE = "data.json"


# загружаем записи тем же storage, что и консольная версия
def main():
    records, error, missing = storage.load_records(DATA_FILE)
    if error:
        print(f"Ошибка загрузки: {error}")
        return
    if records is None:
        records = []

    # главное окно
    root = tk.Tk()
    root.title("Поиск музыкальных занятий")

    # переменные, привязанные к виджетам
    query = tk.StringVar()
    status = tk.StringVar(value="Введите подстроку названия")

    # обработчик кнопки «Найти»
    def do_find():
        q = query.get().strip()
        listbox.delete(0, tk.END)          # очистить список результатов
        if not q:
            status.set("Введите непустую подстроку")
            return
        found = logic.find_records(records, q)   # <-- та же функция, что в консоли
        if not found:
            status.set("Ничего не найдено")
            return
        for r in found:
            mark = "✓" if r["completed"] else "·"
            listbox.insert(
                tk.END,
                f"{mark} {r['id']:>2}. {r['title']} [{r['category']}] {r['amount']} мин"
            )
        status.set(f"Найдено: {len(found)}")

    # раскладка виджетов сверху вниз
    ttk.Label(root, text="Подстрока названия:").pack(padx=12, pady=(8, 0), anchor="w")
    ttk.Entry(root, textvariable=query, width=42).pack(padx=12, pady=4, fill="x")
    ttk.Button(root, text="Найти", command=do_find).pack(pady=4)
    ttk.Label(root, textvariable=status).pack(padx=12, pady=4)

    listbox = tk.Listbox(root, width=70, height=12)
    listbox.pack(padx=12, pady=(0, 12), fill="both", expand=True)

    # главный цикл событий — окно живёт, пока его не закроют
    root.mainloop()


if __name__ == "__main__":
    main()