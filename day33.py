'''
OOP --> Object oriented Programming it is a paradigm that organizes
software design around objects rather than functions and logic..
An Object is an entity which consists of
-->Attributes(Data) --> Properties or characteristics of the object
-->Methods (behaviour) :Functions or actions that object can perform

OOP focuses on creastign reusable,scable,modular and maintainabl code...
A Class is a blueprint of an object

Features of OOP --> Encapsulation ,Inheritance ,polymorphism and Abstraction..

Syntax:
class Class_name:
"""Doc String"""
    attributes (variables)
        .........
        .........
    def fname(self): #behaviour
        .........
        .........
obj = Class_Name()

#Wooden chair -> chair as object,class (blueprint which include
#complete dimensions),Carpenter --> User,Materials,Wood --> m

#Ecommerce Platform --> Mobiles ,laptops --> price,features,reviews,
#we define methods --> features(),price(),reviews()
#E-commerce products class
class Product:
     """Product class with attributes and methods"""
     name = "laptop"
     price = 75000
     quantity = 1
     #Methods(Functions)
     def display():
         print(f'Product name is {name},price is {price} and \ Qunatity is {quantity}')
#An object is an instance of an class
product1 = Product()
print(product1)
print(product1.name,product1.price,product1.quantity)
product1.display()
#Modifying attributes
product2.name = "Iphone"
product2.price = 55000
product2.quantity = 2
product2.display()

class Product:
    """Usage of class with attributes"""
    platform = "Amazon" #class attribute
    def store_products(self,name,price):
        self.name = name
        self.price= price
    def display_products(self):
        print(f'Product Name is {self.name}')
        print(f'Product price is {self.price}')
Mobiles = Product()
print(dir(mobiles))
print(Mobiles.platform)
Mobiles.store_products("Iphone",55000)
Mobiles.display_products()
Mobile2 = Product()
Mobile2.store_products("One Plus",35000)
Mobile2.display_products()
print(Mobiles.__dict__)
print(Mobile2.__dict__)
#Take dynamic data from user
for i in range(5):
    name = input("Enter the Prodcut name")
    price = float(input("Enter the price"))
    Mobiles = Product()
    Mobiles.store_products(name,price)
    Mobiles.display_products()
    print(Mobiles.__dict__)

static methods...

class Students:
    """Student Details of PFS-VSP-OO7 batch"""
    batch="PFS-VSP-007"
    def student_details(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display_details(self):
        print(f'Stuudent name is  {self.name}')
        print(f'Student is from {self.place} and age is {self.age}')
#Create the object
        
st1=Students()
print(f'Student belong to {st1.batch}')
st1.student_details("Sanju",25,"Vizag")
print(st1.age,st1.place,st1.name)
st1.display_details()

st2=Students()
st2.student_details("Saketh",22,"HYD")
st2.display_details()
print(st1._dict_)
print(st2._dict_)

st3=Students()
st3.student_details("Deepak",22,"Vizag")
st3.display_details()
print(st3._dict_)

#A constructor - is used to automatically initialize and object's
#attributes and set up its initial state the moment it is created from the class
#--> we are gonna use by _init_()
#to have running automatic setup tasks,reducting repetitive code...
    
class Students:
    """Student Details of PFS-VSP-OO7 batch"""
    batch="PFS-VSP-007"
    def _init_(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display_details(self):
        print(f'Stuudent name is  {self.name}')
        print(f'Student is from {self.place} and age is {self.age}')

#Create the object
st1 = Students("Bala",21,"Vizag")
print(st1.name,st1.age,st1.batch)
st1.display_details()
st2 = students("Vinay",25,"Hyd")
st2.display_details()

#types of methods --> Instance Methods
#instance methods work with instance attributes (self)
#inside a class that operates on a specific object
#Allmethods below constructor ---> instance methods
#While (_init_() --> sets up an object creation, instance
#methods define what that object can do afterwards

class BankAccount:
    """Understand the usage Instance methods"""
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance
    #Instance Methods
    def deposit(self,amount):
        if amount <=0:
            raise ValueError("Deposit cannot be negative")
        self.balance += amount
    def withdraw(self,amount):
        if amount > self.balance:
            raise ValueError("Insufficient Funds")
        self.balance -= amount
    def summary(self):
        return f"{self.owner}:{self.balance}"
user1 = BankAccount("Kaushik",2000)
print(user1.summary())
#print(user1.withdraw(-2000))
#print(user1.summary())
user1.deposit(100)
print(user1.summary())
print(user1.withdraw(500))
print(user1.summary())

#ClassMethods --> we need to use @classmethod,work with
#class attributes using cls. It is bounded to the class rather
#Than instance,we use cls as its first parameter...

class Product:
    discount = 10 #class attribute
    @classmethod
    def set_discount(cls,new_discount):
        cls.discount = new_discount #modifying the classs attribute
print(Product.discount)
print(Product.set_discount(15))
print(Product.discount)

#Staticmethods --> it is a function placed inside a class
#for organization that receives neither self not cls automatically
#plain module level function,it is mainly used for format and rule
#checks ,small calculations-->@staticmethod

class Product:
    @staticmethod
    def is_expensive(price):
        return price > 30000
print(Product.is_expensive(20000))
print(product.is_expensive(50000))
'''
#CaseStudy --> Ecommerce Product class with attributes and methods
class Product:
    discount = 5
    def __init__(self,name,price,quantity):
        self.name = name #Instance attributes
        self.price = price
        self.quantity = quantity
    def apply_discount(self):
        """Instance method"""
        self.price -= self.price * (self.discount/100)
    @classmethod
    def update_discount(cls,new_discount):
        """Class method:Update discount for all products"""
        cls.discount = new_discount
    @staticmethod
    def is_available(quantity):
        """Static Method:Checks if prodcut is available"""
        return quantity > 0
#Creating Product instances
p1 = Product("Laptop",50000,10)
p2 = Product("Phone",20000,5)
print(p1.__dict__)
#apply discount
p1.apply_discount()
print(p1.price)
print(p1.__dict__)
#update discount
Product.update_discount(10)
p2.apply_discount()
print(p2.price)
print(p2.__dict__)
#check product quantity
print(Product.is_available(p1.quantity))










