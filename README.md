# Sistema de Control de LED por Comandos de Voz

Sistema modular que combina reconocimiento de voz, sintesis de texto a voz y control de Arduino para manejar un LED mediante comandos hablados.

## Descripcion

El sistema permite controlar un LED conectado a un Arduino usando comandos de voz en español. Detecta automaticamente el puerto COM del Arduino y responde con voz femenina confirmando las acciones.

## Estructura del Proyecto

```
VOZ_TEXTO/
├── main.py              # Programa principal integrador
├── voz_a_texto.py       # Modulo de reconocimiento de voz
├── texto_a_voz.py       # Modulo de sintesis de texto a voz
├── arduino.py           # Deteccion automatica de Arduino
├── control_led.py       # Control de LED via serial
├── voz_texto.py         # Version anterior (simple)
├── test_voz.py          # Script de prueba de audio
├── requirements.txt     # Dependencias del proyecto
└── README.md            # Esta documentacion
```

## Requisitos

### Software
- Python 3.7 o superior
- Microfono funcional
- Conexion a internet (para reconocimiento de voz)

### Hardware
- Arduino (Uno, Nano, Mega, etc.)
- LED y resistencia (220Ω)
- Cable USB para Arduino

## Instalacion

### 1. Instalar PyAudio (requerido para el microfono)

**En Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

**Alternativa si lo anterior no funciona:**
Descarga el wheel desde: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
Luego instala con: `pip install PyAudio-0.2.11-cp3xx-cp3xx-win_amd64.whl`

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

## Configuracion del Arduino

### Circuito
```
Arduino Pin 13 -> Resistencia 220Ω -> LED -> GND
```

### Sketch de Arduino

Carga este codigo en tu Arduino:

```cpp
const int LED_PIN = 13;

void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  if (Serial.available() > 0) {
    char comando = Serial.read();
    if (comando == '1') {
      digitalWrite(LED_PIN, HIGH);
    } else if (comando == '0') {
      digitalWrite(LED_PIN, LOW);
    }
  }
}
```

## Uso

### Sistema Completo (Control de LED por Voz)

```bash
python main.py
```

El sistema:
1. Detecta automaticamente el Arduino
2. Configura la voz femenina
3. Espera comandos de voz

**Comandos disponibles:**
- "encender" / "prender": Enciende el LED
- "apagar": Apaga el LED
- "parpadear": Hace parpadear el LED 3 veces
- "alternar" / "cambiar": Cambia el estado del LED
- "salir" / "terminar": Sale del programa

### Modulos Individuales

**Solo reconocimiento de voz:**
```bash
python voz_a_texto.py
```

**Solo sintesis de voz:**
```bash
python texto_a_voz.py
```

**Solo deteccion de Arduino:**
```bash
python arduino.py
```

**Solo control de LED:**
```bash
python control_led.py
```

**Version simple (voz a texto y viceversa):**
```bash
python voz_texto.py
```

## Configuracion

### Sintesis de Voz

En `texto_a_voz.py` puedes ajustar:
- `velocidad`: Palabras por minuto (default: 150)
- `volumen`: 0.0 a 1.0 (default: 1.0)

### Comunicacion Serial

En `arduino.py` y `control_led.py` puedes ajustar:
- `baudrate`: Velocidad de comunicacion (default: 9600)
- `timeout`: Tiempo de espera de lectura (default: 2)

## Solucion de Problemas

### Audio

**No escucho la voz:**
- Verifica que los altavoces/audifonos esten conectados
- Sube el volumen de Windows
- Ejecuta `test_voz.py` para diagnostico

**Error de microfono:**
- Asegurate de que el microfono este conectado
- Verifica permisos de microfono en Windows
- Habla mas cerca del microfono en ambiente silencioso

### Arduino

**No se detecta el Arduino:**
- Verifica que este conectado por USB
- Instala los drivers CH340/CH341 si usas Arduino chino
- Cierra el IDE de Arduino (no puede estar usando el puerto)
- Ejecuta `arduino.py` para ver puertos disponibles

**LED no responde:**
- Verifica el circuito (LED, resistencia, conexiones)
- Asegurate de que el sketch este cargado en Arduino
- Revisa que el baudrate coincida (9600 en sketch y Python)
- Verifica que el LED este conectado al pin correcto

### Instalacion

**Error de PyAudio:**
- Usa el metodo `pipwin` descrito arriba
- O descarga el wheel manualmente

**Error de pyserial:**
```bash
pip install pyserial
```

## Arquitectura

El sistema esta diseñado de forma modular:

1. **voz_a_texto.py**: Captura audio y usa Google Speech Recognition
2. **texto_a_voz.py**: Sintesis de voz con pyttsx3 y voz femenina
3. **arduino.py**: Detecta puertos COM y encuentra Arduino automaticamente
4. **control_led.py**: Encapsula la comunicacion serial y comandos de LED
5. **main.py**: Integra todos los modulos y gestiona el flujo completo


Actualización 29-12-2025 - Bruno Otárola.