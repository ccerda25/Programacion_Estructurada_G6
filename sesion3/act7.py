price = float(input("Ingrese el precio del producto: "))
disc = float(input("Ingrese el porcentaje de descuento: "))

appdisc = price * disc / 100
fprice = price - appdisc

print (f"El descuento aplicado es de: {appdisc:.2f}")
print (f"El precio final del producto es de: {fprice:.2f}")