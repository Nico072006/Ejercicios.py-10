from abc import ABC, abstractmethod

class figura(ABC):
    @abstractmethod
    def area(self):
            pass

class triangulo(figura):
    def _init_(self,base,altura):
            self.base, self.altura = base,altura
            
    def area(self):
            return (self.base * self.altura) / 2
        
class cuadrado(figura):
    def _init_(self,lado):
            self.lado=lado
            
    def area(self):
            return self.lado * self.lado

figura =[triangulo(10,5), cuadrado(7)]
        
for f in figura:
        print("el area es",f.area())