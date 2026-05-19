#Built-in Functions
print(len("Python"))
print(sum([1, 2, 3, 4]))
print(type(10))

#User-defined Function
def factorial_recursive(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial_recursive(n-1)
print(factorial_recursive(5))

