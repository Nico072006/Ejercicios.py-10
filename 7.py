class Pago:
    def procesar(self):
        print("Tipo de Pago")

class PagoTarjeta(Pago):
    def procesar(self): 
        print("Pago realizado con Tarjeta")

class PagoPaypal(Pago):
    def procesar(self):
        print("Pago realizado con PayPal")

class PagoCripto(Pago):
    def procesar(self):
        print("Pago realizado con Criptomonedas")


for metodo in [ Pago(),PagoTarjeta(), PagoPaypal(), PagoCripto()]:
    metodo.procesar()
