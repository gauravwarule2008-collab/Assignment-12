def arithmetic(a, b):
    Addition = a+b
    Subtraction = a-b
    Multiplication = a*b
    Division = a/b
    return Addition,Subtraction,Multiplication,Division

def main():
    a = int(input("Enter first value : "))
    b = int(input("Enter second value : "))
    Result = arithmetic(a , b)
    print("Addition,subtraction,Multiplication and division is as : ",Result)

if(__name__=="__main__"):
    main()
  