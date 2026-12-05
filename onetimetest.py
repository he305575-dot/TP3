import time
from machine import ADC, I2C, Pin
import stepmotor
from myservo import Servo
import ssd1306

# 1. Broches
IN1, IN2, IN3, IN4 = 6, 7, 8, 4
BP_SET_ZERO = 2
BP_GO_ZERO = 3
JOY_X = 26
JOY_Y = 27
SERVO_PIN = 28
SDA_PIN, SCL_PIN = 0, 1

# 2. Initialisation
stepper_motor = stepmotor.FullStepMotor.frompins(IN1, IN2, IN3, IN4)
stepper_motor.stepms = 3

bp_set_zero = Pin(BP_SET_ZERO, Pin.IN, Pin.PULL_UP)
bp_go_zero = Pin(BP_GO_ZERO, Pin.IN, Pin.PULL_UP)

adc_x = ADC(Pin(JOY_X))
adc_y = ADC(Pin(JOY_Y))

servo = Servo(SERVO_PIN)

i2c = I2C(0, sda=Pin(SDA_PIN), scl=Pin(SCL_PIN), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

while True:
    # Joystick -> angle du servomoteur (0 à 180°)
    val_joy = adc_x.read_u16()
    angle = val_joy / 65535 * 180
    servo.ServoAngle(angle)

    # Bouton GP2 : définir la position actuelle comme 0
    if bp_set_zero.value() == 0:
        stepper_motor.reset()
        time.sleep_ms(150)

    # Bouton GP3 : retourner à la position 0
    if bp_go_zero.value() == 0:
        stepper_motor.step_until(0)
        time.sleep_ms(150)

    # Affichage OLED
    oled.fill(0)
    oled.text("Servo: {:.0f} deg".format(angle), 0, 0)
    oled.text("Step: {}".format(stepper_motor.pos), 0, 16)
    oled.show()

    time.sleep_ms(50)
    
