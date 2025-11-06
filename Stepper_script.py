
import serial
from time import sleep
import json
from enum import Enum

class serialCom:

    def __init__(self, port, baudrate):
        self.port = port
        self.baudrate = baudrate
        self.ser = serial.Serial(port, baudrate)

    def send(self, msg):
        self.ser.write(msg.encode())

    def read(self):
        #flush the buffer
        self.ser.reset_input_buffer()
        self.ser.readline()
        return self.ser.readline().decode()
    
    def close(self):
        self.ser.close()

class State(Enum):
    INIT = 1
    MOVING = 2
    WAITING = 3
    CALIBRATING = 4

def move_stage(ser, pos):
    ser.send('m'+str(pos))
    while (json.loads(ser.read())['state'] == State.MOVING.value):
        sleep(0.1)
        print('waiting for the move to finish')
    print(ser.read())

if __name__ == "__main__":
    
    ser = serialCom('COM3', 115200)
    sleep(1)
    while (json.loads(ser.read())['state'] == State.CALIBRATING.value):
        sleep(0.1)
        print('waiting for the move to finish')

    for i in range(1):
        move_stage(ser,0)
        sleep(600)

    ser.close()