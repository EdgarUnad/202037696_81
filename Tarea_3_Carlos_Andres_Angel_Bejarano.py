"""Módulo de consulta segura de registros (Tarea 3 - Escenario 5)."""

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}

intentos_maximos = 3
ciclo = 0

print("--- Interfaz de Consulta Segura: Registros Phocos MPPT ---")

while ciclo < intentos_maximos:
    direccion = input(
        f"Ingrese la dirección hexadecimal a consultar (Intento {ciclo + 1}/{intentos_maximos}): "
    )
    registro = mppt_phocos.get(
        direccion, "ERROR: Dirección de memoria no válida o no asignada."
    )
    print(f"Lectura en {direccion}: {registro}\n")
    ciclo += 1

print("Límite de consultas alcanzado. Ejecución finalizada para proteger la terminal.")