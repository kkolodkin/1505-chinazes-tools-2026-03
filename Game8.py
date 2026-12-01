RU_LOWER = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
RU_UPPER = RU_LOWER.upper()
EN_LOWER = "abcdefghijklmnopqrstuvwxyz"
EN_UPPER = EN_LOWER.upper()
DIGITS = "0123456789"

# каждый символ из этих алфавитов сдвигается внутри своего алфавита
ALPHABETS = (RU_LOWER, RU_UPPER, EN_LOWER, EN_UPPER, DIGITS)


def shift_char(char, shift):
    """Сдвигает один символ на shift позиций внутри его алфавита.

    Буквы (русские и английские, любого регистра) и цифры сдвигаются по кругу.
    Все остальные символы (пробелы, знаки препинания, спецсимволы) не меняются.
    """
    for alphabet in ALPHABETS:
        position = alphabet.find(char)
        if position != -1:
            return alphabet[(position + shift) % len(alphabet)]
    return char


def caesar(text, shift):
    """Шифрует текст шифром Цезаря со сдвигом shift (отрицательный сдвиг - обратное)."""
    return "".join(shift_char(char, shift) for char in text)


def encrypt(text, shift):
    return caesar(text, shift)


def decrypt(text, shift):
    return caesar(text, -shift)


def ask_mode():
    """Спрашивает, что делать. Возвращает 'encrypt' или 'decrypt'."""
    while True:
        print("What do you want to do?")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        choice = input("Select an option number: ").strip()
        if choice == "1":
            return "encrypt"
        if choice == "2":
            return "decrypt"
        print("Invalid choice. Try again.\n")


def ask_text():
    """Запрашивает непустое сообщение."""
    while True:
        text = input("Enter the message: ")
        if text.strip():
            return text
        print("The message must not be empty.")


def ask_shift():
    """Запрашивает целый сдвиг n."""
    while True:
        answer = input("Enter the shift n (an integer): ").strip()
        try:
            return int(answer)
        except ValueError:
            print("Please enter an integer.")


def ask_again():
    while True:
        answer = input("Do it again? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer 'y' or 'n'.")


def run():
    print("=== Caesar cipher ===")
    while True:
        mode = ask_mode()
        text = ask_text()
        shift = ask_shift()

        if mode == "encrypt":
            print(f"\nEncrypted message: {encrypt(text, shift)}\n")
        else:
            print(f"\nDecrypted message: {decrypt(text, shift)}\n")

        if not ask_again():
            print()
            break


if __name__ == "__main__":
    run()
