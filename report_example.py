"""Самостоятельный пример из PDF: 33 буквы, ключ маяк, 358 букв."""
from collections import Counter

ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
N = len(ALPHABET)
INDEX = {char: i for i, char in enumerate(ALPHABET)}

def normalize(text):
    return "".join(char for char in text.lower() if char in INDEX)

def count_ngrams(text, n):
    if n < 1:
        raise ValueError("Длина n-граммы должна быть положительной")
    text = normalize(text)
    return Counter(text[i:i + n] for i in range(len(text) - n + 1))

def check_key(key):
    key = key.lower().strip()
    if not key or any(char not in INDEX for char in key):
        raise ValueError("Ключ должен состоять из русских букв")
    return key

def transform(text, key, direction):
    text = normalize(text)
    key = check_key(key)
    result = []
    for i, char in enumerate(text):
        shift = INDEX[key[i % len(key)]]
        number = (INDEX[char] + direction * shift) % N
        result.append(ALPHABET[number])
    return "".join(result)

def vigenere_encrypt(text, key):
    return transform(text, key, 1)

def vigenere_decrypt(cipher, key):
    return transform(cipher, key, -1)

def print_top(text, n, title):
    counts = count_ngrams(text, n)
    total = sum(counts.values())
    print("\n" + title)
    for item, count in counts.most_common(10):
        percent = count / total * 100 if total else 0
        print(f"{item}: {count}, {percent:.2f}%")

sample = """
криптография изучает способы защиты сообщений. классические
шифры помогают понять, почему повторяющиеся закономерности
языка могут раскрывать устройство преобразования. если один и тот
же ключ многократно применяется к длинному сообщению, в шифротексте
появляются статистические зависимости. задача анализа состоит
в том, чтобы обнаружить эти зависимости и проверить предполагаемый
ключ обратным преобразованием.
"""

def main():
    clean = normalize(sample)
    key = "маяк"
    print("Букв:", len(clean))
    print_top(clean, 1, "Частые буквы")
    print_top(clean, 2, "Биграммы")
    print_top(clean, 3, "Триграммы")
    cipher = vigenere_encrypt(clean, key)
    print("\nШифротекст:", cipher)
    print("Проверка:", vigenere_decrypt(cipher, key) == clean)

if __name__ == "__main__":
    main()
