def factor(n):
    List = []
    for i in range(1,n-1):
         if(n%i==0):
            List.append(i)
    return List

def main():
    n = int(input("Enter the number : "))
    Result = factor(n)
    print(Result)

if(__name__=="__main__"):
    main()