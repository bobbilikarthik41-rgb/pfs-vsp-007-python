'''
Built-in Functions --> Functions which are inbuilt in Python
abs(), any(), all(), bin(), bool()........
dir(__builtins__)  --> enumerate(), zip()
'''
details = ['Codegnan', 'Saketh', 'PFS-VSP-007']
'''
0 : Codegnan
1 : Saketh
2 : PFS-VSP-007

for i in details:
    print(details.index(i),'i',i)
for i in range(len(details)):
    print(i,':',details[i])
for i,j in list(enumerate(details)):
    print(f'{i} : {j}')
#enumerate() will create a counter object for an iterable
#zip() will combine multiple iterables into a single iterable
data = ['Ajay','Sai','Sanjay']
marks = (20,25,24)
#place = ('vizag','vijaywada','hyd')
details = dict(zip(data,marks))#if we take one more iterable  it raises value error
print(details)

emails = input().split()
print(emails)
for email in emails:
    print(email.split('@'[1]))

salaries = eval(input("Enter the Salaries:"))
print(Salaries)
print(type(Salaries))

print(int(4.56))
print(round(4.56))#round() it will round off to next decimals/nearest value
print(round(4.567,2))
'''
#Function is termed as First class Object
#Recursive Functions --> Afunction calling itself,where it makes the smaller problem is broken into multiple times...
#Depends on two cases -->Base case (it indicates when to stop recursion
'''
Syntax:
def Function():
    if base_condition:
       return
    function() #we write our recursive
function()
'''
# Factorial Approach using Recursion
def factorial(n):
    """Recursive Approach"""
    if n == 0 or n == 1:
        return 1
    elif n < 0:
        return "No -ve values only +ve values to be accepted"
    else:
        return n * factorial(n*(n-1))
n = int(input("Enter a value:"))
print(factorial(n))

#Sum of Natural numbers using recursive logic
#5 --> 15 #1+2+3+4+5
def sum(n):
    if n == 0 or n == 1:
        return 1
    elif n < 0:
        return "No -ve value only +ve value only"
    else:
        return n + sum(n-1)

n = int(input("enter the factorial u need:"))
print(sum(n))
