from functools import reduce

getLargeString = lambda value : len(value) > 5

def main():
    Data = []
    Size = int(input("Enter the size of list: "))
    print("Enter list elements: ")
    for i in range(Size):
        Data.append(input())

    Ans = list(filter(getLargeString, Data))
    print("Largest Strings are: ", Ans)

if __name__ == "__main__":
    main()