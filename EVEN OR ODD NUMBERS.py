


num = int(input("Enter a number: "))
if num % 2 == 0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd")


This code works by using the modulo operator (%) to divide the input number by 2. If the remainder is 0, the number is even; otherwise, it's odd.

Alternative Solution:

def check_even_odd(num):
    return "Even" if num % 2 == 0 else "Odd"

num = int(input("Enter a number: "))
print(f"{num} is {check_even_odd(num)}")


Using Bitwise AND Operator:

def check_even_odd(num):
    return "Even" if num & 1 == 0 else "Odd"

num = int(input("Enter a number: "))
print(f"{num} is {check_even_odd(num)}")


Do you want to:
- Check a range of numbers for even/odd?
- Create a list of even/odd numbers?
- Explore more Python concepts?