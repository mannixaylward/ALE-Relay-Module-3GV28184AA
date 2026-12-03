import serial
import time

# Replace 'COM3' with your assigned port from Device Manager
ser = serial.Serial('/dev/ttyUSB0', baudrate=9600)

# Toggle Relay 1 (DTR)
ser.dtr = True
time.sleep(1)
ser.dtr = False

# Toggle Relay 2 (RTS)
ser.rts = True
time.sleep(1)
ser.rts = False

ser.close()
