class numberIsNot2Digits(Exception):
    pass
try:
    n = int(input("Enter a number:"))
    if n>=100:
        raise numberIsNot2Digits("Number is not 2 digits")
    else:
        print("Number is two digits")
except numberIsNot2Digits as e:
    print("Error:", e)