import os
import sys
from PySide6 import QtCore
from PySide6 import QtWidgets, QtCore
from PySide6.QtCore import QRunnable, Signal, QObject
from PySide6.QtUiTools import loadUiType
from PySide6.QtStateMachine import QState, QStateMachine
import PySide6.QtGui as QtGui
import logging
from PySide6.QtCore import QEvent
import serial
import yaml
from time import sleep
import json
from enum import Enum
import re
import zmq

class State(Enum):
    INIT = 1
    MOVING = 2
    WAITING = 3
    CALIBRATING = 4


class serialCom:
    """
    This class is responsible for handling serial communication.
    It provides methods to establish a connection, send and receive data.
    """

    def __init__(self, port, baudrate):
        self.port = port
        self.baudrate = baudrate
        self.connected = False
        try:
            self.ser = serial.Serial(port, baudrate, write_timeout=1, timeout=1)
            self.connected = True
        except:
            self.connected = False

    def send(self, msg):
        try:
            self.ser.reset_output_buffer()
            self.ser.write(msg.encode())
        except:
            self.connected = False

    def read(self):
        # flush the buffer
        try:
            self.ser.reset_input_buffer()
            self.ser.readline()
            return_read_value = self.ser.readline().decode()
        except:
            self.connected = False
            return_read_value = "-1"
        return return_read_value

    def reconnect(self):
        try:
            self.ser = serial.Serial(self.port, self.baudrate)
            self.connected = True
        except:
            self.connected = False

    def close(self):
        try:
            self.ser.close()
        except:
            pass


class serial_port_reader_signals(QtCore.QObject):
    position_state_data_signal = Signal(dict)
    state_changed_signal = Signal(tuple)


class serial_port_reader(QRunnable):
    def __init__(self, serial_com):
        super().__init__()
        self.ser = serial_com
        self.running = True
        self.position = -1
        self.state = State.INIT.value
        self.previous_state = State.INIT.value
        self.signals = serial_port_reader_signals()

    def run(self):
        while self.running:
            if self.ser.connected:
                self.read_position_and_state()
                sleep(0.001)
            else:
                sleep(1)

    def read_position_and_state(self):
        if self.ser.connected:
            # send the command to read the position
            position_state = self.ser.read()
            try:
                # use regular expression to extract json string from position_state
                # update the position and state variables
                pattern = r"\{.*\}"
                match = re.search(pattern, position_state)
                # initialize a dictionary to store the position and state
                data = {}

                data["position"] = json.loads(match.group())["position"]
                data["state"] = json.loads(match.group())["state"]
                self.signals.position_state_data_signal.emit(data)

                # print(data['position'])
                self.state = data["state"]
                if self.state != self.previous_state:
                    self.signals.state_changed_signal.emit((self.previous_state, self.state))

                self.previous_state = self.state

            except:
                pass
                # self.signals.position_state_data_signal.emit("-1")
        else:
            pass
            # self.signals.position_state_data_signal.emit("-1")

    def stop(self):
        self.running = False


class ScriptListModel(QtCore.QAbstractListModel):
    def __init__(self, scripts_names=None, parent=None):
        super().__init__(parent)
        self._data = scripts_names or []

    def data(self, index, role):
        if role == QtCore.Qt.ItemDataRole.DisplayRole:
            row = index.row()
            # key = list(self._data.keys())[row]
            # value = list(self._data.values())[row]
            value = self._data[row]
            return f"{value}"
        if role == QtCore.Qt.ItemDataRole.TextAlignmentRole:
            return QtCore.Qt.AlignmentFlag.AlignCenter

    def rowCount(self, index):
        return len(self._data)


