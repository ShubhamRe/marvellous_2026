def isPerfect(n):
    sum = 0
    for i in range(1, n):
        if n % i == 0:
            sum += i
    return sum == n

def main():
    radius = int(input("Enter number: "))
    if isPerfect(radius):
        print("Perfect number")
    else:
        print("Not perfect number")

if __name__ == "__main__":
    main()