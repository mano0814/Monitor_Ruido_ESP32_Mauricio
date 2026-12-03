import network
import time
from umqtt.simple import MQTTClient

class ClienteIoT:
    def __init__(self, client_id, broker, topico_pub, topico_sub, callback_rx):
        self.topico_pub = topico_pub
        self.topico_sub = topico_sub
        self.cliente = MQTTClient(client_id, broker)
        self.cliente.set_callback(callback_rx)

    def conectar_wifi(self, ssid="Wokwi-GUEST", password=""):
        wlan = network.WLAN(network.STA_IF)
        wlan.active(True)
        wlan.connect(ssid, password)
        while not wlan.isconnected():
            time.sleep(0.2)

    def conectar_mqtt(self):
        self.cliente.connect()
        self.cliente.subscribe(self.topico_sub)

    def publicar_rms(self, valor):
        self.cliente.publish(self.topico_pub, str(round(valor, 2)))

    def revisar_mensajes(self):
        self.cliente.check_msg()