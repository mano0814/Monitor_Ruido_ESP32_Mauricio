from machine import Pin, ADC, PWM
import math
import time


class ControladorHardware:
    def __init__(self, pin_mic=34, pin_verde=13, pin_amarillo=12, pin_rojo=14, pin_buzzer=27):
        self.mic = ADC(Pin(pin_mic))
        self.mic.atten(ADC.ATTN_11DB)

        self.led_verde = Pin(pin_verde, Pin.OUT)
        self.led_amarillo = Pin(pin_amarillo, Pin.OUT)
        self.led_rojo = Pin(pin_rojo, Pin.OUT)
        self.buzzer = PWM(Pin(pin_buzzer))
        self.buzzer.freq(1000)
        self.apagar_todo()

    def apagar_todo(self):
        self.led_verde.value(0)
        self.led_amarillo.value(0)
        self.led_rojo.value(0)
        self.buzzer.duty_u16(0)

    def probar_actuadores(self):
        self.apagar_todo()
        for led in (self.led_verde, self.led_amarillo, self.led_rojo):
            led.value(1)
            time.sleep(0.25)
            led.value(0)

        self.buzzer.duty_u16(32768)
        time.sleep(0.15)
        self.buzzer.duty_u16(0)

    def aplicar_estado(self, estado):
        self.apagar_todo()
        if estado == "verde":
            self.led_verde.value(1)
        elif estado == "amarillo":
            self.led_amarillo.value(1)
        elif estado == "rojo":
            self.led_rojo.value(1)
            self.buzzer.duty_u16(32768)
        elif estado == "solo_rojo":
            self.led_rojo.value(1)
        elif estado == "solo_buzzer":
            self.buzzer.duty_u16(32768)
        elif estado == "test":
            self.probar_actuadores()

    def calcular_rms(self, muestras=100, offset_dc=32768):
        suma = 0
        for _ in range(muestras):
            lectura = self.mic.read_u16() - offset_dc
            suma += lectura * lectura
        return math.sqrt(suma / muestras)