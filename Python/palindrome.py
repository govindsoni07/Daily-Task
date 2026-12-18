def isPalindrome(x):
    rev=0
    temp=x
    rem=0
    while x>0:
        rem=x%10
        rev=(rev*10)+rem
        x=x//10
    if temp==rev:
        return True
    else:
        return False
print(isPalindrome(123))
print(isPalindrome(121))