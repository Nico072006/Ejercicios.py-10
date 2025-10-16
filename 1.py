class Perro:
    def hablar(self):
        print("Gua")

class Gato:
    def hablar(self):
        print("Miau")

class Pajaro:
    def hablar(self):
        print("shshsh")


for Ha in [Perro(),Gato(),Pajaro()]:
    Ha.hablar()