# Createe a class vechile that has private meter reading, non private name,and color
class vechile:
     __meterreading = 500
     def __init__(self,name,color):
         self.name = name
         self.color = color
     def display(self):
          print(f"The name is {self.name} the color is {self.color}  and the meter reading is {self.__meterreading}")
object = vechile("Tesla","blue")      
object.display()
object2 = vechile("Honda","white")
#object2.__meterreading  