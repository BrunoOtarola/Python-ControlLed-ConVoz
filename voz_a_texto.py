"""
Módulo de reconocimiento de voz.

Captura audio del micrófono y lo convierte a texto usando
Google Speech Recognition API.

Dependencias:
    - speech_recognition: Para reconocimiento de voz
    - pyaudio: Para captura de audio del micrófono

Uso:
    from voz_a_texto import escuchar_microfono
    
    texto = escuchar_microfono()
    if texto:
        print(f"Dijiste: {texto}")
"""

import speech_recognition as sr


def escuchar_microfono(timeout=5, duracion_frase=10, idioma='es-ES'):
    """
    Captura audio del micrófono y lo convierte a texto.
    
    Proceso:
    1. Ajusta para ruido ambiente (1 segundo)
    2. Escucha audio del micrófono
    3. Envía el audio a Google Speech Recognition para procesamiento
    4. Retorna el texto reconocido
    
    Args:
        timeout (int): Segundos máximos de espera antes de timeout (default: 5)
        duracion_frase (int): Duración máxima de la frase en segundos (default: 10)
        idioma (str): Código de idioma para reconocimiento (default: 'es-ES')
    
    Returns:
        str: Texto reconocido de la voz del usuario
        None: Si no se detectó voz, no se entendió o hubo un error
    
    Example:
        >>> texto = escuchar_microfono()
        Ajustando ruido ambiente...
        Habla ahora. Estoy escuchando...
        >>> print(texto)
        'Hola mundo'
    """
    reconocedor = sr.Recognizer()
    
    with sr.Microphone() as fuente:
        print("Ajustando ruido ambiente... espera un momento")
        reconocedor.adjust_for_ambient_noise(fuente, duration=1)
        
        print("Habla ahora. Estoy escuchando...")
        try:
            audio = reconocedor.listen(fuente, timeout=timeout, phrase_time_limit=duracion_frase)
            print("Procesando tu voz...")
            
            # Usar Google Speech Recognition (servicio gratuito)
            texto = reconocedor.recognize_google(audio, language=idioma)
            print(f"Texto reconocido: {texto}")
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


def obtener_reconocedor():
    """
    Retorna una instancia del reconocedor de voz configurada.
    
    Returns:
        sr.Recognizer: Instancia configurada del reconocedor
        
    Example:
        >>> rec = obtener_reconocedor()
        >>> # Usar el reconocedor para operaciones personalizadas
    """
    return sr.Recognizer()


if __name__ == "__main__":
    # Prueba del módulo
    print("=" * 60)
    print("PRUEBA DE RECONOCIMIENTO DE VOZ")
    print("=" * 60)
    print()
    
    resultado = escuchar_microfono()
    
    if resultado:
        print(f"\nResultado exitoso: '{resultado}'")
    else:
        print("\nNo se pudo reconocer ninguna voz")
