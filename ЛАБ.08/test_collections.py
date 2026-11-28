# импортируем функции
from collections_lab import (word_counts, common_topics, all_topics, totals_by_category, titles_in_category, summary_sorted_by_total, )

# проверка каждой записи
def check(name, condition):
    print(f"[{'OK' if condition else 'FAIL'}] {name}")
    return condition

# прописываем интерактивный запуск модуля
if __name__ == "__main__":
    ok = True

# частоты слов
    r = word_counts("Python, python! SQL")
    ok &= check('word_counts("Python, python! SQL") == {"python": 2, "sql": 1}', r == {"python": 2, "sql": 1},)
    ok &= check('word_counts("!!!") == {}', word_counts("!!!") == {})
    ok &= check('word_counts("") == {}', word_counts("") == {})

# общие и уникальные темы
    a, b = ["python", "sql", "python"], ["sql", "git"]
    ok &= check('common_topics(["python","sql","python"], ["sql","git"]) == ["sql"]', common_topics(a, b) == ["sql"],)
    ok &= check('all_topics(...) == ["git","python","sql"]', all_topics(a, b) == ["git", "python", "sql"],)
    ok &= check('common_topics([], ["sql"]) == []', common_topics([], ["sql"]) == [],)
    ok &= check('all_topics([], ["sql","git"]) == ["git","sql"]', all_topics([], ["sql", "git"]) == ["git", "sql"],)

# сводка и поиск
    records = [{"title": "A", "category": "основное", "amount": 4}, {"title": "B", "category": "дополнительное", "amount": 2}, {"title": "C", "category": "основное", "amount": 3},]
    ok &= check('totals_by_category(records) == {"основное": 7, "дополнительное": 2}', totals_by_category(records) == {"основное": 7, "дополнительное": 2},)
    ok &= check('titles_in_category(records, "основное") == ["A", "C"]', titles_in_category(records, "основное") == ["A", "C"],)
    ok &= check('titles_in_category(records, "нет") == []', titles_in_category(records, "нет") == [],)
    ok &= check('totals_by_category([]) == {}', totals_by_category([]) == {},)

# изменение исходных записей
    snapshot = [record.copy() for record in records]
    totals_by_category(records)
    titles_in_category(records, "основное")
    ok &= check("исходные records не изменены", records == snapshot)

#  дополнительно
    totals = totals_by_category(records)
    ok &= check("summary_sorted_by_total по сумме", summary_sorted_by_total(totals) == [("основное", 7), ("дополнительное", 2)],)

# результат проверки
    print()
    print("ИТОГ:", "все проверки пройдены" if ok else "ЕСТЬ ОШИБКИ")
