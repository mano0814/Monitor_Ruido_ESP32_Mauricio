import time
import urandom
from hardware import ControladorHardware
from red_mqtt import ClienteIoT

hw = ControladorHardware()

def al_recibir_orden(topic, msg):
    estado = msg.decode().strip().lower()
    hw.aplicar_estado(estado)

client_id = "esp32_audio_" + str(urandom.getrandbits(24))

red = ClienteIoT(
    client_id=client_id,
    broker="broker.hivemq.com",
    topico_pub="estudio/monitor/gain",
    topico_sub="estudio/monitor/leds",
    callback_rx=al_recibir_orden
)

hw.probar_actuadores()
red.conectar_wifi()
red.conectar_mqtt()

while True:
    try:
        red.revisar_mensajes()
        rms = hw.calcular_rms()
        red.publicar_rms(rms)
        time.sleep(0.1)
    except OSError:
        time.sleep(1)
        try:
            red.conectar_mqtt()
        except OSError:
            pass