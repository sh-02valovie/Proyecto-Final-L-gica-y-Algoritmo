#Sistema para el control de gastos personales:

def pedir_entero_positivo(mensaje):
    """Pide un número entero mayor que 0 y evita errores por texto, ceros o negativos."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            print("Error: debe ingresar un número entero mayor que cero.")
        except ValueError:
            print("Error: debe ingresar un número entero válido, no texto.")


def pedir_numero_no_negativo(mensaje, permitir_cero=True):
    """Pide un número; si permitir_cero es False, exige que sea mayor que 0."""
    while True:
        try:
            valor = float(input(mensaje))
            if permitir_cero and valor >= 0:
                return valor
            if not permitir_cero and valor > 0:
                return valor
            if permitir_cero:
                print("Error: el monto no puede ser negativo.")
            else:
                print("Error: el valor debe ser mayor que cero.")
        except ValueError:
            print("Error: debe ingresar un valor numérico válido.")


def pedir_texto_no_vacio(mensaje):
    """Solicita un texto y evita que quede vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("Error: este campo no puede quedar vacío.")


def calcular_totales(categorias, matriz_gastos):
    """Calcula totales por día, totales por categoría y gasto total."""
    cantidad_dias = len(matriz_gastos)
    cantidad_categorias = len(categorias)

    totales_por_dia = []
    for fila in matriz_gastos:
        suma_dia = 0.0
        for monto in fila:
            suma_dia += monto
        totales_por_dia.append(suma_dia)

    totales_por_categoria = []
    for col in range(cantidad_categorias):
        suma_cat = 0.0
        for fila in range(cantidad_dias):
            suma_cat += matriz_gastos[fila][col]
        totales_por_categoria.append(suma_cat)

    gasto_total = 0.0
    for total_dia in totales_por_dia:
        gasto_total += total_dia

    return totales_por_dia, totales_por_categoria, gasto_total


