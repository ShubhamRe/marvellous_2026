from sys import getsizeof


def display(No):
    print("Data Type of the entered value: ", type(No))
    print("Memory address of the entered value: ", id(No))
    print("Memory address of the entered value: ", getsizeof(No))
    
def main():
    value = int(input("Enter number to get Details: "))
    display(value)
if __name__ == "__main__":
    main()