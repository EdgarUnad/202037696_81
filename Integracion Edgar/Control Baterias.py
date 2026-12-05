"""Escenario 5: Monitoreo y protección de baterías."""

# Modificando el valor de 'voltios' se realizan las pruebas de los diferentes escenarios.
voltios = 25.0
chequeo_baterias = True
muestras = 0
max_muestras = 20  # Límite para evitar bucle infinito en consola.

while chequeo_baterias and muestras < max_muestras:
    if voltios > 30:
        print("PELIGRO: Sobretensión extrema")
        chequeo_baterias = False
    elif voltios < 21:
        print("Protección: Desconexión descarga")
        voltios += 1.0
    elif 21 <= voltios <= 27.5:
        print("Protección: Sistema en flotación")
        voltios += 0.2
    else:
        print("Protección: Disipador activado")
        voltios -= 1.5

    muestras += 1
    print(f"Muestra {muestras}: {voltios:.1f} V")

print("Fin del monitoreo.")