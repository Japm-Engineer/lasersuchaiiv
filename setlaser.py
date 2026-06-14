from smbus2 import SMBus, i2c_msg
import struct
import argparse

arg = argparse.ArgumentParser(description="Enviar un comando y un valor al ESP32 a través de I2C")
arg.add_argument("-c", "--command", type=int, help="Numero de comando (0-255)", default=0)
arg.add_argument("-v", "--value", type=float, help="Valor de punto flotante a enviar", default=0.0)

bus = SMBus(1)
cmd = arg.parse_args().command
value = arg.parse_args().value
payload = [cmd] + list(struct.pack('<f', value))
msg = i2c_msg.write(0x25, payload)
bus.i2c_rdwr(msg)

bus.close()
