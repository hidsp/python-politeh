def is_anagram(a, b):
    return sorted(a) == sorted(b)


# Примеры
print(is_anagram("silent", "listen"))  # True
print(is_anagram("aab", "abb"))        # False