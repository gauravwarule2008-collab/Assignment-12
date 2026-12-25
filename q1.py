def check_vowel(Letter):
    if Letter in ("A", "E", "I", "O", "U") or Letter in ("a", "e", "i", "o", "u"):
        print("It is a vowel")
    else:
        print("It is not a vowel")

def main():
    Letter = input("Enter the letter : ")
    check_vowel(Letter)

if(__name__=="__main__"):
    main()