class ScriptModelTable(QtCore.QAbstractTableModel):
    def __init__(self, script=None, parent=None):
        super().__init__(parent)
        self._data = script
        self._headers = ["Position", "Time (s)"]

    def data(self, index, role):
        if role == QtCore.Qt.ItemDataRole.DisplayRole:
            return f"{self._data[index.row()][index.column()]}"
        # align text in the center
        if role == QtCore.Qt.ItemDataRole.TextAlignmentRole:
            return QtCore.Qt.AlignmentFlag.AlignCenter

    def headerData(self, section, orientation, role):
        if (
            role == QtCore.Qt.ItemDataRole.DisplayRole
            and orientation == QtCore.Qt.Orientation.Horizontal
        ):
            return self._headers[section]
        return super().headerData(section, orientation, role)

    def rowCount(self, index):
        return len(self._data)

    def columnCount(self, index):
        return len(self._data[0])


# build a statemachine with three states for the script
# 1. STOPPED
# 2. RUNNING
# 3. PAUSED
# the script is running when the state is RUNNING
# the script is paused when the state is PAUSED
# the script is stopped when the state is STOPPED
#

class StoppedState(QState):
    def onEntry(self, event: QEvent) -> None:
        print("entered stopped state")
        window.script_step_elapsed_timer.invalidate()
        window.current_script_step_index = 0
        window.ListScriptView.setEnabled(True)
        window.TimeLeftLbl.setText("00:00:00")
        # stop LED sync
        window.ser.send('0')
        # stop movie recording in streamPIX
        window.ControlRecordingInStreamPIX(start = 0, streampixProgramName= "StreamPix 9")

        # send stop message to pyphotometry
        window.send_message_to_pyphotometry("stop") 
        try:
           window.logger.info("script " + window.currentScriptName + " stopped")
        except:
            pass
        return super().onEntry(event)

    def onExit(self, event: QEvent) -> None:
        print("exited stopped state")
        # start LED sync
        window.ser.send('1')
        return super().onExit(event)


class InitState(QState):
    def onEntry(self, event: QEvent) -> None:
        print("entered Init state")
        script_number_of_steps = len(window.script)
        if window.current_script_step_index < script_number_of_steps:
            window.ListScriptView.setEnabled(False)
            #window.script_step_elapsed_timer.start()
            window.script_step_elapsed_timer.invalidate()
            position = window.script[window.current_script_step_index][0]
            window.ManualPositionDial.setValue(position)
            # move to the state in which we wait for the move to position reach its position
            window.scriptSM.wait_for_stage()
            window.ScriptTableView.selectRow(window.current_script_step_index)
        else:
            window.current_script_step_index = 0  # return the script to the first step
            window.script_step_elapsed_timer.invalidate()
            if window.isRepeat:
                window.scriptSM.init()
            else:
                window.scriptSM.stop()

        return super().onEntry(event)

    def onExit(self, event: QEvent) -> None:
        print("exited init state")

        return super().onExit(event)


class wait_for_stage_to_reach_position_state(QState):
    def onEntry(self, event: QEvent) -> None:
        if window.ManualPositionDial.value() == window.position:
            window.scriptSM.stage_reached_position()
            window.script_step_elapsed_timer.start()
            window.logger.info("entered position " + str(window.position))
            if window.position == window.pos["TOP"]:
                ser.send('t') # the 't' to arduino, and arduino in turn will signal through pin 11 the 3 pulses relevant to top
                ser.send('o') ##added by Ido
            elif window.position == window.pos["BOTTOM"]:
                ser.send('b')
                ser.send('o') ##added by Ido
            elif window.position == window.pos["INSERT_MOUSE"]:
                ser.send('h')
        # print("entered waiting for step to finish")
        print("entered waiting for stage to reach position")
        return super().onEntry(event)

    def onExit(self, event: QEvent) -> None:
        print("exited waiting for stage to reach position")
        return super().onExit(event)


class wait_for_step_to_finishState(QState):
    def onEntry(self, event: QEvent) -> None:
        elapsed_step_time = window.script[window.current_script_step_index][1]
        if window.script_step_elapsed_timer.hasExpired(elapsed_step_time * 1000):
            print("timer has elapsed")
            window.logger.info("left position " + str(window.position))
            window.current_script_step_index = window.current_script_step_index + 1
            window.scriptSM.init()
        return super().onEntry(event)

    def onExit(self, event: QEvent) -> None:
        # print("waiting for step to finish exited")
        return super().onExit(event)



