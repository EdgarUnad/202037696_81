# ESCENARIO 2: Dosificación de Presión en Red de Gas Natural (Transductor XMLP010BC71F)
# Autor: Sergio Esteban Suárez Díaz | Lenguajes Interpretados 202037696_81 | Tarea 2

# Restricciones físicas del datasheet (Bar)
LIMITE_INSUFICIENTE = 2.0   # Por debajo: inyectar_gas
LIMITE_NOMINAL = 4.5        # Hasta este valor: flujo_normal
LIMITE_CRITICO = 6.0        # Al llegar a este valor: abortar la operación
MAX_LECTURAS = 10           # Lecturas consecutivas máximas (evita sobrecarga del bus)


def monitorear_presion(presion):
    """Simula el lazo de control del transductor a partir de una presión inicial."""
    print(f"\n--- Presión inicial: {presion:.2f} Bar ---")
    for lectura in range(1, MAX_LECTURAS + 1):
        presion = round(presion, 2)        # Evita errores de punto flotante en los umbrales
        if presion >= LIMITE_CRITICO:      # Prioridad 1: umbral crítico de seguridad
            print(f"L{lectura:02d} | {presion:.2f} Bar | CRÍTICO: Ruptura inminente. Abortar.")
            break
        elif presion < LIMITE_INSUFICIENTE:  # Prioridad 2: presión insuficiente
            print(f"L{lectura:02d} | {presion:.2f} Bar | Acción: Inyectando presión a la red")
            presion += 0.5
        elif presion <= LIMITE_NOMINAL:      # Prioridad 3: rango nominal (2.0 a 4.5 Bar)
            print(f"L{lectura:02d} | {presion:.2f} Bar | Acción: Flujo nominal estabilizado")
            presion += 0.1
        else:                                # Prioridad 4: sobrepresión (> 4.5 Bar)
            print(f"L{lectura:02d} | {presion:.2f} Bar | Acción: Purga de emergencia abierta")
            presion -= 0.8
    print(f"Fin del lazo. Presión final: {presion:.2f} Bar")


# Casos de prueba que recorren las cuatro ramas del datasheet
for presion_inicial in (1.0, 5.0, 6.5):
    monitorear_presion(presion_inicial)
