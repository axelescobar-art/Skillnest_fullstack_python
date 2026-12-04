#Guía de Ejercicios: Lógica Fundamental
#I. Interacción y Condicionales (Básico)

#1. Números Pares Dinámicos
#Desarrolla un programa que solicite al usuario cuántos números pares desea ver ($n$). 
#El programa debe imprimir los primeros $n$ números pares positivos.
n = int(input("¿Cuántos números pares positivos deseas ver?: "))

for i in range(1, n + 1):
    par = i * 2
    print(par)

#3. Calculadora de Descuentos
#Solicita el precio de un producto y la cantidad comprada. Si el total supera los $100, aplica un 15% de 
#descuento. Muestra el subtotal, el descuento aplicado y el total final.
precio = float(input("Ingresa el precio del producto: "))
cantidad = int(input("Ingresa la cantidad comprada: "))

subtotal = precio * cantidad

if subtotal > 100:
    descuento = subtotal * 0.15
else:
    descuento = 0.0

total_final = subtotal - descuento

print(f"Subtotal: ${subtotal:.2f}")
print(f"Descuento aplicado: ${descuento:.2f}")
print(f"Total final: ${total_final:.2f}")

#9. Registro de Nombres
#Crea un arreglo vacío. Pide al usuario que ingrese 5 nombres. Guárdalos en el arreglo y, 
#al final, imprímelos en orden inverso al que fueron ingresados.
nombres = []

for i in range(5):
    nombre = input(f"Ingresa el nombre {i + 1}: ")
    nombres.append(nombre)

print("\nNombres en orden inverso:")
for nombre in reversed(nombres):
    print(nombre)
