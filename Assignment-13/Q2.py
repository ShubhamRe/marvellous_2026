def areaOfcircle(r):
    return 3.14 * r * r


def main():
    radius = int(input("Enter radius: "))
    Ans = areaOfcircle(radius)
    print("Area of circle: ", Ans)

if __name__ == "__main__":
    main()