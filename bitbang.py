# import ftd2xx
# import ftdi
from pyftdi.ftdi import Ftdi


import time

# Open the first connected FTDI device
# dev = ftd2xx.open(0)
Ftdi.show_devices()

# device = ftd.open(0)
# print(device.getDeviceInfo())
# device.close()

# Set Asynchronous Bit-Bang mode (mask 0xFF = all pins output, mode 0x01 = Async Bit-Bang)
# dev.setBitMode(0xFF, 0x01)

# dev.write(b'\x01')  # Turn ON Relay 1 (Pin D0)
# time.sleep(1)
# dev.write(b'\x02')  # Turn ON Relay 2 (Pin D1), Relay 1 OFF
# time.sleep(1)
# dev.write(b'\x03')  # Turn ON Both Relays
# time.sleep(1)
# dev.write(b'\x00')  # Turn OFF Both Relays

# dev.close()
