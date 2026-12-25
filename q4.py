def func1(n):
    List = []
    for i in range (1 , n+1):
        value = i
        List.append(i)
    return List   

def main():
    n = int(input("Enter the number : "))
    result = func1(n)
    print(result)

if(__name__=="__main__"):
    main()