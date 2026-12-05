"""Escenario 1: Consulta y visualización del mapa de registros BME680."""

MAPA_BME680 = {
    "0x60": {
        "Señal": "Configuración de Filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100,
    },
    "0x61": {
        "Señal": "Configuración Sensor Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200,
    },
    "0x62": {
        "Señal": "Configuración Sensor Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90,
    },
}


# ------------------------------------------
# CONSULTA SEGURA PASO 4
# ------------------------------------------
def consulta_segura_bme680(mapa, direccion):
    """Consulta una dirección en el mapa de registros de forma segura."""
    datos = mapa.get(direccion)

    if datos is None:
        print(
            f"\n>>> X Error: La Dirección '{direccion}' "
            "No Existe en el Mapa de Señales del Sensor"
        )
        print(f"   Direcciones validas: {' , '.join(mapa.keys())}")
        return False

    print(f"\n>>> '\u2714' Registro Encontrado: {direccion}")
    print(f"   {'Nombre Señal:':<25} {datos.get('Señal', 'N/D')}")
    print(f"   {'Estado:':<25} {datos.get('status', 'N/D')}")
    print(f"   {'Valor de Calibración:':<25} {datos.get('calib_val', 'N/D')}")
    print(f"   {'Límite:':<25} {datos.get('limit', 'N/D')}")
    return True


# -----------------------------------------------------
# Paso para Mostrar Mapa Completo
# -----------------------------------------------------
def mostrar_mapa_bme680(mapa):
    """Imprime en consola la tabla completa de registros del BME680."""
    print("\n" + "=" * 90)
    print(" MAPA DE REGISTROS DEL SENSOR BME680:")
    print("=" * 90)

    print(
        f"   {'Dirección':<12}"
        f"{'Nombre Señal':<35}"
        f"{'Estado':<12}"
        f"{'Valor de Calibración':<23}"
        f"{'Límite':<10}"
    )

    print("-" * 90)

    for direccion, datos in mapa.items():
        print(
            f"   {direccion:<12}"
            f"{datos.get('Señal', 'N/D'):<35}"
            f"{str(datos.get('status', 'N/D')):<12}"
            f"{str(datos.get('calib_val', 'N/D')):<23}"
            f"{str(datos.get('limit', 'N/D')):<10}"
        )

    print("=" * 90)


# --------------------------------------------------------
#   Bucle de Control
# --------------------------------------------------------
def main():
    """Ejecuta el flujo interactivo de consulta del sensor BME680."""
    print("\n" + "=" * 90)
    print("  BIENVENIDO AL SISTEMA DE CONSULTA DEL SENSOR BME680")
    print("  Tarea 3 - Lenguajes Interpretados")
    print("=" * 90)

    mostrar_mapa_bme680(MAPA_BME680)

    ciclos_maximos = 3
    contador_ciclos = 0

    print(
        f"\n  Tiene un máximo de {ciclos_maximos} intentos para "
        "consultar registros del sensor BME680."
    )
    print(
        "  Escribe 'Salir' para finalizar el programa en cualquier momento.\n"
    )

    while contador_ciclos < ciclos_maximos:
        direccion = input(
            f"[Consulta {contador_ciclos + 1}/{ciclos_maximos}]"
            " Ingrese la dirección del registro a consultar (ej. 0x60): "
        ).strip()

        if direccion.lower() == "salir":
            print("\n>>> Saliendo del programa. ¡Hasta luego! <<<")
            break

        if not direccion:
            print(
                "\n>>> X Error: La entrada no puede estar vacía. "
                "Por favor, ingrese una dirección válida."
            )
            continue

        if consulta_segura_bme680(MAPA_BME680, direccion):
            contador_ciclos += 1

    if contador_ciclos >= ciclos_maximos:
        print(
            "\n>>> Se ha alcanzado el número máximo de intentos. "
            "Finalizando el programa. <<<"
        )
    else:
        print(
            "\n>>> Programa finalizado por el usuario. "
            f"Consultas realizadas: {contador_ciclos} <<<"
        )


# ---------------------------------------------------------
# Punto de entrada del programa
# ---------------------------------------------------------
if __name__ == "__main__":
    main()