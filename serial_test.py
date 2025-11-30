import serial

ser = serial.Serial('/dev/ttyACM0', 9600, timeout=1)
ser.reset_input_buffer()
ser.write(b'L10\n')

while True:
    command = input('>> ')
    ser.write(command.encode())
