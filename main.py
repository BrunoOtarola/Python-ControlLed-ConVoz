"""
Sistema integrado de control de LED por comandos de voz.

Programa principal que integra:
- Reconocimiento de voz (voz_a_texto.py)
- Sintesis de texto a voz (texto_a_voz.py)
- Deteccion de Arduino (arduino.py)
- Control de LED (control_led.py)

El usuario puede hablar comandos como "encender", "apagar", "parpadear"
y el sistema ejecutara la accion correspondiente en el LED conectado
al Arduino.

Uso:
    python main.py
"""

import sys
import time
import subprocess
import importlib.util


def verificar_dependencias():
    """
    Verifica si todas las dependencias necesarias estan instaladas.
    
    Returns:
        tuple: (todas_instaladas: bool, faltantes: list)
    """
    dependencias = {
        'speech_recognition': 'SpeechRecognition',
        'pyttsx3': 'pyttsx3',
        'serial': 'pyserial',
        'pyaudio': 'pyaudio'
    }
    
    faltantes = []
    
    for nombre_import, nombre_paquete in dependencias.items():
        if importlib.util.find_spec(nombre_import) is None:
            faltantes.append(nombre_paquete)
    
    return len(faltantes) == 0, faltantes


def instalar_dependencias_automaticamente():
    """
    Ejecuta el script de instalacion de dependencias.
    
    Returns:
        bool: True si la instalacion fue exitosa
    """
    print("\nEjecutando instalador de dependencias...")
    print("-" * 60)
    
    try:
        resultado = subprocess.run(
            [sys.executable, "instalar_dependencias.py"],
            check=True
        )
        return resultado.returncode == 0
    except subprocess.CalledProcessError:
        return False
    except FileNotFoundError:
        print("Error: No se encontro instalar_dependencias.py")
        return False


# Verificar dependencias antes de importar
print("Verificando dependencias...")
todas_instaladas, faltantes = verificar_dependencias()

if not todas_instaladas:
    print("\nFaltan las siguientes dependencias:")
    for lib in faltantes:
        print(f"  - {lib}")
    print()
    
    respuesta = input("Deseas instalarlas automaticamente? (s/n): ").strip().lower()
    
    if respuesta == 's':
        if instalar_dependencias_automaticamente():
            print("\nDependencias instaladas. Reiniciando programa...")
            print()
            
            # Verificar nuevamente
            todas_instaladas, faltantes = verificar_dependencias()
            if not todas_instaladas:
                print("Error: Algunas dependencias aun faltan.")
                print("Ejecuta manualmente: python instalar_dependencias.py")
                sys.exit(1)
        else:
            print("\nError en la instalacion automatica.")
            print("Ejecuta manualmente: python instalar_dependencias.py")
            sys.exit(1)
    else:
        print("\nPara instalar las dependencias, ejecuta:")
        print("  python instalar_dependencias.py")
        print("\nO manualmente con:")
        print("  pip install -r requirements.txt")
        sys.exit(1)

# Ahora si importar los modulos
from voz_a_texto import escuchar_microfono
from texto_a_voz import hablar, configurar_voz_femenina
from control_led import ControlLED


