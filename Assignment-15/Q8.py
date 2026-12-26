from functools import reduce

getBy3and5 = lambda no : no % 3 == 0 or no % 5 == 0

def main():
    Data = []
    Size = int(input("Enter the size of list: "))
    print("Enter list elements: ")
    for i in range(Size):
        Data.append(int(input()))

    Ans = list(filter(getBy3and5, Data))
    print("Elemenst divisible by 3 & 5: ", Ans)

if __name__ == "__main__":
    main()