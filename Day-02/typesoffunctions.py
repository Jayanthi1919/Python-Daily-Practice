# without parameters and no return value
def add():
    a=20
    b=10
    print(a+b)
add()
# with parameters and  no return value
def sub(x,y):
    print(x-y)
sub(42,1)
# with parameters and return value
def mul(num1,num2):
    return num1*num2
res = mul(2,5)
print(res)
# without parameters and return value
def div():
    val1=100
    val2 = 4
    return val1/val2
rem = div()
print(rem)