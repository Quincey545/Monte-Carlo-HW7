import numpy as np

expr = input( 'enter x function:' )

def f(x):
    return eval(expr)


a = float(input(" enter a value: "))
b = float(input("enter b value: "))


n = int(input(" enter n value: "))


x = np.random.uniform(a, b, n)


y = f(x)


average = np.mean(y)
integral = (b - a) * average

print("integral value:", integral)

