def print_digits(number):
    number = abs(number)
    count = 1

    while True:
        digit = number % 10

        for i in range(count):
            print(digit, end="")

        print()

        number //= 10
        count += 1

        if number == 0:
            break


def main():
    number = 123456
    print_digits(number)


if __name__ == "__main__":
    main()