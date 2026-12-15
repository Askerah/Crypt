"""Отдельный листинг: оценка периода и ключа без чтения исходника и ключа."""
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
N = len(ALPHABET)
INDEX = {letter: i for i, letter in enumerate(ALPHABET)}


def clean(text):
    return "".join(ch for ch in text.lower() if ch in INDEX)


def ic(text):
    if len(text) < 2:
        return 0.0
    counts = Counter(text)
    return sum(n * (n - 1) for n in counts.values()) / (
        len(text) * (len(text) - 1)
    )


def periods(cipher, maximum=12):
    result = []
    for length in range(1, min(maximum, len(cipher) // 2) + 1):
        columns = [cipher[i::length] for i in range(length)]
        mean_ic = sum(ic(col) for col in columns) / length
        result.append((length, mean_ic))
    return result


def best_shift(column, probabilities):
    counts = Counter(column)
    size = len(column)
    scores = []
    for shift in range(N):
        score = 0.0
        for plain in ALPHABET:
            encrypted = ALPHABET[(INDEX[plain] + shift) % N]
            observed = counts[encrypted]
            expected = size * probabilities[plain]
            score += (observed - expected) ** 2 / expected
        scores.append((score, shift))
    return min(scores)[1]


def decrypt(cipher, key):
    return "".join(
        ALPHABET[(INDEX[letter] - INDEX[key[i % len(key)]]) % N]
        for i, letter in enumerate(cipher)
    )


def main():
    cipher = clean((BASE / "cipher_example.txt").read_text(encoding="utf-8"))
    reference = clean((BASE / "text.txt").read_text(encoding="utf-8"))
    counts = Counter(reference)
    probabilities = {
        letter: (counts[letter] + 1) / (len(reference) + N)
        for letter in ALPHABET
    }
    scores = periods(cipher)
    for length, value in scores:
        print(f"Период {length:2}: IC = {value:.5f}")
    # Первый уверенный пик; кратные периоды также могут дать высокий IC.
    candidates = [length for length, value in scores if value >= 0.05]
    length = candidates[0] if candidates else max(scores, key=lambda x: x[1])[0]
    key = "".join(
        ALPHABET[best_shift(cipher[i::length], probabilities)]
        for i in range(length)
    )
    plaintext = decrypt(cipher, key)
    (BASE / "decrypted_example.txt").write_text(plaintext, encoding="utf-8")
    print("Предполагаемый период:", length)
    print("Восстановленный ключ:", key)
    print("Начало расшифровки:", plaintext[:120])


if __name__ == "__main__":
    main()
