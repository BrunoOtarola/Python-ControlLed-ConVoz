"""
Sistema de reconocimiento de voz y síntesis de texto a voz.

Este módulo implementa un asistente de voz que:
1. Captura audio del micrófono del usuario
2. Convierte la voz a texto usando Google Speech Recognition
3. Lee el texto reconocido en voz alta usando síntesis de voz

Dependencias:
    - speech_recognition: Para reconocimiento de voz
    - pyttsx3: Para síntesis de texto a voz
    - pyaudio: Para captura de audio del micrófono

Uso:
    python voz_texto.py
"""

import speech_recognition as sr
import pyttsx3
import sys


class AsistenteVoz:
    """
    Clase principal del asistente de voz que gestiona el reconocimiento
    de voz y la síntesis de texto a voz.
    
    Attributes:
        reconocedor (sr.Recognizer): Instancia del reconocedor de voz
        voz_id (str): ID de la voz seleccionada para la síntesis
    """
    
    def __init__(self):
        """
        Inicializa el asistente de voz con configuración predeterminada.
        Configura el reconocedor de voz y selecciona una voz femenina.
        """
        self.reconocedor = sr.Recognizer()
        self.voz_id = None
        self.configurar_voz_inicial()
    
    def configurar_voz_inicial(self):
        """
        Configura la voz de síntesis inicial y guarda su ID para uso posterior.
        
        Busca voces disponibles en el sistema con el siguiente orden de prioridad:
        1. Helena (voz femenina en español)
        2. Zira (voz femenina en inglés)
        3. Cualquier voz que contenga 'female' en su nombre
        4. Primera voz disponible en el sistema
        
        La configuración de voz se guarda en self.voz_id para ser reutilizada
        en cada llamada a hablar(), evitando problemas de bloqueo del motor.
        """
        motor = pyttsx3.init()
        voces = motor.getProperty('voices')
        
        print("\nVoces disponibles en tu sistema:")
        for i, voz in enumerate(voces):
            print(f"  {i}: {voz.name}")
        
        voz_seleccionada = None
        
        # Prioridad 1: Helena (español)
        for voz in voces:
            if 'helena' in voz.name.lower():
                voz_seleccionada = voz
                break
        
        # Prioridad 2: Zira (inglés) u otras voces femeninas
        if not voz_seleccionada:
            for voz in voces:
                if 'zira' in voz.name.lower() or 'female' in voz.name.lower():
                    voz_seleccionada = voz
                    break
        
        # Prioridad 3: Primera voz disponible
        if not voz_seleccionada and len(voces) > 0:
            voz_seleccionada = voces[0]
        
        if voz_seleccionada:
            self.voz_id = voz_seleccionada.id
            print(f"Voz seleccionada: {voz_seleccionada.name}\n")
        
        motor.stop()
        del motor
    
    def escuchar(self):
        """
        Captura audio del micrófono y lo convierte a texto.
        
        Proceso:
        1. Ajusta para ruido ambiente (1 segundo)
        2. Escucha audio del micrófono (timeout: 5s, frase máx: 10s)
        3. Envía el audio a Google Speech Recognition para procesamiento
        4. Retorna el texto reconocido en español
        
        Returns:
            str: Texto reconocido de la voz del usuario
            None: Si no se detectó voz, no se entendió o hubo un error
            
        Raises:
            No lanza excepciones, las maneja internamente y retorna None
        """
        with sr.Microphone() as fuente:
            print("Ajustando ruido ambiente... espera un momento")
            self.reconocedor.adjust_for_ambient_noise(fuente, duration=1)
            
            print("Habla ahora. Estoy escuchando...")
            try:
                audio = self.reconocedor.listen(fuente, timeout=5, phrase_time_limit=10)
                print("Procesando tu voz...")
                
                # Usar Google Speech Recognition (servicio gratuito)
                texto = self.reconocedor.recognize_google(audio, language='es-ES')
                print(f"\nTexto reconocido: {texto}\n")
                return texto
                
            except sr.WaitTimeoutError:
                print("No escuche nada. Intenta de nuevo.")
                return None
            except sr.UnknownValueError:
                print("No pude entender lo que dijiste. Puedes repetir?")
                return None
            except sr.RequestError as e:
                print(f"Error con el servicio de reconocimiento: {e}")
                return None
    
    def hablar(self, texto):
        """
        Convierte texto a voz y lo reproduce por los altavoces.
        
        Crea una nueva instancia del motor de síntesis para cada reproducción,
        lo que evita problemas de bloqueo del motor al reutilizarlo.
        
        Configuración aplicada:
        - Voz: ID guardado en self.voz_id (voz femenina)
        - Velocidad: 150 palabras por minuto
        - Volumen: 1.0 (máximo)
        
        Args:
            texto (str): Texto que se convertirá a voz y se reproducirá
            
        Returns:
            None
            
        Note:
            Si hay un error, se muestra un mensaje pero no se lanza excepción.
        """
        if texto:
            print(f"Reproduciendo: {texto}")
            try:
                # Crear nuevo motor para cada reproducción (evita bloqueos)
                motor = pyttsx3.init()
                
                # Aplicar configuración guardada
                if self.voz_id:
                    motor.setProperty('voice', self.voz_id)
                motor.setProperty('rate', 150)
                motor.setProperty('volume', 1.0)
                
                # Reproducir audio
                motor.say(texto)
                motor.runAndWait()
                
                # Limpiar recursos
                motor.stop()
                del motor
                
                print("Audio completado")
            except Exception as e:
                print(f"Error al reproducir voz: {e}")
                print("Verifica que tus altavoces/audifonos esten conectados y el volumen alto")
    
    def ejecutar(self):
        """
        Ejecuta el bucle principal del asistente de voz.
        
        Flujo de ejecución:
        1. Muestra mensaje de bienvenida
        2. Reproduce audio de prueba inicial
        3. Entra en bucle interactivo:
           - Usuario presiona ENTER para hablar
           - Sistema captura y procesa la voz
           - Sistema lee el texto reconocido en voz alta
           - Usuario puede escribir 'salir' para terminar
        
        El bucle continúa hasta que el usuario escribe 'salir'.
        """
        print("=" * 60)
        print("ASISTENTE DE VOZ - VOZ A TEXTO Y TEXTO A VOZ")
        print("=" * 60)
        
        print("\nPRUEBA DE AUDIO - Escucha este mensaje de bienvenida:")
        self.hablar("Hola! Soy tu asistente de voz. Dime algo y lo convertire a texto, luego te lo leere.")
        
        input("\nEscuchaste la voz? Presiona ENTER para continuar...")
        
        while True:
            print("\n" + "-" * 60)
            print("Opciones:")
            print("  1. Presiona ENTER para hablar")
            print("  2. Escribe 'salir' para terminar")
            print("-" * 60)
            
            opcion = input("\n> ").strip().lower()
            
            if opcion == 'salir':
                self.hablar("Hasta luego! Que tengas un bonito dia!")
                print("\nAdios!\n")
                break
            
            # Capturar voz del micrófono
            texto_reconocido = self.escuchar()
            
            if texto_reconocido:
                # Reproducir el texto reconocido en voz alta
                self.hablar(f"Dijiste: {texto_reconocido}")


def main():
    """
    Punto de entrada principal del programa.
    
    Crea una instancia del AsistenteVoz y ejecuta el bucle principal.
    Maneja interrupciones del usuario (Ctrl+C) y errores inesperados.
    
    Returns:
        None
        
    Exits:
        Código 0: Terminación normal por usuario (Ctrl+C)
        Código 1: Error inesperado durante la ejecución
    """
    try:
        asistente = AsistenteVoz()
        asistente.ejecutar()
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario")
        sys.exit(0)
    except Exception as e:
        print(f"\nError inesperado: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
