# частоты слов (1)
# считаем сколько раз каждое слово встречается в тексте и делаем словарь {слово: количество}
def word_counts(text):
    lowered = text.lower()
    raw_words = lowered.split()

    cleaned = []
    for word in raw_words:
        word = word.strip(".,!?;:")
        if word:
            cleaned.append(word)

    counts = {}
    for word in cleaned:
        counts[word] = counts.get(word,0)+1
    return counts

# печатаем пары «слово: количество» по алфавиту
def print_word_counts(counts):
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")

# учебные интересы (2)
# отсортированный список общих тем
def common_topics(first, second):
    return sorted(set(first) & set(second))
# отсортированный список всех уникальных тем
def all_topics(first, second):
    return sorted(set(first) | set(second))

# индивидуальный вариант №2
# словарь {категория: сумма amount}
def totals_by_category(records):
    totals = {}
    for record in records:
        category = record["category"]
        amount = record["amount"]
        totals[category] = totals.get(category,0)+amount
    return totals

# прописываем названия записей указанной категории в исходном порядке
def titles_in_category(records, category):
    title = []
    for record in records:
        if record["category"] == category:
            title.append(record["title"])
    return title

# дополнительно
# пары (category, total) по убыванию суммы
def summary_sorted_by_total(totals):
    pairs = list(totals.items())
    return sorted(pairs, key=lambda p: (-p[1], p[0]))

if __name__ == "__main__":
    # (1)
    print("Частоты слов: ")
    sample = "Python, python! SQL; git? python."
    print_word_counts(word_counts(sample))

    # (2)
    print("\n Общие и все темы: ")
    a = ["python", "sql", "python"]
    b = ["sql", "git"]
    print("Общие: ", common_topics(a, b))
    print("Все: ", all_topics(a, b))

    # запись и пара (3)
    # создаем словарь с ключами title и hours, добавляем ключ completed
    print("\n Запись и кортеж: ")
    record = {"title": "Python", "hours": 4}
    print("До: ", record)
    record["hours"] = 6
    record["completed"] = False
    print("После: ", record)

# создаем кортеж и распаковываем в две переменные
    pair = (record["title"], record["hours"])
    name, hours = pair
    print(f"Пара: {name}, {hours} ч")

    # индивидуальный вариант №2
    print("\n Сводка по категориям: ")
    records = [{"title": "Война и мир", "category": "классика", "amount": 3}, {"title": "Преступление и наказание", "category": "классика", "amount": 2}, {"title": "Мастер и Маргарита", "category": "классика", "amount": 5}, {"title": "451° по Фарингейту", "category": "фантастика", "amount": 4}, {"title": "Солярис", "category": "фантастика", "amount": 1}, {"title": "Убийство в Восточном экспрессе", "category": "детектив", "amount": 2},]

    # (1)
    total = totals_by_category(records)
    for category in sorted(total):
        print(f"{category}: {total[category]}")

    # дополнительно
    print("\n По убыванию суммы: ")
    for category, total in summary_sorted_by_total(total):
        print(f"{category}: {total}")

    # индивидуальный вариант №2
    user_category = input("\n Введите категорию для поиска: ").strip()
    found = titles_in_category(records, user_category)
    print("Найдено: ", found if found else "[]")
