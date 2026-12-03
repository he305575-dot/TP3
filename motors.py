from machine import Pin, I2C, ADC
import stepmotor
import time
from servo import Servo

# Définit les broches utilisées par le moteur
# Remplacez par les GP de Motor 1, 2, 3 et TRIG
# (voir la doc de la carte de développement)
IN1 = 6
IN2 = 7
IN3 = 8
IN4 = 4

# Initialise le moteur en mode pas complet
#stepper_motor = stepmotor.FullStepMotor.frompins(IN1, IN2, IN3, IN4)
stepper_motor = stepmotor.HalfStepMotor.frompins(IN1, IN2, IN3, IN4)

# Rejoindre le pas n°50
stepper_motor.step_until(50)
# Reculer de 200 pas
stepper_motor.step(-200)
# La position actuelle devient la position 0
stepper_motor.reset()
# Avancer de 90°
stepper_motor.step_degrees(90)
# Rejoindre l'angle 0° (origine fixée par reset())
stepper_motor.step_until_angle(0)


print("Position actuelle :", stepper_motor._pos)

