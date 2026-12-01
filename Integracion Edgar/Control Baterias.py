# ESCENARIO 5: Monitoreo y protección de baterías

voltios = 25.0 # Modificando este valor se realizan las pruebas de los diferentes escenarios
chequeo_baterias = True
muestras = 0
max_muestras = 20 # Límite para evitar bucle infinito en consola

while chequeo_baterias and muestras < max_muestras:
    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False
    elif voltios < 21:
        print("Protección: Desconexión de carga por descarga")
        voltios += 1.0
    elif voltios >= 21 and voltios <= 27.5:
        print("Protección: Sistema operativo en flotación")
        voltios += 0.2
    else:
        print("Protección: Disipador térmico activado")
        voltios -= 1.5
    muestras += 1
    print(f"Muestra {muestras}: {voltios:.1f} V")
print("Fin del monitoreo.")
