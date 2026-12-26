from functools import reduce

getProduct = lambda A, B : A * B

def main():
    Data = []
    Size = int(input("Enter the size of list: "))
    print("Enter list elements: ")
    for i in range(Size):
        Data.append(int(input()))

    Ans = reduce(getProduct, Data)
    print("Product is: ", Ans)

if __name__ == "__main__":
    main()