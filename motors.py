from machine import Pin, ADC, I2C
from time import sleep

from servo import Servo
import stepmotor
from ssd1306 import SSD1306_I2C


# =========================
# OLED
# =========================
i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)
oled = SSD1306_I2C(128, 64, i2c)

# =========================
# Boutons
# =========================
bp_set_zero = Pin(2, Pin.IN, Pin.PULL_DOWN)
bp_return_zero = Pin(3, Pin.IN, Pin.PULL_DOWN)

# =========================
# Joystick
# =========================
vx = ADC(26)      # VX ---> Servo
vy = ADC(27)      # VY ---> Stepper

# =========================
# Servo
# =========================
servo = Servo(28)

# =========================
# Stepper 28BYJ-48
# =========================
stepper = stepmotor.FullStepMotor.frompins(
    6,   # IN1
    7,   # IN2
    8,   # IN3
    4    # IN4
)

# =========================
# Variables
# =========================
step_position = 0 #variable pour mémoriser la position du stepper
dead_zone = 5000 # Zone morte pour le joystick 

while True:

    # ==================================
    # SERVO (Joystick VX)
    # ==================================
    x = vx.read_u16()

    angle = int((x * 180) / 65535)

    try:
        servo.move(angle)
    except:
        pass

    # ==================================
    # STEPPER (Joystick Y)
    # ==================================
    y = vy.read_u16()

    middle = 32768

    if y > middle + dead_zone:

        stepper.step(2)
        step_position += 2

    elif y < middle - dead_zone:

        stepper.step(-2)
        step_position -= 2

    # ==================================
    # BP1 : SET ZERO
    # ==================================
    if bp_set_zero.value() == 1:

        step_position = 0

        try:
            stepper.reset()
        except:
            pass

        sleep(0.3)

    # ==================================
    # BP2 : RETURN ZERO
    # ==================================
    if bp_return_zero.value() == 1:

        if step_position != 0:

            stepper.step(-step_position)
            step_position = 0

        sleep(0.3)

    # ==================================
    # OLED
    # ==================================
    oled.fill(0)

    oled.text("Servo:", 0, 0)
    oled.text(str(angle), 70, 0)

    oled.text("Stepper:", 0, 20)
    oled.text(str(step_position), 70, 20)

    oled.text("SET=GP2", 0, 44)
    oled.text("RET=GP3", 0, 54)

    oled.show()

    sleep(0.02)

