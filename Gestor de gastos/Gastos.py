historial_gastos = []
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

    if accion == "1":
        registrar_gasto_descripcion = input("Escriba la descripción de su gasto: ")
        registrar_gasto_monto = float(input("Ingresa el monto del gasto: $"))
        registrar_gasto_categoria = input("Categoría del gasto: ")
        historial_gastos = [registrar_gasto(registrar_gasto_descripcion, registrar_gasto_monto, registrar_gasto_categoria)]
        print("¡Gasto registrado con éxito!")
    elif accion == "2":
        ver_gastos()

    elif accion == "3":
        filtrar_por_categoria()

    elif accion == "4":
        ver_resumen_total()
    elif accion == "5":
        print("Saliendo del gestor de gastos...")
    else:
        print("Opción inválida. Por favor, seleccione una opción válida.")