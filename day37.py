'''
Encapsulation,inheritance,polymorphism
Abstraction --> It is the process of hiding unnecessary and only showing required details...
It is mainly used in Modules by taking help of built-in module --> abc module --> ABC class
It seperates what an object does from how it does,making large codebases easier to understand,maintain and scale..

#Now let us take a scenario of instagram -> upload photo,video,make reel...
import abc
print(dir(abc))
from abc import ABC,abstractmethod
class Content(ABC):
     @abstractmethod
     def upload(self):
         pass
class Photo(Content):
    def upload(self):
        print(f'Photo   Uploading')
        print(f'Compressing Photo')
        print(f'Uploaded Photo with captions')
class Video(Content):
    def upload(self):
        print(f'Video is Uploading')
        print(f'Encoding the video')
        print(f'Video is compressed without losing quality and uploaded')
contents = [Photo(),Video()]
for content in contents:
    content.upload()
#payment scenario
from abc import ABC,abstractmethod
class Paymentprocessor(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
    def receipt(self,amount):
        print(f'Processed Payment of {amount}')

class UPIPayment(Paymentprocessor):
    def pay(self,amount):
        print(f'Connecting to UPI gateway for {amount}....')
        self.receipt(amount)
class CardPayment(Paymentprocessor):
    def pay(self,amount):
        print(f'Authorizing Card for {amount}')
        self.receipt(amount)
upi = UPIPayment()
upi.pay(1000)
card= CardPayment()
card.pay(5500)

#Abstraction --> Hides implementation functionality and shows only relevant
#What the object does
#Encapsulation --> Bundles the data and methods togehert while
#restricting direct access.. --> How the data is protected...
'''

a = "python"
'''print(type(a))
print(len(a))
#string traversal
#for keyword
for char in a:
    print(char)
#while keyword
#initial postn
start = 0
while start<len(a):
    print("Done")

#check palindrome for a given string
data = input()

if data == data[::-1]:
    print(f"Yes the given {data} is Palindrome")
else:
    print("Not a Palindrome")

#Above scenario is using slicing now we wil do without slicing
data = input("Enter a string")
reverse = ""
for char in data:
    reverse


data = "python"
print(data.count("n"))

data = "avengers"
char = input("Enter a character: ")
result = {char: data.count(char)}
print(result)


data = input()
#store the result in dictionary
max_count = 0
max_chars = []

for ch in data:
    if ch == " ":
        continue
    count = data.count(ch)
    #print(count)
    if count > max_count:
        max_count = count
        max_chars = [ch]
    #print(max_count)
    #print(max_chars)
    elif count == max_count and ch not in max_chars:
        max_chars.append(ch)

print(max_count)
print(max_chars)
'''
#In above case our Time complexity has become O(n*(n+k)) --> O(n^2)
#we will optimise it to O(n) Time and Auxiliary space as O(1)
#we will assume chars are only alphabets --> 26

data = input().lower()
freq = [0] * 26       #O(1)
#print(freq)

for ch in data:       #counting characters --> O(n)
    if 'a' <= ch <= 'z':
        freq[ord(ch) - ord('a')] += 1
        #print(freq)

max_count = max(freq)     #O(26) --> O(1)
print(max_count)

for i in range(26):
    if freq[i] == max_count:    #O(26) --> O(1)
        print(chr(i + ord('a')), max_count)

#Regardless of input string length we are always use only 26 slots
#time complexity --> O(n), space --> O(1),space-->0(1)





# Abstraction in Python
