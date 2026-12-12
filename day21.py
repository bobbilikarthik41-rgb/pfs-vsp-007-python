'''
Functions are termed as First class objects..
Anonymous Functions : An Anonymous Function is a nameless function.
We use lambda keyword to use it..
They are generally used for short simple operations.
They are generally used in a single line.
They are also termed as Lambda Functions.
They are generally used with filter(), map() and reduce().

Syntax: lambda arguments(s) : expression

# Create a function to get the area of rectangle
def rectangle(l,b)
""" Area of Rectangle"""
return l*b
print(rectangle(7,5))
area = lambda l,b : l*b
print(f'Area of Rectangle is {area(7,5)}')

#Square of a number --> Normal Function --> Lambda Function
def square(number):
    """Square of a number"""
    return number ** 2
number = int(input())
print(f'Square of {number} is {square(number)}')

number = int(input())
square = lambda number : number **2
print(f'square of {number} is {sqaure(number)}')

#Find Maximum of two numbers
def maximum(a,b):
    """Maximum logic"""
    return a if a>b else b
print(maximum(10,35))

maximum = lambda a,b : a if a> b else b
print(maximum(10,35))

#No Parameters
greet = lambda :"Welcome to Vizag"
print(greet())

#filter() used to select elements from an iterable based on a condition
#Only the elements that satisfy the cindition are returned

filter(function,iterable)
numbers = [1,2,4,6,7,8,9,10,12,45,67]
#Even numbers --> [2,4,6,8,10,12]
#Normal function
def even(numbers):
    """Even Numbers from list"""
    even_list = []
    for num in numbers:
        if num % 2 == 0:
            even_list.append(num)
    return even_list
print(even(numbers))
result = list(filter(lambda num: num % 2 == 0, numbers))
print(result)
result = list(filter(lambda num: num % 2 != 0, numbers))
print(odd_result)
# map() applies transformation to every element in a collection
# map(function, *iterables)

scores = [15, 20, 19, 23]
result = list(map(lambda new_score: new_score + 1, scores))
print(result)

d = list(map(int, input().split()))  # list of integers
print(d)
'''
# Add GST --> 18%
prices = [1000, 5000, 4500]
final_price = list(map(lambda price: price + (price * 0.18), prices))
print(final_price)
#cal length of objects in a collection
subjects = ['Python','SQL','Aptitude','Softskills']
result = list(map(lambda word:len(word),subjects))
print(result)
