# types of arguments
# Positional arguments
def power_of(a,b):
    res = a**b
    print(res)
power_of(2,5)
power_of(5,2)
# default arguments (optional arguments)
def add(a, b=2):
    print(a+b)
add(4)
add(4,9)
# keyword arguments
def greet(a,b):
    print(a+' '+b)
greet(a='python',b='java')
greet(b='java',a='python')
# variable length arguments
def pizza_toppings(*toppings,crust):
    print(toppings,crust)
pizza_toppings('cheese','onion','corn','capsicum',crust='thin')
# variable length keyword arguments
def details(**data):
    print(data)
details(name='jaya',age=21,skills='python-java-sql')

