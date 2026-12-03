#Condicionales

## IF- ELSE
#Incluir la variable num en la impresion con interpolacion.

num = int(input("Ingrese un numero: ")) #tipo INT --> Numerico
if num > 20: 
    print(f"El número {num} es mayor a 20")
else:
    print(f"El numero {num} es menor a 20")
'''
La variable num es menor a 20, por lo que el bloque de código de else será ejecutado.
Es decir que vamos a imprimir "Número menor a 20"
'''
#CONDICION IF - ELIF - ELSE
#Calificaciones:
#Ingresar una calificacion y comprobar su es:
#Sobresaliente > 6
#Aprobado > 4
#Reprobado < 4
nota = float(input("Ingrese su nota: "))
if nota > 6.0:
    print("!Sobresaliente¡")
elif nota > 4.0: 
    print("Aprovado")
else: 
    print("Reprobado")
'''
A pesar de que num es mayor que 50 y 100, la primera condicional que se cumpla es la única que se ejecutará.
Es por eso que solo imprimirá: "Número mayor a 50"
'''
if num < 60:
    print("Número menor a 50")

#No se cumple con la condicional, por lo que no se ejecuta el bloque de código