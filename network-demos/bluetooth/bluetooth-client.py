import serial
from time import sleep

try:
    ser = serial.Serial('/dev/rfcomm0', 9600)
    if not ser.is_open:
        ser.open()
    print("Serial port opened.")
except serial.SerialException as e:
    print(f"Error opening serial port: {e}")
    exit(1)

try:
    while True:
        
        line = ser.readline().decode('utf-8').rstrip()
        if (line == "LED ON"):
            print("LED ON command received")
        elif (line == "LED OFF"):
            print("LED OFF command received")
        else:
            print(line + " command not recognized")
        # Send Feedback to the sender
        ser.write(b'Rec:'+ line.encode('utf-8') + b'\r\n')
        ser.flush()
        sleep(0.5)
except serial.SerialException as e:
    print(f"Serial error: {e}")
finally:
    ser.close()
    print("Serial port closed.")