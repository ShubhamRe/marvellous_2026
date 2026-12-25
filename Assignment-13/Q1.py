def areaOfRectangle(l, w):
    return l * w


def main():
    length = int(input("Enter height: "))
    width = int(input("Enter width: "))
    Ans = areaOfRectangle(length, width)
    print("Area of rectangle: ", Ans)

if __name__ == "__main__":
    main()