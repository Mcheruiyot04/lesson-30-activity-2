from abc import ABC, abstractmethod

class Animal(ABC):
    
    def move(self):
        pass
    
class human(Animal):
    
    def move(self):
        print("I can walk and run")
    
class snake(Animal):
    
    def move(self):
        print("I can crawl")
        
class dog(Animal):
    
    def move(self):
        print("I can bark")
        
h1=human()
h1.move()
s1=snake()
s1.move()
d1=dog()
d1.move()
