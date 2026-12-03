# Monitor de Audio Profesional - Gain Staging e Historial (IoT)

## Descripción del Proyecto
Este proyecto es un asistente IoT diseñado para estudios de grabación caseros y guitarristas. El sistema simula la captura de señal de audio, calcula el nivel de presión sonora real mediante el **Valor RMS (Root Mean Square)** utilizando el ADC del ESP32, y activa alertas visuales (Semáforo LED) y auditivas (Buzzer) para evitar la saturación de la señal (*clipping*).

Actualmente funciona bajo una **arquitectura bidireccional centralizada y modular**, donde la interfaz gráfica en Python actúa como el "cerebro" (evaluando umbrales y enviando órdenes de diagnóstico) y el ESP32 como el hardware ejecutor (capturando audio y activando actuadores físicos según las órdenes recibidas por MQTT a través de `broker.hivemq.com`).

## Simulación en Wokwi
Puedes probar el funcionamiento del firmware interactivo en el siguiente enlace:
👉 **[https://wokwi.com/projects/479716984050926593](https://wokwi.com/projects/479716984050926593)**

## Estructura General del Repositorio

```text
├── README.md                   # Documentación principal del proyecto
├── diagram.json                # Esquema de conexiones del circuito en Wokwi
├── .gitignore                  # Exclusión de archivos temporales (__pycache__, .idea)
│
├── firmware/                   # Código modular del ESP32 (MicroPython)
│   ├── README.md               # Documentación y jerarquía del firmware
│   ├── main.py                 # Orquestador principal y bucle no bloqueante
│   ├── hardware.py             # Clase ControladorHardware (ADC, LEDs, PWM Buzzer)
│   └── red_mqtt.py             # Clase ClienteIoT (Wi-Fi y cliente MQTT)
│
└── interfaz/                   # Aplicación de escritorio en Python (POO)
    ├── README.md               # Documentación y jerarquía de la interfaz
    ├── main_app.py             # Ventana principal, menú redondeado y enrutador MQTT
    ├── cliente_mqtt.py         # Clase ControladorMQTT (hilo secundario con paho-mqtt)
    ├── modulo_ambiente.py      # Módulo 1: Ruido ambiental y dimensiones de sala
    ├── modulo_gain.py          # Módulo 2: VU Meter analógico y Gain Staging
    ├── modulo_datos.py         # Módulo 3: Historial y gestión de archivos CSV
    └── modulo_test.py          # Módulo 4: Diagnóstico manual y prueba de hardware