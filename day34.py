'''
Encapsulation --> It is one of the key fatries of OOP -> It
Actually bundles the attributes (data) and methods (functions) into a whole single unit(class).It helps to maintain data integrity,privacy,maintainability,security...

Types of Attributes:
Public --> can be accessible anywhere inside and outside the class
Protected --> we wanted to make it for internal use.can be accessible outside the class
Private --> hidden cannot be accessed directly

for usage of above attributes we use underscore notation..

#Usage of Public attributes

class Users:
    """"Public attributes usage"""
    def __init__(self,name):
        self.name = name #Public attribute
    def display(self):
        return f'{self.name} is a student of PFS-VSP-007 batch'
user1 = Users("Bala")
print(user1.display())
user2 = Users("karthik")
print(user2.display())
print(user2.name)
user2.name = "Bobbili Karthik"
print(user2.display())
user1.age = 21
print(user1.age)
user2.place = "Vizag"
print(user2.place)
print(user1.__dict__)
print(user2.__dict__)

class Users:
    """"Public attributes usage"""
    def __init__(self,name):
        self.name = "Karthik"
    def display(self):
        return f'{self.name} is a student of PFS-VSP-007 batch'
st1 = Users("venky")
print(st1.display())
print(st1.name)
st2 = Users("Deepak")
print(st2.display())
st2.name = "deepak"
print(st2.display())

#Usage of Protected attributes -->  we use single leading underscore
#It is just signaled or intended only for internal use within class and its subclasses..

class Users:
    """"users class with protected attributes"""
    def __init__(self,name,_otp):
        self.name = name #Public attribute
        self._otp = _otp
        #Instance Method
    def display(self):
        print(f'{self.name} is in PFS-VSP-007 batch and is lazy sometimes')
        print(f'OTP to get access is {self._otp}')
user1 = Users("karthik",123456)
print(user1.name,user1._otp)
user1.display()
#we can also identify the protected attributes
user1._otp = 35123
user1.display()

#Private Attributes --> we use special notation as doubleleading underscore
#such as __password -->Accessible only inside the class and cannot be
#diretly modified

class CodegnanPortal:
    """Codegnan Portal with users data"""
    def __init__(self,username,_otp,__password):
        self.user = username #Public attribute
        self._otp = _otp #Protected attribute
        self.__password = __password #Private attribute
    #To access student details
    def display(self):
        print(f'Student Username is {self.user}')
        print(f'student has received OTP as {self.otp}')
u1 = CodegnanPortal("kaushik",2415,"kaushikvijay")
#print(u1.user,u1._otp,u1.__password)
print(u1.__dict__)
print(u1._CodegnanPortal__password)
u1.display()
'''
#In above case we prefer nameMangling but the right wag usage of accessors abd modifiers in python(getter() and setter () methods)

class CodegnanPortal:
    """Codegnan Portal with users data"""
    def __init__(self,username,_otp,__password):
        self.user = username #Public attribute
        self._otp = _otp #Protected attribute
        self.__password = __password #Private attribute
    #Usage of getter() method
    def get_password(self):
        return "******"
    #to modify the private attribute we use setter() method
    def set_password(self,new_password):
        if len(new_password) <= 6:
            print("Password criteria not matched,enter more than 6 characters")
        else:
            self.__password = new_password
            print("Now Password is Updated")
u1 = CodegnanPortal("Bala",1432,"Jaibalayya")
print(u1.get_password())
u1.set_password("Bala")
print(u1.get_password())
u1.set_password("Bala@12345")
print(u1.get_password())
print(u1.__dict__)




