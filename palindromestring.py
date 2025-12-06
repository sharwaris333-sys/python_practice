word=input("Enter a word")
word=word.lower()

if word==word[::-1]:
    print("its a palindrome")
else:
    print("its not a palindrome")    