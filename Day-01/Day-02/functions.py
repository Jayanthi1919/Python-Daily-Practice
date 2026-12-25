# functions in python
def add():
    a=40
    b=20
    ch = input("Enter your choice ")
    if ch=='+':
        print(a+b)
    elif ch == '-':
        print(a-b)
    elif ch == '*':
        print(a*b)
    elif ch == '/':
        print(a/b)
    else:
        print("Invalid operator")
add()