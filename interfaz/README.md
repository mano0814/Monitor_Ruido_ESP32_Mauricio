# Interfaz de Escritorio (Python - Tkinter)

Aplicación gráfica orientada a objetos encargada de recibir las lecturas RMS desde el broker MQTT (`broker.hivemq.com`), evaluar los umbrales acústicos según la vista activa, registrar datos históricos en CSV y enviar comandos de actuación o diagnóstico al ESP32.

## Estructura de Módulos

* **`main_app.py` (`MonitorAudioApp` / `BotonRedondeado`):** Orquestador principal de la interfaz. Gestiona la ventana oscura (`800x500`), el menú superior de botones redondeados en `Canvas`, la conmutación entre vistas y el enrutamiento seguro de datos MQTT mediante `root.after(0, ...)`.
* **`cliente_mqtt.py` (`ControladorMQTT`):** Encapsula la conexión con `paho-mqtt` en un hilo secundario no bloqueante (`loop_start()`). Se suscribe a `estudio/monitor/gain` y publica comandos hacia `estudio/monitor/leds`.
* **`modulo_ambiente.py` (`ModuloAmbiente`):** Módulo 1. Permite configurar las dimensiones de la sala (Largo, Ancho, Alto), visualiza el nivel sonoro en una barra horizontal y calcula en tiempo real la lectura actual, el pico máximo y el promedio.
* **`modulo_gain.py` (`ModuloGain`):** Módulo 2. Implementa un VU Meter analógico semicircular en `Canvas` ($0^{\circ}$ a $180^{\circ}$) junto con un semáforo visual de tres estados para prevenir saturación (*clipping*).
* **`modulo_datos.py` (`ModuloDatos`):** Módulo 3. Almacena una muestra por segundo en una tabla (`ttk.Treeview`) con marca temporal, dimensiones, RMS, nivel relativo ($\text{dBFS}$) y estado, permitiendo exportar e importar archivos `.csv`.
* **`modulo_test.py` (`ModuloTest`):** Módulo 4. Toma control exclusivo del tópico de actuación para probar individualmente cada LED (`verde`, `amarillo`, `solo_rojo`), el buzzer (`solo_buzzer`), la secuencia completa (`test`) o apagar todos los actuadores (`off`).

## Jerarquía de Módulos (Vista Descendente)

```text
interfaz/
│
└── main_app.py                     [Nivel 1: Orquestación GUI y Enrutador MQTT]
    │
    ├── cliente_mqtt.py             [Nivel 2: Capa de Red (ControladorMQTT / paho-mqtt)]
    │   └── Broker MQTT (broker.hivemq.com)
    │
    └── Vistas Modulares            [Nivel 2: Módulos de Interfaz (Tkinter Frames)]
        ├── modulo_ambiente.py      -> Módulo 1: Ruido Ambiental y Estadísticas
        ├── modulo_gain.py          -> Módulo 2: VU Meter y Gain Staging
        ├── modulo_datos.py         -> Módulo 3: Historial y Gestión CSV
        └── modulo_test.py          -> Módulo 4: Diagnóstico Manual de Hardware
