#1)WAP in Python to following function:

#Add(a,b),#Sub(a,b),#Mul(a,b)#Div(a,b),Max(a,b),Min(a,b,c),Per(a,b,c,d),Avg(a,b,c,d,e)

# a) Add(a,b)
def Add(a, b):
    return a + b

# b) Sub(a,b)
def Sub(a, b):
    return a - b
# c) Mul(a,b)
def Mul(a, b):
    return a * b
# d) Div(a,b)
def Div(a, b):
    return a / b


# e) Max(a,b)
def Max(a, b):
    if a > b:
        return a
    else:
        return b


# f) Min(a,b,c)
def Min(a, b, c):
    if a < b and a < c:
        return a
    elif b < c:
        return b
    else:
        return c


# g) Per(a,b,c,d)  -> Percentage of 4 subjects
def Per(a, b, c, d):
    total = a + b + c + d
    percentage = (total / 400) * 100
    return percentage


# h) Avg(a,b,c,d,e)
def Avg(a, b, c, d, e):
    return (a + b + c + d + e) / 5
print("Addition:", Add(10, 5))
print("Subtraction:", Sub(10, 5))
print("Mul:", Mul(10, 5))

print("Div", Div(10, 5))
print("Maximum:", Max(20, 15))
print("Minimum:", Min(5, 3, 8))
print("Percentage:", Per(80, 75, 90, 85))
print("Average:", Avg(10, 20, 30, 40, 50))
