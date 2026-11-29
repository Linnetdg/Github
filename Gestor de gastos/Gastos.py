historial_gastos = []
monto_total = float(0)
def registrar_gasto(descripcion, monto, categoria):
    nuevo_gasto = {
        "Descripción": descripcion,
        "Monto": monto,
        "Categoría": categoria
    }
    return nuevo_gasto

accion = 0
while accion != "5":
    print("=== GESTOR DE GASTOS ===\n[1] Registrar gasto\n[2] Ver todos los gastos\n[3] Filtrar por categoría\n[4] Ver resumen total\n[5] Salir")
    accion = input("Seleccione una opción: ")

    ##--------REGISTRAR GASTOS--------
    if accion == "1":
        registrar_gasto_descripcion = input("Escriba la descripción de su gasto: ")
        registrar_gasto_monto = float(input("Ingresa el monto del gasto: $"))
        monto_total -= registrar_gasto_monto
        registrar_gasto_categoria = input("Categoría del gasto: ")
        historial_gastos.append(registrar_gasto(registrar_gasto_descripcion, registrar_gasto_monto, registrar_gasto_categoria))
        print("¡Gasto registrado con éxito!")

    ##-------VER TODOS LOS GASTOS---------
    elif accion == "2":
        for entradas in range(len(historial_gastos)):
            print(f"-----Gasto número {entradas + 1}-----")
            print("Descripción: ", historial_gastos[entradas]["Descripción"])
            print("Monto: $", historial_gastos[entradas]["Monto"])
            print("Categoría: ", historial_gastos[entradas]["Categoría"], "\n")
        if len(historial_gastos) == 0:
            print("\nSin historial de gastos...\n")

    ##-------FILTRO POR CATEGORÍA---------
    elif accion == "3":
        categoria_buscada = input("\n¿Qué categoría deseas buscar?\n")
        conteo_de_categoria = 0
        categorias_coincidentes = 0
        for categoria in range(len(historial_gastos)):
            if categoria_buscada == historial_gastos[categoria]["Categoría"]:
                conteo_de_categoria += historial_gastos[categoria]["Monto"]
                categorias_coincidentes += 1
        if categorias_coincidentes == 0:
            print("No se encontraron gastos en esa categoría...\n")
        else:
            print(f"En la categoría {categoria_buscada} ha habido un total de ${conteo_de_categoria} pesos.")

    ##------GASTO TOTAL--------
    elif accion == "4":
        if len(historial_gastos) == 0:
            print("\nSin historial de gastos...\n")
        else:
            totales = {}
            for gasto in historial_gastos:
                categoria = gasto["Categoría"]
                if categoria in totales:
                    totales[categoria] += gasto["Monto"]
                else:
                    totales[categoria] = gasto["Monto"]

            print("\n-----Resumen por categoría-----")
            for categoria, total in totales.items():
                print(f"{categoria}: ${total}")
            print(f"\nTotal gastado: ${-monto_total}\n")

    elif accion == "5":
        print("Saliendo del gestor de gastos...")
    else:
        print("Opción inválida. Por favor, seleccione una opción válida.")