def mostrar_resumen_completo(presupuesto, categorias, matriz_gastos):
    """Calcula y muestra el resumen general y el análisis de gastos."""
    cantidad_dias = len(matriz_gastos)
    cantidad_categorias = len(categorias)
    totales_por_dia, totales_por_categoria, gasto_total = calcular_totales(categorias, matriz_gastos)

    presupuesto_restante = presupuesto - gasto_total
    porcentaje_usado = (gasto_total / presupuesto) * 100 if presupuesto > 0 else 0.0
    promedio_diario = gasto_total / cantidad_dias if cantidad_dias > 0 else 0.0

    # Día con mayor y menor gasto
    mayor_gasto_dia = totales_por_dia[0]
    menor_gasto_dia = totales_por_dia[0]
    indice_dia_mayor = 0
    indice_dia_menor = 0

    for i in range(1, cantidad_dias):
        if totales_por_dia[i] > mayor_gasto_dia:
            mayor_gasto_dia = totales_por_dia[i]
            indice_dia_mayor = i
        if totales_por_dia[i] < menor_gasto_dia:
            menor_gasto_dia = totales_por_dia[i]
            indice_dia_menor = i

    # Categoría con mayor y menor gasto
    mayor_gasto_cat = totales_por_categoria[0]
    menor_gasto_cat = totales_por_categoria[0]
    indice_cat_mayor = 0
    indice_cat_menor = 0

    for j in range(1, cantidad_categorias):
        if totales_por_categoria[j] > mayor_gasto_cat:
            mayor_gasto_cat = totales_por_categoria[j]
            indice_cat_mayor = j
        if totales_por_categoria[j] < menor_gasto_cat:
            menor_gasto_cat = totales_por_categoria[j]
            indice_cat_menor = j

    # Días superiores al promedio y días sin gastos
    dias_sobre_promedio = 0
    dias_sin_gastos = 0
    for total_dia in totales_por_dia:
        if total_dia > promedio_diario:
            dias_sobre_promedio += 1
        if total_dia == 0:
            dias_sin_gastos += 1

    # Categorías que superan el 40% del gasto total
    categorias_mas_40 = []
    if gasto_total > 0:
        for j in range(cantidad_categorias):
            porcentaje_cat = (totales_por_categoria[j] / gasto_total) * 100
            if porcentaje_cat > 40:
                categorias_mas_40.append(f"{categorias[j]} ({porcentaje_cat:.2f}%)")

    print("\n-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    print("           RESUMEN GENERAL")
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    print(f"Presupuesto inicial:       {presupuesto:.2f}")
    print(f"Gasto total del periodo:   {gasto_total:.2f}")
    print(f"Presupuesto restante:      {presupuesto_restante:.2f}")
    print(f"Porcentaje utilizado:      {porcentaje_usado:.2f}%")
    print(f"Promedio de gasto diario:  {promedio_diario:.2f}")

    print("\n--- Gasto total por categoría ---")
    for j in range(cantidad_categorias):
        print(f"  * {categorias[j]}: {totales_por_categoria[j]:.2f}")

    print("\n--- Gasto total por día ---")
    for i in range(cantidad_dias):
        print(f"  * Día {i + 1}: {totales_por_dia[i]:.2f}")

    print("\n=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    print("          ANÁLISIS DE GASTOS")
    print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    if gasto_total > presupuesto:
        print("Estado del presupuesto:    ¡ALERTA! El presupuesto fue superado.")
    else:
        print("Estado del presupuesto:    Dentro del presupuesto disponible.")

    print(f"Día con mayor gasto:       Día {indice_dia_mayor + 1} ({mayor_gasto_dia:.2f})")
    print(f"Día con menor gasto:       Día {indice_dia_menor + 1} ({menor_gasto_dia:.2f})")
    print(f"Categoría con mayor gasto: {categorias[indice_cat_mayor]} ({mayor_gasto_cat:.2f})")
    print(f"Categoría con menor gasto: {categorias[indice_cat_menor]} ({menor_gasto_cat:.2f})")
    print(f"Días sobre el promedio:    {dias_sobre_promedio}")
    print(f"Días sin gastos:           {dias_sin_gastos}")

    if len(categorias_mas_40) > 0:
        print("Categorías > 40% total:    " + ", ".join(categorias_mas_40))
    else:
        print("Categorías > 40% total:    Ninguna categoría supera el 40%.")
    print("==========================================\n")


def consultar_dia(categorias, matriz_gastos):
    """Consulta los gastos de un día específico validando el rango."""
    cantidad_dias = len(matriz_gastos)
    totales_por_dia, _, _ = calcular_totales(categorias, matriz_gastos)

    while True:
        dia_num = pedir_entero_positivo(f"Ingrese el número de día a consultar (1 a {cantidad_dias}): ")
        if 1 <= dia_num <= cantidad_dias:
            indice_dia = dia_num - 1
            print(f"\n--- Gastos del Día {dia_num} ---")
            for j in range(len(categorias)):
                print(f"  * {categorias[j]}: {matriz_gastos[indice_dia][j]:.2f}")
            print(f"Total del Día {dia_num}: {totales_por_dia[indice_dia]:.2f}\n")
            break
        print(f"Error: el día debe estar entre 1 y {cantidad_dias}.")


def consultar_categoria(categorias, matriz_gastos):
    """Consulta los gastos de una categoría específica validando el rango."""
    cantidad_dias = len(matriz_gastos)
    cantidad_categorias = len(categorias)
    _, totales_por_categoria, _ = calcular_totales(categorias, matriz_gastos)

    print("\nCategorías disponibles:")
    for j in range(cantidad_categorias):
        print(f"  {j + 1}. {categorias[j]}")

    while True:
        cat_num = pedir_entero_positivo(f"Ingrese el número de categoría a consultar (1 a {cantidad_categorias}): ")
        if 1 <= cat_num <= cantidad_categorias:
            indice_cat = cat_num - 1
            print(f"\n--- Gastos en '{categorias[indice_cat]}' ---")
            for i in range(cantidad_dias):
                print(f"  * Día {i + 1}: {matriz_gastos[i][indice_cat]:.2f}")
            print(f"Total en '{categorias[indice_cat]}': {totales_por_categoria[indice_cat]:.2f}\n")
            break
        print(f"Error: la categoría debe estar entre 1 y {cantidad_categorias}.")


def menu_consultas(presupuesto, categorias, matriz_gastos):
    """Muestra el menú de consultas hasta que el usuario elija salir."""
    while True:
        print("=-=-=-=-=-=- MENÚ DE CONSULTAS -=-=-=-=-=-=")
        print("1. Consultar los gastos de un día específico")
        print("2. Consultar los gastos de una categoría específica")
        print("3. Mostrar el resumen completo")
        print("4. Salir")
        print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")

        opcion = pedir_entero_positivo("Seleccione una opción (1-4): ")

        if opcion == 1:
            consultar_dia(categorias, matriz_gastos)
        elif opcion == 2:
            consultar_categoria(categorias, matriz_gastos)
        elif opcion == 3:
            mostrar_resumen_completo(presupuesto, categorias, matriz_gastos)
        elif opcion == 4:
            print("Saliendo del programa. ¡Hasta pronto!")
            break
        else:
            print("Error: opción no válida. Elija un número del 1 al 4.\n")


# --- PROGRAMA PRINCIPAL ---
print("---SISTEMA DE CONTROL DE GASTOS PERSONALES ---\n")

presupuesto = pedir_numero_no_negativo(
    "Ingrese el presupuesto disponible para el periodo: ",
    permitir_cero=False
)
cantidad_dias = pedir_entero_positivo("Ingrese la cantidad de días a registrar: ")
cantidad_categorias = pedir_entero_positivo("Ingrese la cantidad de categorías de gastos: ")

categorias = []
for c in range(cantidad_categorias):
    nombre_cat = pedir_texto_no_vacio(f"Nombre de la categoría {c + 1}: ")
    categorias.append(nombre_cat)

matriz_gastos = []
for dia in range(cantidad_dias):
    fila_dia = []
    print(f"\n--- Registro del Día {dia + 1} ---")
    for cat in categorias:
        monto = pedir_numero_no_negativo(
            f"Monto en '{cat}' (Día {dia + 1}): ",
            permitir_cero=True
        )
        fila_dia.append(monto)
    matriz_gastos.append(fila_dia)

# Mostrar resumen inicial tras el registro y abrir menú de consultas
mostrar_resumen_completo(presupuesto, categorias, matriz_gastos)
menu_consultas(presupuesto, categorias, matriz_gastos)
