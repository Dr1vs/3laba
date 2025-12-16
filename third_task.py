while True:
    text = input("Введите строку: ")
    if text.isalpha():
        while True:
            try:
                k = int(input("Введите сдвиг: "))
            except ValueError:
                print("Введено не число!")
            else:
                break
        break
    else:
        print('Вводите строку состоящую ТОЛЬКО из букв английского алфавита!')

result = ""
for char in text:
    if char.isalpha():
        start = ord('A') if char.isupper() else ord('a')
        shifted = (ord(char) - start + k) % 26 + start
        result += chr(shifted)
    else:
        result += char

print("Зашифрованный текст:", result)
