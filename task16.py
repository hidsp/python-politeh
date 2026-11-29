import re
from collections import Counter


def text_stats(text):
    words = re.findall(r"[A-Za-zА-Яа-яЁё]+", text.lower())
    if not words:
        return (0, 0, "")

    word_count = len(words)
    unique_count = len(set(words))
    most_common = Counter(words).most_common(1)[0][0]

    return (word_count, unique_count, most_common)


# Примеры
print(text_stats("Привет, мир! Привет, Python."))  # (5, 4, 'привет')
print(text_stats("один два два три"))            # (4, 3, 'два')
print(text_stats("!!!"))                           # (0, 0, '')