#!/usr/bin/python3
import string


class Alphabet:
    def __init__(self, lang: str, letters: list[str] | str):
        self.lang = lang
        self.letters = list(letters)

    def print(self) -> None:
        print(" ".join(self.letters))

    def letters_num(self) -> int:
        return len(self.letters)


class EngAlphabet(Alphabet):
    _letters_num: int = 26

    def __init__(self):
        super().__init__("En", list(string.ascii_uppercase))

    def s_en_letter(self, letter: str) -> bool:
        return isinstance(letter, str) and len(letter) == 1 and letter.upper() in self.letters

    def letters_num(self) -> int:
        return self._letters_num

    @staticmethod
    def example() -> str:
        return "The quick brown fox jumps over the lazy dog."


if __name__ == "__main__":
    eng_alphabet = EngAlphabet()
    print("Літери англійського алфавіту:")
    eng_alphabet.print()
    print("Кількість літер:", eng_alphabet.letters_num())
    print("Чи належить 'F' англійському алфавіту:", eng_alphabet.s_en_letter("F"))
    print("Чи належить 'Щ' англійському алфавіту:", eng_alphabet.s_en_letter("Щ"))
    print("Приклад тексту:", EngAlphabet.example())