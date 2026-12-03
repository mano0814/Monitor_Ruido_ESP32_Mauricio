
# Firmware ESP32 (MicroPython - Wokwi)

Código modular encargado de la adquisición de señal analógica, comunicación bidireccional mediante MQTT y control de actuadores físicos (LEDs y buzzer) en el ESP32.

## Estructura de Módulos

* **`hardware.py` (`ControladorHardware`):** Gestiona los pines GPIO del ESP32. Configura el ADC (`GPIO 34`) para calcular el nivel RMS de la señal eliminando el *offset DC*, controla los LEDs indicadores (`GPIO 13` verde, `12` amarillo, `14` rojo), maneja el buzzer pasivo por PWM (`GPIO 27` a 1000 Hz) y ejecuta tanto la rutina de autodiagnóstico inicial (`probar_actuadores()`) como los comandos individuales de prueba (`verde`, `amarillo`, `rojo`, `solo_rojo`, `solo_buzzer`, `test`, `off`).
* **`red_mqtt.py` (`ClienteIoT`):** Encapsula la conexión a la red Wi-Fi (`Wokwi-GUEST`) y al broker MQTT (`broker.hivemq.com`). Publica las lecturas RMS en `estudio/monitor/gain` y consulta de forma no bloqueante (`check_msg()`) las órdenes recibidas en `estudio/monitor/leds`.
* **`main.py`:** Archivo principal orquestador. Inicializa el hardware, ejecuta la prueba de arranque de actuadores, establece la conexión de red con identificador dinámico (`urandom`) y mantiene el bucle continuo de lectura y recepción con reconexión automática ante fallos (`OSError`).

## Jerarquía de Módulos (Vista Descendente)

```text
firmware/
│
└── main.py                     [Nivel 1: Orquestación y Bucle Principal]
    │
    ├── red_mqtt.py             [Nivel 2: Capa de Comunicación (ClienteIoT)]
    │   └── Wi-Fi / Broker MQTT (broker.hivemq.com)
    │
    └── hardware.py             [Nivel 2: Capa de Abstracción de Hardware (ControladorHardware)]
        ├── ADC (GPIO 34)       -> Lectura de señal y cálculo RMS
        ├── LEDs (GPIO 13,12,14)-> Indicadores de estado y test individual
        └── Buzzer (GPIO 27)    -> Alerta sonora y autodiagnóstico PWM