class AsistenteVozLED:
    """
    Asistente de voz que controla un LED mediante comandos hablados.
    
    Attributes:
        voz_id (str): ID de la voz para sintesis de texto a voz
        led (ControlLED): Controlador del LED
        comandos (dict): Diccionario de comandos reconocidos
    """
    
    def __init__(self):
        """Inicializa el asistente con voz femenina y conexion a Arduino."""
        print("=" * 60)
        print("ASISTENTE DE VOZ PARA CONTROL DE LED")
        print("=" * 60)
        print()
        
        # Configurar voz
        print("Configurando voz...")
        self.voz_id = configurar_voz_femenina(mostrar_info=True)
        
        # Configurar LED
        print("\nConfigurando conexion con Arduino...")
        self.led = ControlLED()
        
        # Diccionario de comandos
        self.comandos = {
            'encender': self.comando_encender,
            'enciende': self.comando_encender,
            'prender': self.comando_encender,
            'prende': self.comando_encender,
            'apagar': self.comando_apagar,
            'apaga': self.comando_apagar,
            'parpadear': self.comando_parpadear,
            'parpadea': self.comando_parpadear,
            'alternar': self.comando_alternar,
            'alterna': self.comando_alternar,
            'cambiar': self.comando_alternar,
            'salir': self.comando_salir,
            'terminar': self.comando_salir,
            'adios': self.comando_salir,
        }
    
    def comando_encender(self):
        """Ejecuta el comando de encender LED."""
        self.led.encender()
        hablar("LED encendido", self.voz_id)
        return True
    
    def comando_apagar(self):
        """Ejecuta el comando de apagar LED."""
        self.led.apagar()
        hablar("LED apagado", self.voz_id)
        return True
    
    def comando_parpadear(self):
        """Ejecuta el comando de parpadear LED."""
        hablar("Haciendo parpadear el LED", self.voz_id)
        self.led.parpadear(veces=3, intervalo=0.5)
        return True
    
    def comando_alternar(self):
        """Ejecuta el comando de alternar LED."""
        self.led.alternar()
        estado = "encendido" if self.led.estado else "apagado"
        hablar(f"LED {estado}", self.voz_id)
        return True
    
    def comando_salir(self):
        """Ejecuta el comando de salir del programa."""
        return False
    
    def procesar_comando(self, texto):
        """
        Procesa el texto reconocido y ejecuta el comando correspondiente.
        
        Args:
            texto (str): Texto reconocido de la voz del usuario
            
        Returns:
            bool: True para continuar, False para salir
        """
        if not texto:
            return True
        
        texto_lower = texto.lower()
        
        # Buscar comando en el texto
        for palabra_clave, funcion in self.comandos.items():
            if palabra_clave in texto_lower:
                print(f"\nComando detectado: {palabra_clave}")
                return funcion()
        
        # Comando no reconocido
        print(f"Comando no reconocido: {texto}")
        hablar("No entendi el comando. Puedes decir encender, apagar, parpadear o salir", 
               self.voz_id)
        return True
    
    def mostrar_ayuda(self):
        """Muestra la lista de comandos disponibles."""
        print("\nComandos disponibles:")
        print("  - 'encender' / 'prender': Enciende el LED")
        print("  - 'apagar': Apaga el LED")
        print("  - 'parpadear': Hace parpadear el LED")
        print("  - 'alternar' / 'cambiar': Cambia el estado del LED")
        print("  - 'salir' / 'terminar' / 'adios': Sale del programa")
        print()
    
    def ejecutar(self):
        """
        Ejecuta el bucle principal del asistente.
        
        Conecta con el Arduino y entra en un bucle donde escucha
        comandos de voz y los ejecuta.
        """
        # Conectar con Arduino
        if not self.led.conectar():
            hablar("No se pudo conectar con el Arduino. Verifica la conexion", self.voz_id)
            return
        
        print()
        hablar("Sistema listo. Di un comando para controlar el LED", self.voz_id)
        
        self.mostrar_ayuda()
        
        # Bucle principal
        continuar = True
        while continuar:
            print("\n" + "-" * 60)
            input("Presiona ENTER para hablar (o Ctrl+C para salir)...")
            print()
            
            # Escuchar comando
            texto = escuchar_microfono(timeout=5, duracion_frase=10)
            
            # Procesar comando
            if texto:
                continuar = self.procesar_comando(texto)
            
            time.sleep(0.5)
        
        # Despedida
        print()
        hablar("Hasta luego!", self.voz_id)
        self.led.apagar()
        self.led.desconectar()
        print("\nSistema finalizado")


def main():
    """
    Punto de entrada principal del programa.
    
    Crea el asistente de voz y ejecuta el sistema completo.
    Maneja interrupciones y errores.
    """
    try:
        asistente = AsistenteVozLED()
        asistente.ejecutar()
        
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario")
        sys.exit(0)
        
    except Exception as e:
        print(f"\nError inesperado: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
