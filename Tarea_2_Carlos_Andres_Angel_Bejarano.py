"""Módulo de control de nivel de tanque (Tarea 2 - Escenario 3)."""

monitoreo = True
nivel = 10
ciclos = 0

while monitoreo and ciclos < 38:
    ciclos += 1

    if nivel == 0 or nivel == 100:
        print(f"[{nivel}%] ERROR: Falla de lectura del sensor")
        monitoreo = False
    elif nivel < 15:
        print(f"[{nivel}%] Control: Bomba encendida - Nivel bajo")
        nivel += 5
    elif 15 <= nivel <= 85:
        print(f"[{nivel}%] Control: Operación hidráulica normal")
        nivel += 2
    else:
        print(f"[{nivel}%] Control: Bomba apagada - Tanque lleno")
        nivel -= 4

print("Monitoreo finalizado por límite de ciclos o falla del sensor.")