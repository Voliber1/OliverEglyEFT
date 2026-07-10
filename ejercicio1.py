def mostrar_menu():
    print("==============MENU==============")
    print("1. Cupos por tipo de plan")
    print("2. Busqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("================================")
    



def leer_opcion():
    while True:
        try:
            op=int(input("Ingrese una opcion: "))
            if op >= 1 or op <=6:
                return op
            else:
                print("Las opciones son de el 1 al 6")
        except ValueError:
            print("solo debe ingresar numero")
            


def cupos_tipo(tipo, planes, inscripciones):
    a = True
    total_stock=0
    while a:
        for clave, datos in planes.items():
            if tipo.lower() == datos[1]:
                p=inscripciones[clave][1]
                total_stock += p
                
        print(f"total de cupos disponibles {total_stock}")
        a = False

                


def busqueda_precio(p_min, p_max, planes, inscripciones):
    resultado =[]
    for clave, datos in inscripciones.items():
        precio = datos[0]
        stock = datos[1]
        if precio >= p_min and precio <= p_max:
            resultado.append(f"{planes[clave][0]}--{clave}")
            print((f"{planes[clave][0]}--{clave}"))
        

def buscar_codigo(codigo, inscripciones):
    return codigo in inscripciones



def actualizar_plan(codigo, nuevo_precio, inscripciones, planes):
    if buscar_codigo(codigo, inscripciones):
        inscripciones[codigo][0] = nuevo_precio
        



def validar_codigo_nuevo(codigo, planes):
    if codigo.strip()== "":
        return False
    if codigo in planes:
        return False
    return True

def validar_texto_no_vacio(texto):
    return texto.strip() != ""


def validar_entero_positivo(valor_texto):
    try:
        valor= int(valor_texto)
        return valor > 0
    except ValueError:
        return False

def validar_entero_negativo(valor_texto):
    try:
        valor= int(valor_texto)
        return valor >= 0
    except ValueError:
        return False


def eliminar_plan(codigo, planes, inscripciones):
    if buscar_planes(planes, inscripciones):
        del planes[codigo]
        del inscripciones[codigo]
        return True
    else:
        return False

planes = {
    'F001':['Plan Basico', 'mensual', 1, False, False, 'libre'],
    'F002':['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003':['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004':['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005':['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006':['Plan Nocturno', 'mensual', 1, False, True, 'noche']
    }


inscripciones ={
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15]
    }






op = 0
ejecutando = True
while ejecutando:
    mostrar_menu()
    op = leer_opcion()

    if op == 1:
        tipo=input("Ingrese el tipo de plan que desee  ").lower()
        cupos_tipo(tipo,planes, inscripciones)
        
        
    elif op == 2:
        p_min=None
        p_max=None
        while p_min is None or p_max is None:
            try:
                p_min=int(input("Ingrese el precio minimo"))
                p_max=int(input("Ingrese el precio maximo"))
            except ValueError:
                print("debe ingresar un valor entero")
                p_min = None
                p_max = None
        busqueda_precio(p_min, p_max, planes, inscripciones)
            

        
    elif op == 3:
        repetir = "a"
        while repetir == "a":
            planes2 = input("Ingrese planes de inscripcion: ").upper()
            nuevo_precio_valido=False
            while not nuevo_precio_valido:
                nuevo_precio_texto = input ("ingrese nuevo precio: ")
                if validar_entero_positivo(nuevo_precio_texto):
                    nuevo_precio = int(nuevo_precio_texto)
                    nuevo_precio_valido=True
                else:
                    print("el precio debe ser un entero positivo")

            if actualizar_plan(planes2,nuevo_precio, inscripciones, planes):
                print("precio actualizado")
            else:
                print("el plan no existe")

            repetir = input("desea acualizar otro precio (s/n): ").lower
        
    elif op == 4:
        pass
        
    elif op == 5:
        planes = input("ingrese el plan de la inscripcion que desea eliminar: ").lower()
        if eliminar_plan(plan, incripciones, codigo):
            print("Producto eliminado")
        else:
            print("el codigo no existe")
        
    elif op == 6:
        print("gracias por usar el sistema")
        ejecutando = False

        

















