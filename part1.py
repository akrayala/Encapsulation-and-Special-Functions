class Students:
    __schoolname="Mckamy Middle School" # private
    def __init__(self,name,age):
       self.name = name
       self.age = age
object1 = Students("chetan",13)
print(object1.name)
print(object1.age)
print(object1.__schoolname)