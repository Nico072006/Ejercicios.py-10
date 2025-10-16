class animal:
    def hablar(self):
        print("el nimal hace un sonido")

class gato(animal):
    def hablar(self):
        print("miau vrou")

class pato(animal):
    def hablar(self):
       print("cuak soy un pato")
           
for a in [gato(),pato()]:
    a.hablar()