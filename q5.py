def func1(n):
    List = []
    for i in range (n , 0 ,-1):
        value = i
        List.append(i)   
    return List
        
def main():
    n = int(input("Enter the number : "))
    result = func1(n)
    print(result)

if(__name__=="__main__"):
    main()
