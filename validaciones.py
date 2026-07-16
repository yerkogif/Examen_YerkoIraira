def mostrar_menu():
    print("\n===== MENU PRINCIPAL =====")
    print("1. Unidad por categoria")
    print("2. Busqueda de productos por rango de precios")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("==========================")

def leer_opcion():
    try:
        opcion = int(input("Ingrese una opcion (1-6): "))
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("Debe seleccionar una opcion valida (entre 1 y 6)")
            return -1
    except ValueError:
        print("Debe ingresar un numero entero valido.")
        return -1

def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave.lower() == codigo.lower():
            return True
    return False

def obtener_clave_real(diccionario, codigo):
    for clave in diccionario:
        if clave.lower() == codigo.lower():
            return clave
    return ""

def unidades_categoria(Higiene, stock, tipo):
    total_unidades = 0
    tipo_buscar = tipo.lower()
    for codigo in Higiene:
        tipo_Higiene = Higiene[codigo]["tipo"].lower() 
        if tipo_Higiene == tipo_buscar:
            if codigo in stock: 
                total_unidades = total_unidades + stock[codigo]["unidades"]
    print(f"El total de unidades disponibles es: {total_unidades}")

def busqueda_precio(stock, p_min, p_max):
    resultados = []
    for codigo in stock:
        precio = stock[codigo]["precio"] 
        unidades = stock[codigo]["unidades"]
        if p_min <= precio <= p_max and unidades > 0:
            nombre = stock[codigo]["nombre"]
            resultados.append(f"{nombre} ({codigo})")
            
    if len(resultados) > 0:
        print(f"El stock encontrado es: {resultados}")
    else:
        print("No hay stock en ese rango de precios.")

def actualizar_precio(stock, bodega, codigo, nuevo_precio):
    if buscar_codigo(bodega, codigo):
        clave_real_bodega = obtener_clave_real(bodega, codigo)
        bodega[clave_real_bodega]["precio"] = nuevo_precio
        
        if buscar_codigo(stock, codigo):
            clave_real_stock = obtener_clave_real(stock, codigo)
            stock[clave_real_stock]["precio"] = nuevo_precio
        return True
    return False

def agregar_stock(stock, bodega, codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades):
    if buscar_codigo(stock, codigo):
        return False

    stock[codigo] = {
        "nombre": nombre,
        "categoria": categoria,
        "marca": marca,
        "peso_kg": peso_kg,
        "es_importado": es_importado,
        "es_para_cachorro": es_para_cachorro,
        "precio": precio,
        "unidades": unidades
    }
    bodega[codigo] = {
        "precio": precio,
        "unidades": unidades
    }
    return True

def eliminar_stock(stock, bodega, codigo):
    if buscar_codigo(stock, codigo):
        clave_real = obtener_clave_real(stock, codigo)
        bodega.pop(clave_real)
        return True
    return False