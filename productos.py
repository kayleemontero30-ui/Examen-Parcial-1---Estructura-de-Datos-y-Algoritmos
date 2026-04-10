
import productos_almacen from gestion_almacen.py

def normalizar_texto(texto):
    """
    Convierte un texto a minúsculas y elimina espacios al inicio/final.
    Esto permite comparar nombres sin importar mayúsculas o minúsculas.
    """
    return texto.strip().lower()

def entrada_productos():
    productos = [{}]  # Lista de diccionarios
    while True:
        nombre = input("Ingrese el nombre del producto (o 'salir' para terminar): ")
        if nombre.lower() == 'salir':
            break
        cantidad = int(input("Ingrese la cantidad del producto: "))
        precio = float(input("Ingrese el precio del producto: "))
        estanteria = input("Ingrese la estantería del producto: ") 
        productos.append({'nombre': nombre, 'precio': precio, 'cantidad': cantidad, 'estanteria': estanteria})
    print("Productos ingresados exitosamente:")
    for producto in productos: #te ensena la version actualizada de los productos ingresados, mostrando el nombre, precio, cantidad y estanteria de cada producto
        print(f"- {producto['nombre']}: ${producto['precio']} (Cantidad: {producto['cantidad']}, Estantería: {producto['estanteria']})")
    return productos

#funcion para retirar productos del almaen , si se retira una cantidad mayor a la disponible, se muestra un mensaje de error y no se realiza la operación
def retirar_productos(productos):
    while True:
        nombre = input("Ingrese el nombre del producto a retirar (o 'salir' para terminar): ")
        if nombre.lower() == 'salir':
            break
        cantidad = int(input("Ingrese la cantidad a retirar: "))
        for producto in productos:
            if producto['nombre'] == nombre:
                if producto['cantidad'] >= cantidad:
                    producto['cantidad'] -= cantidad
                    print(f"Se han retirado {cantidad} unidades de {nombre}.")
                else:
                    print(f"No hay suficiente cantidad de {nombre} para retirar. Cantidad disponible: {producto['cantidad']}")
                break
        else:
            print(f"Producto {nombre} no encontrado en el inventario.")

# una funcion que recorre las estanterias buscando un producto en especifico, muuestra cantidad disponible y donde se encuentre en que estanteria, utiilza busueda lineal para recorrer la estructura de datos, si el producto no se encuentra, muestra un mensaje de error
def disponibilidad_producto(productos):
    float(input("Busqueda de productos:"))
    nombre = input("Ingrese el nombre del producto a buscar: ")
    for producto in productos:
        if producto['nombre'] == nombre:
            print(f"Producto encontrado: {producto['nombre']} - Cantidad disponible: {producto['cantidad']} - Estantería: {producto['estanteria']}")
            break
    else: #hazlo para tambien que el usuario no tenga que poner mayusculas o minisculas especificamente al buscar el producto, es decir, que no sea case sensitive
        print(f"Producto {nombre} no encontrado en el inventario.")

# recorre todas las estanterias y muestra el estado del almacen, cuantos productos la cantidad total de cada producto y el valor total almacenado, ademas de mostrar el valor total del inventario, es decir, la suma de la cantidad de cada producto multiplicada por su precio
def estado_almacen(productos):
    print("Estado actual del almacen:")
    for producto in productos:
        print(f"- {producto['nombre']}: ${producto['precio']} (Cantidad: {producto['cantidad']}, Estantería: {producto['estanteria']})")

#una funcon para transferir productos de una estanteria a otra, se le pide al usuario el nombre del producto, la cantidad a transferir y la estanteria de origen y destino, si la cantidad a transferir es mayor a la disponible en la estanteria de origen, se muestra un mensaje de error y no se realiza la operación y actualizar las cantidades en ambas estanterias
def transferir_productos(productos):
    nombre = input("Ingrese el nombre del producto a transferir: ")
    cantidad = int(input("Ingrese la cantidad a transferir: "))
    estanteria_origen = input("Ingrese la estantería de origen: ")
    estanteria_destino = input("Ingrese la estantería de destino: ")
    producto_origen = None
    producto_destino = None
    
    for producto in productos:
        if producto['nombre'] == nombre and producto['estanteria'] == estanteria_origen:
            producto_origen = producto
        if producto['nombre'] == nombre and producto['estanteria'] == estanteria_destino:
            producto_destino = producto
            
    if producto_origen is None:
        print(f"Producto {nombre} no encontrado en la estantería de origen {estanteria_origen}.")
        return
    if producto_destino is None:
        print(f"Producto {nombre} no encontrado en la estantería de destino {estanteria_destino}.")
        return
    if producto_origen['cantidad'] < cantidad:
        print(f"No hay suficiente cantidad de {nombre} en la estantería de origen {estanteria_origen} para transferir. Cantidad disponible: {producto_origen['cantidad']}")
        return
    
    # Realizar la transferencia
    producto_origen['cantidad'] -= cantidad
    producto_destino['cantidad'] += cantidad
    print(f"Se han transferido {cantidad} unidades de {nombre} desde {estanteria_origen} a {estanteria_destino}.")


float(input(""" 
            Bienvenido al sistema de gestión de productos del almacén. Por favor, seleccione una opción del menú:
1. Ingresar productos
2. Retirar productos
3. Disponibilidad de productos
4. Estado del almacen
5. Transferir productos entre estanterias
6. Salir"""))

if 1:
    productos = entrada_productos()
    
elif 2:
        retirar_productos(productos)
elif 3:
    disponibilidad_producto(productos)
elif 4:   estado_almacen(productos)
elif 5:   transferir_productos(productos)
elif 6:   print("Gracias por usar el sistema de gestión de productos del almacén.")
else:    print("Opción no válida. Por favor, seleccione una opción del menú.")
            
    