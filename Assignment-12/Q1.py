# Write a program which accepts one character and checks whether it is vowel or constant.

def checkVowel(val):
    vowelList = ['a', 'e', 'i', 'o', 'u']
    if val in vowelList:
        return True
    else:
        return False

def main():
    char = input("Enter character: ")
    if checkVowel(char):
        print("It is vowel")
    else:
        print("It is not a vowel")


if __name__ == "__main__":
    main()