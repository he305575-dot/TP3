import time
from machine import ADC, I2C, Pin
import stepmotor
from servo import Servo

IN1, IN2, IN3, IN4 = 6, 7, 8, 4
BP_SET_ZERO = 2
BP_GO_ZERO = 3
JOY_X = 26
JOY_Y = 27
SERVO_PIN = 28  # Remplacer par le bon GP du servo
SDA_PIN, SCL_PIN = 0, 1

stepper_motor = stepmotor.HalfStepMotor.frompins(IN1, IN2, IN3, IN4)
bp_set_zero = Pin(BP_SET_ZERO, Pin.IN, Pin.PULL_UP)
bp_go_zero = Pin(BP_GO_ZERO, Pin.IN, Pin.PULL_UP)
adc_x = ADC(Pin(JOY_X))
adc_y = ADC(Pin(JOY_Y))
servo = Servo(SERVO_PIN)

oled = None
try:
    import ssd1306
    i2c = I2C(0, sda=Pin(SDA_PIN), scl=Pin(SCL_PIN), freq=400000)
    print("I2C scan:", [hex(x) for x in i2c.scan()])
    oled = ssd1306.SSD1306_I2C(128, 64, i2c)
except Exception as e:
    print("Erreur OLED:", e)

# Séquence initiale du moteur pas à pas
stepper_motor.step_until(50)
stepper_motor.step(-200)
stepper_motor.reset()
stepper_motor.step_degrees(90)
stepper_motor.step_until_angle(0)
print("Position actuelle :", stepper_motor._pos)

while True:
    val_joy = adc_x.read_u16()
    angle = val_joy / 65535 * 180
    servo.ServoAngle(angle)

    if bp_set_zero.value() == 0:
        stepper_motor.reset()
        print("Reset -> pos 0")
        time.sleep_ms(150)

    if bp_go_zero.value() == 0:
        print("Retour vers 0...")
        stepper_motor.step_until(0)
        time.sleep_ms(150)

    if oled is not None:
        oled.fill(0)
        oled.text("Servo: {:.0f} deg".format(angle), 0, 0)
        oled.text("Step: {}".format(stepper_motor.pos), 0, 16)
        oled.show()

    time.sleep_ms(50)