class Script(QObject):
    # Define signals
    initSignal = Signal()
    startSignal = Signal()
    stopSignal = Signal()
    wait_for_stage_to_reach_position_stateSignal = Signal()
    wait_for_stage_to_reach_position_state_trigger_Signal = Signal()
    stage_reached_position_Signal = Signal()
    wait_for_step_to_finish_trigger_Signal = Signal()

    def __init__(self):
        super().__init__()

        # Create the state machine
        self.machine = QStateMachine()

        # Create states
        self.stopped_state = StoppedState(self.machine)
        self.running_state = QState(self.machine)
        self.init_state = InitState(self.running_state)
        self.wait_for_stage_to_reach_position_state = wait_for_stage_to_reach_position_state(self.running_state)
        self.wait_for_step_to_finish_state = wait_for_step_to_finishState(self.running_state)

        self.stopped_state.setObjectName("Script is STOPPED")
        self.running_state.setObjectName("Script is RUNNING")
        self.wait_for_step_to_finish_state.setObjectName("Waiting for step to finish")
        self.wait_for_stage_to_reach_position_state.setObjectName("waiting for stage to reach position")
        self.init_state.setObjectName("init state")
        
        # Add transitions. These transitions will be triggered by the corresponding signals.
        self.stopped_state.addTransition(self.startSignal, self.running_state)
        self.running_state.addTransition(self.stopSignal, self.stopped_state)
        self.init_state.addTransition(self.wait_for_stage_to_reach_position_stateSignal, self.wait_for_stage_to_reach_position_state)
        self.init_state.addTransition(self.initSignal, self.init_state)
        self.wait_for_stage_to_reach_position_state.addTransition(self.wait_for_stage_to_reach_position_state_trigger_Signal, self.wait_for_stage_to_reach_position_state)
        self.wait_for_stage_to_reach_position_state.addTransition(self.stage_reached_position_Signal, self.wait_for_step_to_finish_state)
        self.wait_for_step_to_finish_state.addTransition(self.wait_for_step_to_finish_trigger_Signal, self.wait_for_step_to_finish_state)
        self.wait_for_step_to_finish_state.addTransition(self.initSignal, self.init_state)

        # Set the initial state and start the state machine
        self.running_state.setInitialState(self.init_state)
        self.machine.setInitialState(self.stopped_state)
        self.machine.start()

    # Methods to emit signals
    def init(self):
        self.initSignal.emit()

    def start(self):
        self.startSignal.emit()

    def stop(self):
        self.stopSignal.emit()

    def wait_for_stage(self):
        self.wait_for_stage_to_reach_position_stateSignal.emit()

    def wait_for_stage_to_reach_position_state_trigger(self):
        self.wait_for_stage_to_reach_position_state_trigger_Signal.emit()
    
    def stage_reached_position(self):
        self.stage_reached_position_Signal.emit()

    def wait_for_step_to_finish_trigger(self):
        self.wait_for_step_to_finish_trigger_Signal.emit()


basedir = os.path.abspath(os.path.dirname(__file__))
print(basedir)
Ui_MyForm, QtBaseClass = loadUiType(os.path.join(basedir, "main.ui"))

# create a handler to flush the log file
class FlushFileHandler(logging.FileHandler):
    def __init__(self, filename, mode="a", encoding=None, delay=0):
        super().__init__(filename, mode, encoding, delay)

    def emit(self, record):
        super().emit(record)
        self.flush()

