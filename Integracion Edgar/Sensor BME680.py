# ESCENARIO 1: Código auditado
mapa_bme680 = {
    "0x60": {  
        "Señal": "Configuración de Filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100
        },
    "0x61": {
        "Señal": "Configuración Sensor Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200   
        },
    "0x62": {
        "Señal": "Configuración Sensor Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90
        },
}

# ------------------------------------------
# CONSULTA SEGURA PASO 4
# ------------------------------------------
def consulta_segura_bme680(mapa, direccion):


    # Acceso al diccionario de manera segura
    datos = mapa.get(direccion)

    if datos is None:
        print(f"\n>>> X Error: La Dirección '{direccion}' No Existe en el Mapa de Señales del Sensor")
        print(f"   Direcciones validas: {' , '.join(mapa.keys())}")
        return False
    else:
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


    print("\n" + "=" * 90)
    print("  BIENVENIDO AL SISTEMA DE CONSULTA DEL SENSOR BME680")
    print("  Tarea 3 - Lenguajes Interpretados")
    print("=" * 90)

    # Muestra el mapa completo al inicio
    mostrar_mapa_bme680(mapa_bme680)

    # Control de bucle para consultas
    Ciclos_Maximos = 3
    Contador_Ciclos = 0

    print(f"\n  Tiene un máximo de {Ciclos_Maximos} intentos para consultar registros del sensor BME680.")
    print("  Escribe 'Salir' para finalizar el programa en cualquier momento.\n")

    while Contador_Ciclos < Ciclos_Maximos:

        direccion = input(
            f"[Consulta {Contador_Ciclos + 1}/{Ciclos_Maximos}]"
            f" Ingrese la dirección del registro a consultar (ej. 0x60): "
        ).strip()

        # Salida Anticipada
        if direccion.lower() == 'salir':
            print("\n>>> Saliendo del programa. ¡Hasta luego! <<<")
            break

        # Validación que no este vacio
        if not direccion:
            print("\n>>> X Error: La entrada no puede estar vacía. Por favor, ingrese una dirección válida.")
            continue

        # Realizar la consulta Segura
        if consulta_segura_bme680(mapa_bme680, direccion):
            Contador_Ciclos += 1

    # Mensaje de finalización del bucle
    if Contador_Ciclos >= Ciclos_Maximos:
        print(
            f"\n>>> Se ha alcanzado el número máximo de intentos. "
            f"Finalizando el programa. <<<"
        )
    else:
        print(
            f"\n>>> Programa finalizado por el usuario. "
            f"Consultas realizadas: {Contador_Ciclos} <<<"
        )

# ---------------------------------------------------------
# Punto de entrada del programa
# ---------------------------------------------------------
if __name__ == "__main__":

    
    main()