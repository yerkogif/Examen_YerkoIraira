import validaciones as vld

def main():
 
    stock = {
        'M001': {"nombre": 'alimento premium', "categoria": 'comida', "marca": 'Dogplus', "peso": '10', "es importado": 'si', "es para cachorro": 'no'},
        'M002': {"nombre": 'arena aglomerante', "categoria": 'higiene', "marca": 'catclean', "peso": '8', "es importado": 'no', "es para cachorro": 'no'},
        'M003': {"nombre": 'snack dental', "categoria": 'snack', "marca": 'BiteJoy', "peso": '1', "es importado": 'si', "es para cachorro": 'si'},
        'M004': {"nombre": 'Shampoo suave', "categoria": 'higiene', "marca": 'petcare', "peso": '0.5', "es importado": 'no', "es para cachorro": 'si'},
        'M005': {"nombre": 'correo nylon', "categoria": 'accesorio', "marca": 'walkpro', "peso": '0.3', "es importado": 'si', "es para cachorro": 'no'},
        'M006': {"nombre": 'cama mediana', "categoria": 'accesorio', "marca": 'cosypet', "peso": '2', "es importado": 'no', "es para cachorro": 'no'}
    }

    bodega = {
        'M001': {"precio": 32990, "unidades": 12},
        'M002': {"precio": 9990, "unidades": 0},
        'M003': {"precio": 5490, "unidades": 25},
        'M004': {"precio": 7990, "unidades": 5},
        'M005': {"precio": 11990, "unidades": 7},
        'M006': {"precio": 24990, "unidades": 3}
    }

    while True:
        vld.mostrar_menu()
        op = vld.leer_opcion()

        if op == 1:
            tip = input("Ingrese tipo de categoria (comida/higiene/snack/accesorio): ")
            vld.unidades_categoria(stock, bodega, tip)

        elif op == 2:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                if p_min < 0 or p_max < 0:
                    print("[ERROR] Los precios deben ser positivos.")
                elif p_min > p_max:
                    print("[ERROR] El precio mínimo no puede ser mayor al máximo.")
                else:
                    vld.busqueda_precio(stock, p_min, p_max)
            except ValueError:
                print("[ERROR] Debe ingresar valores numéricos.")

        elif op == 3:
            cod = input("Ingrese código del producto: ")
            if vld.buscar_codigo(bodega, cod):
                try:
                    nuevo_p = int(input("Ingrese nuevo precio: "))
                    if nuevo_p > 0:
                        vld.actualizar_precio(stock, bodega, cod, nuevo_p)
                        print("Precio actualizado con éxito.")
                    else:
                        print("[ERROR] El precio debe ser mayor a 0")
                except ValueError:
                    print("[ERROR] Debe ingresar un precio numérico.")
            else:
                print("[ERROR] Código no existe")

        elif op == 4:
            cod = input("Ingrese nuevo codigo de producto (ej. M007): ").upper()
            if len(cod) == 0:
                print("[ERROR] El código no puede estar vacío.")
                continue
            if vld.buscar_codigo(stock, cod):
                print("[ERROR] Código ya existe")
                continue
            nom = input("Ingrese nombre: ")
            if len(nom) == 0:
                print("[ERROR] El nombre no puede estar vacío.")
                continue
            cat = input("Ingrese categoria (comida/higiene/snack/accesorio): ").lower()
            if cat not in ["comida", "higiene", "snack", "accesorio"]:
                print("[ERROR] Categoria inválida.")
                continue

            mar = input("Ingrese marca: ")
            if len(mar) == 0:
                print("[ERROR] La marca no puede estar vacía.")
                continue

            pes = input("Ingrese peso en kg: ")
            try:
                float(pes)
            except ValueError:
                print("[ERROR] Peso inválido.")
                continue

            imp = input("¿Es importado? (si/no): ").lower()
            if imp != "si" and imp != "no":
                print("[ERROR] Debe responder con 'si' o 'no'.")
                continue

            cach = input("¿Es para cachorro? (si/no): ").lower()  
            if cach != "si" and cach != "no":
                print("[ERROR] Debe responder con 'si' o 'no'.")
                continue

            try:
                precio_in = int(input("Ingrese precio: "))
                unidades_in = int(input("Ingrese unidades: "))
                if precio_in <= 0 or unidades_in < 0:
                    print("[ERROR] Precio o unidades no válidos.")
                    continue
            except ValueError:
                print("[ERROR] Debe ingresar valores numéricos.")
                continue

            if vld.agregar_stock(stock, bodega, cod, nom, cat, mar, pes, imp, cach, precio_in, unidades_in):
                print("Producto agregado con éxito.")
            else:
                print("[ERROR] No se pudo agregar.")

        elif op == 5:
            cod = input("Ingrese código a eliminar: ")
            if vld.eliminar_stock(stock, bodega, cod):
                print("Producto eliminado con éxito.")
            else:
                print("[ERROR] Código no existe")

        elif op == 6:
            print("Programa finalizado. ¡Hasta pronto!")
            break


if __name__ == "__main__":
    main()