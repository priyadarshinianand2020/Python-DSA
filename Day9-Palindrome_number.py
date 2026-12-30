def isPalindrome(x:int):
    s1=str(x)
    s2=s1[::-1]
    if (s1==s2):
        print("Palindrome")
    else:
        print("Not Palindrome")
x=int(input("Enter a number:"))
isPalindrome(x)
