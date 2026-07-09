planes = {
    "F001": ["Plan Básico", "mensual", 1, False, False, "libre"],
    "F002": ["Plan Full", "mensual", 1, True, True, "libre"],
    "F003": ["Plan Estudiante", "trimestral", 3, False, True, "tarde"],
    "F004": ["Plan Senior", "trimestral", 3, True, False, "mañana"]
}

inscripciones = {
    "F001": [14990, 30],
    "F002": [22990, 10],
    "F003": [39990, 0],
    "F004": [35990, 6]
}

def leer_opcion():
    while True:
        try:
            op = int(input("Ingrese opción: "))
            if 1 <= op <= 6:
                return op
            else:
                print("Debe seleccionar una opción válida")
        except:
            print("Debe seleccionar una opción válida")

def buscar_codigo(codigo, planes):
    return codigo.upper() in planes

def cupos_tipo(tipo, planes, inscripciones):
    total = 0
    tipo = tipo.lower()

    for codigo in planes:
        if planes[codigo][1].lower() == tipo:
            total += inscripciones[codigo][1]

    print("El total de cupos disponibles es:", total)

def busqueda_precio(p_min, p_max, planes, inscripciones):
    lista = []

    for codigo in inscripciones:
        precio = inscripciones[codigo][0]
        cupos = inscripciones[codigo][1]

        if precio >= p_min and precio <= p_max and cupos > 0:
            lista.append(planes[codigo][0] + "--" + codigo)

    if len(lista) == 0:
        print("No hay planes en ese rango de precios.")
    else:
        lista.sort()
        print("Los planes encontrados son:", lista)

def actualizar_precio(codigo, nuevo_precio, planes, inscripciones):
    codigo = codigo.upper()
    if buscar_codigo(codigo, planes):
        inscripciones[codigo][0] = nuevo_precio
        return True
    return False

def agregar_plan(codigo, nombre, tipo, duracion, piscina, clases, horario, precio, cupos, planes, inscripciones):
    codigo = codigo.upper()

    if buscar_codigo(codigo, planes):
        return False

    if nombre.strip() == "":
        return False
    if tipo.lower() not in ["mensual", "trimestral", "anual"]:
        return False
    if duracion <= 0 or precio <= 0 or cupos < 0:
        return False
    if piscina.lower() not in ["s", "n"] or clases.lower() not in ["s", "n"]:
        return False
    if horario.strip() == "":
        return False

    piscina = piscina.lower() == "s"
    clases = clases.lower() == "s"

    planes[codigo] = [nombre, tipo.lower(), duracion, piscina, clases, horario]
    inscripciones[codigo] = [precio, cupos]
    return True

def eliminar_plan(codigo, planes, inscripciones):
    codigo = codigo.upper()

    if buscar_codigo(codigo, planes):
        del planes[codigo]
        del inscripciones[codigo]
        return True
    return False

while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("=====================================")

    opcion = leer_opcion()

    if opcion == 1:
        tipo = input("Ingrese tipo de plan a consultar: ")
        cupos_tipo(tipo, planes, inscripciones)

    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    busqueda_precio(p_min, p_max, planes, inscripciones)
                    break
                else:
                    print("Debe ingresar valores válidos")
            except:
                print("Debe ingresar valores enteros")

    elif opcion == 3:
        seguir = "s"
        while seguir == "s":
            codigo = input("Ingrese código del plan: ")
            try:
                nuevo = int(input("Ingrese nuevo precio: "))
                if nuevo > 0:
                    if actualizar_precio(codigo, nuevo, planes, inscripciones):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("Precio inválido")
            except:
                print("Precio inválido")

            seguir = input("¿Desea actualizar otro precio (s/n)?: ").lower()

    elif opcion == 4:
        try:
            codigo = input("Ingrese código del plan: ")
            nombre = input("Ingrese nombre del plan: ")
            tipo = input("Ingrese tipo (mensual/trimestral/anual): ")
            duracion = int(input("Ingrese duración (meses): "))
            piscina = input("¿Incluye acceso a piscina? (s/n): ")
            clases = input("¿Incluye clases grupales? (s/n): ")
            horario = input("Ingrese horario: ")
            precio = int(input("Ingrese precio: "))
            cupos = int(input("Ingrese cupos: "))

            if agregar_plan(codigo, nombre, tipo, duracion, piscina, clases, horario, precio, cupos, planes, inscripciones):
                print("Plan agregado")
            else:
                print("Error en los datos o el código ya existe")
        except:
            print("Error al agregar plan")

    elif opcion == 5:
        codigo = input("Ingrese código del plan a eliminar: ")
        if eliminar_plan(codigo, planes, inscripciones):
            print("Plan eliminado")
        else:
            print("El código no existe")

    elif opcion == 6:
        print("Programa finalizado.")
        break