class MainWindow(QtBaseClass, Ui_MyForm):
    def __init__(self, serial_com, pos, scripts, pulse, parent=None):
        super().__init__()
        self.pulse = pulse
        self.ser = serial_com
        self.pos = pos  # default positions set in config.yaml
        self.scripts = scripts  # from scripts.json file
        self.scripts_list = list(list(i.keys())[0] for i in self.scripts["scripts"])
        self.script = list(self.scripts["scripts"][0].values())[0]
        self.currentScriptName = self.scripts_list[0]
        self.modelScript = ScriptModelTable(self.script)
        self.selected_index = 0  # selected script index
        self.requested_position = 0  # requested position from the stage controller
        self.current_script_step_index = 0  # current step index in the script
        self.scriptSM = Script()
        self.isRepeat = False
        self.logger = logging.getLogger()
        self.handler = FlushFileHandler(filename="log.txt", mode="a")
        self.formatter = logging.Formatter("%(asctime)s %(message)s")
        self.handler.setFormatter(self.formatter)
        self.logger.addHandler(self.handler)
        self.stream_handler = logging.StreamHandler()
        self.stream_handler.setFormatter(self.formatter)
        self.logger.addHandler(self.stream_handler)
        self.logger.setLevel(logging.DEBUG)
        self.setupUi(self)

        # initialize ListScriptView with the list of scripts
        # create
        self.scripts_list_model = ScriptListModel(self.scripts_list)
        self.ListScriptView.setModel(self.scripts_list_model)
        # set header in using self.modelScript

        # connect LED pulse duration spinbox to the LED pulse duration function
        self.led_pulse_duration_ms.valueChanged.connect(self.on_led_pulse_duration_ms_clicked)

        self.motor_speed.valueChanged.connect(self.on_motor_speed_clicked)

        # connect LED wait time duration spinbox to LED wait time duration function
        self.wait_LED_pulse_seconds.valueChanged.connect(self.on_wait_LED_pulse_seconds_clicked)
        
        # connect to start script button
        self.StartButton.clicked.connect(self.onStartButton_clicked)
        self.StopButton.clicked.connect(self.onStopButton_clicked)
        # self.PauseButton.clicked.connect(self.scriptSM.pause)
        self.RepeatCheckBox.stateChanged.connect(self.update_checkBox_state)
        # self.modelScript.setHorizontalHeaderLabels(['Position', 'Time (s)'])
        # center text in table
        self.ScriptTableView.setModel(self.modelScript)
        self.ScriptTableView.horizontalHeader().setSectionResizeMode(
            QtWidgets.QHeaderView.ResizeMode.Stretch
        )
        self.ListScriptView.clicked.connect(self.onListScriptView_clicked)

        self.MoveToTOPBtn.clicked.connect(self.on_MoveToTOPBtn_clicked)
        self.MoveToBOTTOMBtn.clicked.connect(self.on_MoveToBOTTOMBtn_clicked)
        self.MoveToINSERT_MOUSEBtn.clicked.connect(
            self.on_MoveToINSERT_MOUSEBtn_clicked
        )

        # connect the dial to the LCD display
        self.ManualPositionDial.valueChanged.connect(self.RequestPositionLCD.display)
        self.ManualPositionDial.sliderMoved.connect(self.RequestPositionLCD.display)
        self.ManualPositionDial.valueChanged.connect(self.OnDialChange)
        self.JogUpBtn.clicked.connect(self.onJOGupBtn_clicked)
        self.JogDownBtn.clicked.connect(self.onJOGdownBtn_clicked)

        # connect to stop button
        self.StopBtn.clicked.connect(self.onStopBtn_clicked)

        # connect the calibrate button
        self.CalibrateBtn.clicked.connect(self.onCalibrateBtn_clicked)

        # turn on a timer to check periodically, every 100ms if the serial port is working properly
        self.check_serial_timer = QtCore.QTimer()
        self.check_serial_timer.timeout.connect(self.check_serial)
        self.check_serial_timer.start(100)

        # turn on a timer to update the state and the time left @ current step in script
        self.update_UI_state_time_timer = QtCore.QTimer()
        self.update_UI_state_time_timer.timeout.connect(self.update_UI_state_time)
        self.update_UI_state_time_timer.start(100)

        # initialize the script step elapsed timer
        self.script_step_elapsed_timer = QtCore.QElapsedTimer()

        # connect the red cross close button to the closeEvent function
        app.aboutToQuit.connect(self.closeEvent)

        # create a threadpool and a serial port reader object
        self.threadpool = QtCore.QThreadPool()
        self.serial_port_reader = serial_port_reader(self.ser)
        self.threadpool.start(self.serial_port_reader)

        # connect the signal from the serial port reader to the function that updates the position label
        self.serial_port_reader.signals.position_state_data_signal.connect(
            self.handle_data
        )
        self.serial_port_reader.signals.state_changed_signal.connect(self.onStateChange)

        # create a zeromq client to send a message to zeromq server running in pyphotometry
        self.context = zmq.Context()
        self.socket = self.context.socket(zmq.REQ)
        self.socket.setsockopt(zmq.SNDTIMEO, 100)
        self.socket.setsockopt(zmq.RCVTIMEO, 100)
        self.socket.connect("tcp://127.0.0.1:5557")
        self.show()
 
    def ControlRecordingInStreamPIX(self, start, streampixProgramName):
        if start == 1:
            print("SendRM \"" + streampixProgramName + "\" \"STREAMPIX_MESSAGE_START_RECORDING\" ")
            os.system(
                "SendRM \"" + streampixProgramName + "\" \"STREAMPIX_MESSAGE_START_RECORDING\" ")
        elif start == 0:
            print("SendRM \"" + streampixProgramName + "\" \"STREAMPIX_MESSAGE_STOP_RECORDING\" ")
            os.system(
                "SendRM \"" + streampixProgramName + "\" \"STREAMPIX_MESSAGE_STOP_RECORDING\" ")

    def send_message_to_pyphotometry(self, message):
        self.socket.send_string(message)
        # reply = self.socket.recv_string()         # Wait for reply

        events_polling = self.socket.poll(timeout=100, flags=zmq.POLLIN)
        print(events_polling)
        if  events_polling != 0:
            message = self.socket.recv_string()
            print(message)
        '''
        except zmq.error.ZMQError:
            self.socket.close()
            self.context.destroy()
            self.context = zmq.Context()
            self.socket = self.context.socket(zmq.REQ)
            self.socket.setsockopt(zmq.SNDTIMEO, 100)
            self.socket.setsockopt(zmq.RCVTIMEO, 100)
            print("recreated context and socket")
        '''   

    def on_led_pulse_duration_ms_clicked(self, value):
        self.ser.send('p' + str(value) + '\n')

    def on_motor_speed_clicked(self, value):
        self.ser.send('v' + str(value) + '\n')

    def on_wait_LED_pulse_seconds_clicked(self, value):
        self.ser.send('w' + str(value*1000) + '\n')

    def onStartButton_clicked(self):
        #logging.basicConfig(filename="log.txt", format="%(asctime)s %(message)s", filemode="a")
        self.logger.info("script " + window.currentScriptName + " started")
        self.scriptSM.start()
        self.ControlRecordingInStreamPIX(start = 1, streampixProgramName= "StreamPix 9")
        self.send_message_to_pyphotometry("start")


    def onStopButton_clicked(self):
        self.scriptSM.stop()

    def update_checkBox_state(self, state):
        if state == 2:
            self.isRepeat = True
        else:
            self.isRepeat = False
        print(self.isRepeat)

    def handle_data(self, data):
        self.position = data["position"]
        self.state = data["state"]

        state_text = {
            State.INIT.value: "INIT",
            State.MOVING.value: "MOVING",
            State.WAITING.value: "WAITING",
            State.CALIBRATING.value: "CALIBRATING",
        }.get(self.state, "UNKNOWN")
        self.stateLbl.setText(state_text)
        self.CurrentPositionLCD.display(self.position)
        self.verticalSlider.setValue(self.position)
        self.scriptSM.wait_for_stage_to_reach_position_state_trigger() # emit the signal to trigger the state machine to check if the stage has reached the position

    def convert_ms(self, ms):
        # Convert milliseconds to seconds
        seconds = ms / 1000
        # Get hours and remaining seconds
        hours, seconds = divmod(seconds, 3600)
        # Get minutes and remaining seconds
        minutes, seconds = divmod(seconds, 60)
        # Return as formatted string
        return "%02d:%02d:%02d" % (hours, minutes, seconds)

    def update_UI_state_time(self):
        active_state_names = [
            state.objectName() for state in self.scriptSM.machine.configuration()
        ]
        self.StateMachineStatusLbl.setText(active_state_names[0])
        self.scriptSM.wait_for_step_to_finish_trigger()  # this exits and reenters the waiting for step to finish state
        elapsed_step_time = self.script[window.current_script_step_index][1]
        if self.script_step_elapsed_timer.isValid():
            remaining_time = int(
                elapsed_step_time * 1000 - self.script_step_elapsed_timer.elapsed()
            )
            # print(self.convert_ms(remaining_time))
            self.StateMachineStatusLbl.setText(
                active_state_names[0] + " " + self.convert_ms(remaining_time)
            )
            self.TimeLeftLbl.setText(self.convert_ms(remaining_time))

    def onListScriptView_clicked(self, index):
        self.script = list(self.scripts["scripts"][index.row()].values())[0]
        self.modelScript = ScriptModelTable(self.script)
        self.ScriptTableView.setModel(self.modelScript)
        self.selected_index = index.row()
        self.currentScriptName = self.scripts_list[self.selected_index]
        print(self.selected_index)

    def onStateChange(self, states):
        self.previous_state = states[0]
        self.state = states[1]
        if self.state == State.CALIBRATING.value:
            # disable the jog buttons
            self.JogUpBtn.setEnabled(False)
            self.JogDownBtn.setEnabled(False)
            # disable the manual position dial
            self.ManualPositionDial.setEnabled(False)
            # disable the move to buttons
            self.MoveToTOPBtn.setEnabled(False)
            self.MoveToBOTTOMBtn.setEnabled(False)
            self.MoveToINSERT_MOUSEBtn.setEnabled(False)
            # disable the calibrate button
            self.CalibrateBtn.setEnabled(False)
            # disable the stop button
            self.StopBtn.setEnabled(False)
            self.StartButton.setEnabled(False)
        else:
            # enable the jog buttons
            self.JogUpBtn.setEnabled(True)
            self.JogDownBtn.setEnabled(True)
            # enable the manual position dial
            self.ManualPositionDial.setEnabled(True)
            # enable the move to buttons
            self.MoveToTOPBtn.setEnabled(True)
            self.MoveToBOTTOMBtn.setEnabled(True)
            self.MoveToINSERT_MOUSEBtn.setEnabled(True)
            # enable the calibrate button
            self.CalibrateBtn.setEnabled(True)
            # enable the stop button
            self.StopBtn.setEnabled(True)
            self.StartButton.setEnabled(True)
            if self.previous_state == State.CALIBRATING.value:
                self.ManualPositionDial.setValue(self.pos["BOTTOM"])
                self.led_pulse_duration_ms.setValue(self.pulse["LED_PULSE_DURATION_MS"])
                self.led_pulse_duration_ms.valueChanged.emit(self.pulse["LED_PULSE_DURATION_MS"])
                self.wait_LED_pulse_seconds.setValue(self.pulse["WAIT_LED_PULSE_SECONDS"])
                self.wait_LED_pulse_seconds.valueChanged.emit(self.pulse["WAIT_LED_PULSE_SECONDS"])

            
    def onCalibrateBtn_clicked(self):
        self.scriptSM.stop()
        self.ser.send("c")
        print("calibrate button clicked")

    def onStopBtn_clicked(self):
        self.scriptSM.stop()
        self.ser.send("s")
        self.requested_position = self.CurrentPositionLCD.value()
        self.ManualPositionDial.setValue(int(self.requested_position))
        print("stop button clicked")

    def OnDialChange(self):
        self.requested_position = self.ManualPositionDial.value()
        move_stage(self.ser, self.requested_position)
        print(format("moving to %d" % self.ManualPositionDial.value()))

    def onJOGupBtn_clicked(self):
        self.requested_position = self.requested_position + self.pos["JOG_HIGH"]
        self.ManualPositionDial.setValue(self.requested_position)

    def onJOGdownBtn_clicked(self):
        self.requested_position = self.requested_position - self.pos["JOG_LOW"]
        self.ManualPositionDial.setValue(self.requested_position)

    def check_serial(self):
        if self.ser.connected:
            # print serial com port and baudrate using the ser object
            msg = (
                f"Serial port {self.ser.port} connected, baudrate: {self.ser.baudrate}"
            )
            self.statusbar.showMessage(msg)
            self.statusbar.setStyleSheet("background-color: lightgrey; color: black")
        else:
            self.scriptSM.stop()  # stop the script when the serial port is not connected
            msg = f"Serial port {self.ser.port} is not connected"
            self.statusbar.showMessage(msg)
            self.statusbar.setStyleSheet("background-color: red; color: black")
            # try to reconnect
            self.ser.reconnect()

    # run code on exit
    def closeEvent(self, event):
        print("closing")
        self.serial_port_reader.stop()
        self.ser.close()
        self.check_serial_timer.stop()
        event.accept()

    def on_MoveToTOPBtn_clicked(self):
        self.requested_position = self.pos["TOP"]
        self.ManualPositionDial.setValue(self.requested_position)
        print(format("moving to TOP %d" % self.pos["TOP"]))

    def on_MoveToBOTTOMBtn_clicked(self):
        self.requested_position = self.pos["BOTTOM"]
        self.ManualPositionDial.setValue(self.requested_position)
        print(format("moving to BOTTOM %d" % self.pos["BOTTOM"]))

    def on_MoveToINSERT_MOUSEBtn_clicked(self):
        self.requested_position = self.pos["INSERT_MOUSE"]
        self.ManualPositionDial.setValue(self.requested_position)
        print(format("moving to INSERT_MOUSE %d" % self.pos["INSERT_MOUSE"]))


