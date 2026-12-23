'''
#pass by Reference --> when mutable objects (lists,sets,dict) are passed into the function,changes inside the function affect the original object...
def update(items):
    """We will assume items as list"""
    items.append("laptop")
cart = ["mobile","Watch"]
print(update(cart))#returns none
print(cart) #original list changes
#print(update("karthik"))#raises Attribute Error

#Dictionary usage: -> updating profile
def update(profile):
    """Usage of Dictionary"""
    profile['branch'] = "Vizag"
students = {'names':['Sanjay','Akash']}
pfs_students = {'Batches':['PFS -VSP-007','PFS -VSP-006'],
                'subjects':['python','MYSQL','Aptitude']}
update(students)
print(students)
update(pfs_students)
print(pfs_students)

#Pass by value --> Original data will not change,Immutable objects
#Pass by Object reference --> Original data will change,mutable objects

#Built-in functions --> functions which are inbuilt in python
#print(),len(),min(),max(),sorted(),int(),float(),bool(),complex(),str(),list(),tuple(),set(),dict(),input(),help()
#print(dir())
#print(dir(__builtins__))
#print(help(print))
#print(help(len))

#abs(),chr(),ord()
print(abs(-34))
print(chr(67))
print(ord('@'))
data = [24,56,78,0]
print(any(data))
print(all(data))
#print(all(none))
print(all([None]))
print(bin(6))

print(help(enumerate))
data = ["Akash","Ajay","Sanjay"]
c = dict(enumerate(data))
print(c)

d=dict(enumerate(data,1))
print(d)
'''
#Zip --> it combines multiple collections into a single collection
data = ["Sanjay", "Akash", "Vijay", "Ajay", "Bharath"]
marks = [25, 20, 23, 21, 18]
f = dict(zip(data, marks))
print(f)

# Object Reference and Built-in Functions
