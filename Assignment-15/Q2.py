getEvenElements = lambda n : n % 2 == 0


def main():
    Data = []
    Size = int(input("Enter the size of list: "))
    print("Enter list elements: ")
    for i in range(Size):
        Data.append(int(input()))

    Ans = list(filter(getEvenElements, Data))
    print("Even elements list: ", Ans)

if __name__ == "__main__":
    main()