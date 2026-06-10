def datos_producto(name,stock,price):
    print("----------------------------")
    print(f"Nombre del producto {name}")
    print(f"Precio del producto {price}")
    print(f"Stock del producto {stock}")
    print("----------------------------")

nombre=input("Ingrese el nombre del producto: ")
while True:
    try:
        precio=int(input("Ingrese el precio del producto: "))
        if precio<=0:
            print("El numero debe ser positivo y distinto de 0.")
        else:
            break
    except ValueError:
        print("Debe ingresar un numero entero..")
while True:
    try:
        stock=int(input("Ingrese el stock del producto: "))
        if stock<0:
            print("El numero debe ser positivo.")
        else:
            break
    except ValueError:
        print("Debe ingresar un numero entero.")

datos_producto(nombre,stock,precio)