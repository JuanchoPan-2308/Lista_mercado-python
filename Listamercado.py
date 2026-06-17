cantidad = int(input("¿Cuántos productos desea registrar? "))
productos = []
precios = []
contador = 0
Suma = 0
while(contador < cantidad):
    prod = input("Ingrese el producto: ")
    productos.append(prod)
    prec = input("Ingrese el precio del producto: ")
    preci = int(prec)
    if(preci > 0):
        precios.append(preci)
    contador += 1
print("Estos son los productos y sus precios: ")
for i in range(cantidad):
    print(productos[i],": ",precios[i])
    Suma += precios[i]
promedio = Suma/contador
print("El promedio es: ", promedio,"y el total de la compra es: ", Suma)