def move_stage(ser, pos):
    ser.send("m" + str(pos) + "\n")
    # while (json.loads(ser.read())['state'] == State.MOVING.value):
    #    sleep(0.1)
    #    print('waiting for the move to finish')
    # print(ser.read())


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)

    # read from yaml file the com port and baudrate
    basedir = os.path.abspath(os.path.dirname(__file__))
    print(basedir)
    with open(os.path.join(basedir, "config.yaml")) as f:
        data = yaml.load(f, Loader=yaml.FullLoader)
        port = data["port"]
        baudrate = data["baudrate"]
        POS = {}
        POS["TOP"] = data["TOP"]
        POS["BOTTOM"] = data["BOTTOM"]
        POS["INSERT_MOUSE"] = data["INSERT_MOUSE"]
        POS["JOG_HIGH"] = data["JOG_HIGH"]
        POS["JOG_LOW"] = data["JOG_LOW"]
        pulse = {}
        pulse["LED_PULSE_DURATION_MS"] = data["PULSE_DURATION_MS"]
        pulse["WAIT_LED_PULSE_SECONDS"] = data["PULSE_WAIT_TIME_S"]

    with open(os.path.join(basedir, "scripts.json")) as f:
        scripts = json.load(f)

    ser = serialCom(port, baudrate)
    window = MainWindow(ser, POS, scripts, pulse)
    
    # set the window icon
    window.setWindowIcon(QtGui.QIcon(os.path.join(basedir, "stage_icon.ico")))
    app.exec()
