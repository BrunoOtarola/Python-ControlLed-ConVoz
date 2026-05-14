"""
Modulo de control de LED con Arduino via pyserial.

Proporciona funciones para controlar un LED conectado a un Arduino
mediante comunicacion serial. Incluye comandos para encender, apagar
y alternar el LED.

Dependencias:
    - pyserial: Para comunicacion serial
    - arduino.py: Para deteccion automatica del puerto

Hardware requerido:
    - Arduino con sketch que entienda comandos '1' (encender) y '0' (apagar)
    - LED conectado al pin especificado (por defecto pin 13)

Uso:
    from control_led import ControlLED
    
    led = ControlLED()
    if led.conectar():
        led.encender()
        time.sleep(2)
        led.apagar()
        led.desconectar()
"""

import time
import serial
from arduino import detectar_arduino, obtener_conexion_arduino


class ControlLED:
    """
    Clase para controlar un LED conectado a Arduino via serial.
    
    Attributes:
        puerto (str): Puerto COM donde esta conectado el Arduino
        baudrate (int): Velocidad de comunicacion en baudios
        conexion (serial.Serial): Objeto de conexion serial activa
        estado (bool): Estado actual del LED (True=encendido, False=apagado)
    """
    
    def __init__(self, puerto=None, baudrate=9600):
        """
        Inicializa el controlador de LED.
        
        Args:
            puerto (str): Puerto COM (None = deteccion automatica)
            baudrate (int): Velocidad de comunicacion (default: 9600)
        """
        self.puerto = puerto
        self.baudrate = baudrate
        self.conexion = None
        self.estado = False
    
    def conectar(self):
        """
        Establece conexion con el Arduino.
        
        Si no se especifico puerto en el constructor, intenta
        detectar el Arduino automaticamente.
        
        Returns:
            bool: True si la conexion fue exitosa, False en caso contrario
        """
        print("Conectando con Arduino...")
        
        if self.puerto is None:
            self.puerto = detectar_arduino()
            if self.puerto is None:
                print("No se pudo detectar el Arduino")
                return False
        
        self.conexion = obtener_conexion_arduino(self.puerto, self.baudrate)
        
        if self.conexion:
            print(f"Conectado exitosamente a {self.puerto}")
            return True
        else:
            print("Error al establecer conexion")
            return False
    
    def desconectar(self):
        """
        Cierra la conexion con el Arduino.
        
        Returns:
            bool: True si se cerro correctamente
        """
        if self.conexion and self.conexion.is_open:
            self.conexion.close()
            print("Conexion cerrada")
            return True
        return False
    
    def enviar_comando(self, comando):
        """
        Envia un comando al Arduino via serial.
        
        Args:
            comando (str o bytes): Comando a enviar
            
        Returns:
            bool: True si se envio correctamente, False si hay error
        """
        if not self.conexion or not self.conexion.is_open:
            print("Error: No hay conexion activa")
            return False
        
        try:
            if isinstance(comando, str):
                comando = comando.encode()
            
            self.conexion.write(comando)
            time.sleep(0.1)  # Breve pausa para que Arduino procese
            return True
            
        except Exception as e:
            print(f"Error al enviar comando: {e}")
            return False
    
    def encender(self):
        """
        Enciende el LED.
        
        Envia el comando '1' al Arduino para encender el LED.
        
        Returns:
            bool: True si el comando se envio correctamente
        """
        print("Encendiendo LED...")
        if self.enviar_comando('1'):
            self.estado = True
            print("LED encendido")
            return True
        return False
    
    def apagar(self):
        """
        Apaga el LED.
        
        Envia el comando '0' al Arduino para apagar el LED.
        
        Returns:
            bool: True si el comando se envio correctamente
        """
        print("Apagando LED...")
        if self.enviar_comando('0'):
            self.estado = False
            print("LED apagado")
            return True
        return False
    
    def alternar(self):
        """
        Alterna el estado del LED (encendido<->apagado).
        
        Returns:
            bool: True si el comando se ejecuto correctamente
        """
        if self.estado:
            return self.apagar()
        else:
            return self.encender()
    
    def parpadear(self, veces=3, intervalo=0.5):
        """
        Hace parpadear el LED un numero determinado de veces.
        
        Args:
            veces (int): Numero de parpadeos (default: 3)
            intervalo (float): Tiempo en segundos entre parpadeos (default: 0.5)
            
        Returns:
            bool: True si se completo correctamente
        """
        print(f"Parpadeando LED {veces} veces...")
        
        for i in range(veces):
            if not self.encender():
                return False
            time.sleep(intervalo)
            if not self.apagar():
                return False
            time.sleep(intervalo)
        
        print("Parpadeo completado")
        return True


if __name__ == "__main__":
    # Prueba del modulo
    print("=" * 60)
    print("PRUEBA DE CONTROL DE LED")
    print("=" * 60)
    print()
    
    print("IMPORTANTE: Asegurate de que tu Arduino tenga cargado un sketch")
    print("que responda a los comandos '1' (encender) y '0' (apagar)")
    print()
    print("Ejemplo de sketch para Arduino:")
    print("-" * 60)
    print("""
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
    """)
    print("-" * 60)
    print()
    
    input("Presiona ENTER cuando tengas el sketch cargado en Arduino...")
    print()
    
    # Crear instancia y conectar
    led = ControlLED()
    
    if led.conectar():
        print()
        print("Ejecutando secuencia de prueba...")
        print()
        
        # Encender
        led.encender()
        time.sleep(2)
        
        # Apagar
        led.apagar()
        time.sleep(1)
        
        # Parpadear
        led.parpadear(veces=5, intervalo=0.3)
        
        # Desconectar
        led.desconectar()
        
        print()
        print("Prueba completada exitosamente!")
    else:
        print()
        print("No se pudo conectar con el Arduino")
