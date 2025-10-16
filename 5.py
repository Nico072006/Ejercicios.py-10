from abc import ABC, abstractmethod

class Musica(ABC):
    @abstractmethod
    def Tocar(self):
        pass

class Instrumento (Musica):
    def __init__(self):
        print("Instrumento")

    def Tocar(sefl):
        print("tutnutntu")

class Guitarra (Musica):
    def __init__(self):
        print("Guitarra")

    def Tocar(sefl):
        print ("tantanatan")   

class Piano (Musica):
    def __init__(self):
        print("Piano")
        
    def Tocar(sefl):
        print ("ppin pinpin")
    
for Int in [Instrumento(),Guitarra(),Piano()]:
    Int.Tocar()
        
