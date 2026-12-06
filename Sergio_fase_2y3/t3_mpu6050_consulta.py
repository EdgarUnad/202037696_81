# ESCENARIO 2 - Tarea 3: Giroscopio e inclinómetro de maquinaria pesada (MPU6050, I2C)
# Autor: Sergio Esteban Suárez Díaz | Lenguajes Interpretados 202037696_81

# Mapa de registros corregido (InvenSense RM-MPU-6000A-00, Rev. 4.2)
registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",   # Byte alto de la aceleración en X: ACCEL_XOUT[15:8]
        "bit_mask": 0xFF,                  # Los 8 bits del byte son datos
        "sampling_rate": 1000,             # Hz (tasa de salida del acelerómetro)
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",   # Byte alto de la aceleración en Y: ACCEL_YOUT[15:8]
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",     # Gestión de energía; el sensor arranca dormido
        "bit_mask": 0x40,                  # Bit 6 = SLEEP
        "sampling_rate": 100,              # Hz
    },
}

MAX_CONSULTAS = 3                     # Consultas permitidas por ejecución
MAX_ITERACIONES = 0x76                # Tope del ciclo: el banco va de 0x00 a 0x75 (118)


def buscar_registro(consulta):
    """Busca por dirección hexadecimal ("3b", "0x3B") o por nombre de registro."""
    consulta = consulta.strip()
    try:
        direccion = f"0x{int(consulta, 16):02X}"         # Normaliza la dirección
    except ValueError:
        direccion = None
    datos = registro_mpu.get(direccion) if direccion else None   # Acceso seguro con .get()
    if datos is not None:
        return direccion, datos
    iteraciones = 0
    for direccion, datos in registro_mpu.items():        # Búsqueda por nombre
        iteraciones += 1
        if iteraciones > MAX_ITERACIONES:                # Control numérico del ciclo
            break
        if datos.get("register_name") == consulta.upper():
            return direccion, datos
    return None, None


def mostrar_registro(direccion, datos):
    """Imprime las especificaciones del registro en orden fijo."""
    mascara = datos.get("bit_mask", 0)
    print(f"  Dirección     : {direccion}")
    print(f"  register_name : {datos.get('register_name', 'N/D')}")
    print(f"  bit_mask      : 0x{mascara:02X} (0b{mascara:08b})")
    print(f"  sampling_rate : {datos.get('sampling_rate', 'N/D')} Hz")


print("=== Consulta del mapa de registros MPU6050 ===")
for direccion, datos in registro_mpu.items():                # Guía para el usuario
    print(f"  {direccion} -> {datos.get('register_name')}")
print("Ejemplos de consulta: 0x3B, 3b o PWR_MGMT_1")
for intento in range(1, MAX_CONSULTAS + 1):
    consulta = input(f"\n[{intento}/{MAX_CONSULTAS}] Dirección hex o nombre de registro (Enter = salir): ")
    if not consulta.strip():
        print("Consulta finalizada por el usuario.")
        break
    direccion, datos = buscar_registro(consulta)
    if datos is None:
        print(f"  Error controlado: '{consulta}' no existe en el mapa de registros del MPU6050.")
        print("  Direcciones válidas:", ", ".join(registro_mpu))
    else:
        mostrar_registro(direccion, datos)
else:
    print("\nSe alcanzó el límite de consultas permitidas.")
