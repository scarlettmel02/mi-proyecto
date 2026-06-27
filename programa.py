#Primero empezamos el programa
#Creando mi lista 
productos = []

opcion = 0

while opcion !=5:
    print("\n ====== Menu ======")
    print("1. Agregar producto")
    print("2. Mostrar productos")
    print("3. Actlizar producto")
    print("4. Eliminar producto")
    print("5. Salir")
    #Luego pedimos la opcion
    opcion =int(input("Selecione una opcion: "))

    if opcion == 1:
        print("Agregar producto: ")
        id=int(input("Ingresa el ID: "))
        existe = False
        for producto in productos:
            if producto[0] == id:
                existe = True
                print("El ID ya existe")
                break
        if existe == False:
            nombre= input("Ingrese nombre: ")
            precio= float(input("Ingrese precio: "))
            productos.append([id, nombre, precio])
            print("Producto agregado correctamente")
    elif opcion ==2:
        if len(productos) ==0:
            print("No hay productos registrados")
        else:
            for producto in productos:
                print("ID:", producto[0])
                print("Nombre:", producto[1])
                print("Precio:", producto[2])
                print("-----------------")
    elif opcion == 3:
        id=int(input("Ingrese el ID a actualizar:"))
        existe = False
        for producto in productos:
            if producto[0] ==id:
                existe = True
                producto[1] =input("Nuevo nombre: ")
                producto[2] =float(input("Nuevo precio: "))
                print("Producto actualizado")
                break
        if existe==False:
            print("El ID no existe")
    elif opcion ==4:
        id = int(input("Ingrese el ID a eliminar: "))
        existe = False
        for producto in productos:
            if producto[0]== id:
                productos.remove(producto)
                existe = True
                print("Producto eliminado exitosamente")
                break
        if existe == False:
            print("El ID no existe")
    elif opcion == 5:
        print("Haz salido del sistema...")


        print("Se agregó una validación nueva")
        print("Validación agregada")

        

