"""Приветствие.

Автор: Гаврюсев Сергей Юрьевич
"""

import argparse


def greet(name: str = "мир") -> str:
    """Вернуть приветствие для имени."""
    return f"Привет, {name}!"


def count_words(text: str) -> int:
    """Посчитать слова в тексте."""
    return len(text.split())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Приветствие")
    parser.add_argument("--name", default="мир", help="Имя для приветствия")
    args = parser.parse_args()

    message = greet(args.name)
    print(message)
    print(f"Слов в приветствии: {count_words(message)}")
