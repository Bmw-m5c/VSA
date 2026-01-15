soz=input("Enter a word: ")
ters=soz[::-1]
print("Ters soz:",ters)

if soz==ters:
    print("This word is a palindrome.") 
else:
    print("This word is not a palindrome.")