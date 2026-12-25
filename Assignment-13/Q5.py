def decideGrade(val):
    if val >= 75:
        return "Distinction"
    elif val >= 60:
        return "First Class"
    elif val >= 50:
        return "Second Class"
    elif val < 60:
        return "Fail"

    
def main():
    No = int(input("Enter number: "))
    Ans = decideGrade(No)
    print(Ans)

if __name__ == "__main__":
    main()