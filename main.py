from permutations import number_by_permutation, permutation_by_number


def main() -> None:
    print("1. Определить перестановку по номеру")
    print("2. Определить номер по перестановке")

    try:
        action = input("Выберите действие (1 или 2): ").strip()

        if action == "1":
            try:
                n = int(input("Введите число элементов n: "))
                number = int(input("Введите номер перестановки: "))
                permutation = permutation_by_number(n, number)
            except ValueError:
                print(
                    "Ошибка: введите целое n не меньше 1 и целый номер от 1 до n! включительно."
                )
            else:
                print("Перестановка:", *permutation)
        elif action == "2":
            try:
                elements = input("Введите элементы перестановки через пробел: ")
                permutation = [int(element) for element in elements.split()]
                number = number_by_permutation(permutation)
            except ValueError:
                print(
                    "Ошибка: введите целые числа от 1 до длины перестановки, каждое ровно один раз."
                )
            else:
                print("Номер перестановки:", number)
        else:
            print("Ошибка: выберите 1 или 2.")
    except (EOFError, KeyboardInterrupt):
        print("\nВвод прерван.")


if __name__ == "__main__":
    main()
