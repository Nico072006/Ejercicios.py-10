
def suma (A,B):
    return A+B
def resta (A,B):
    return A-B
def multiplicacion (A,B):
    return A*B
def division (A,B):
    try:
        return A/B
    except ZeroDivisionError:
        print("No se puede dividir por 0")
        return('No se puedo ejecutar')

z=1
while (z!=0):
    try:
        opc1=int(input("Introduce el primer numero :"))
        opc2=int(input("Introduce el segundo numero :"))

    except ValueError:
        print("No se aceptan palabras") 
        continue
    finally:
        pass
    operacion=input('introduce la operacion : \nsuma\nmultiplicacion \ndivision \nresta \n :\n')
 
    if operacion =='suma':
        print (suma(opc1,opc2))
    elif operacion =='resta':
        print (resta(opc1,opc2))
    elif operacion =='multiplicacion':
        print (multiplicacion(opc1,opc2))
    elif operacion =='division':
        print (division(opc1,opc2))
    else:
        raise TypeError('No se encuentra la opcion')




