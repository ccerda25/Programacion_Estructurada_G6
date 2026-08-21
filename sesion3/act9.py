num1 = int(input("Ingrese el primer numero: "))
num2 = int(input("Ingrese el segundo numero: "))
num3 = int(input("Ingrese el tercer numero: "))

if num1 > num2:
    mayor = num1
else:
    mayor = num2


if mayor < num3:
    mayor = num3

print (f"El número mayor es: {mayor}:")