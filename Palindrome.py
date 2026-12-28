num = int(input("Enter a number: "))
text = str(num)
reverse_text = text[::-1]
if text == reverse_text:
    print("The number is a palindrome.")
else:
    print("The number is not a palindrome.")