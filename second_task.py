while True:
    try:
        n = int(input("Введите количество чисел Фибоначчи: "))
        if n < 1:
            print('Необходимо ввести положительное число, не равное нулю!')
            continue
    except ValueError:
        print("Введено не число!")
    else:
        break


fib = [1, 1]
for i in range(1, n):
    fib.append(fib[i] + fib[i - 1])

print("Первые", n, "чисел Фибоначчи:")
print(fib[:n])
