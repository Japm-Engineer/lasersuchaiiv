from smbus2 import SMBus, i2c_msg

# Configuración idéntica al ESP32
DIRECCION_ESP32 = 0x25
TAMANO_BUFFER = 128  # 256 bytes fijos
BUS_I2C = 1

bus = SMBus(BUS_I2C)

try:
    # Solicitamos la ráfaga exacta de 256 bytes
    msg_leer = i2c_msg.read(DIRECCION_ESP32, TAMANO_BUFFER)
    bus.i2c_rdwr(msg_leer)
    
    # Convertimos a un objeto de bytes nativo de Python
    buffer_crudo = bytes(list(msg_leer))
    
    # SEPARACIÓN MÁGICA: Cortamos en el primer byte 0x00 para eliminar el relleno
    datos_utiles = buffer_crudo.split(b'\x00')[0]
    
    # Decodificamos solo lo que realmente nos interesa
    texto_final = datos_utiles.decode('utf-8', errors='ignore')
    
    # print(f"--- Nueva lectura ({len(buffer_crudo)} bytes recibidos) ---")
    print(texto_final)
    # print("Bytes de relleno ignorados:", TAMANO_BUFFER - len(datos_utiles))

except OSError as error:
    print("Fallo en la recepción del buffer estático:", error)

finally:
    bus.close()