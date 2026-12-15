"""Отдельный листинг: шифрование учебного фрагмента из отчёта."""
from pathlib import Path
from report_example import sample, normalize, vigenere_encrypt

BASE = Path(__file__).resolve().parent


def main():
    plaintext = normalize(sample)
    key = "маяк"
    cipher = vigenere_encrypt(plaintext, key)
    (BASE / "cipher_example.txt").write_text(cipher, encoding="utf-8")
    print("Букв:", len(plaintext))
    print("Шифротекст:", cipher[:100] + "...")
    print("Файл: cipher_example.txt")


if __name__ == "__main__":
    main()
