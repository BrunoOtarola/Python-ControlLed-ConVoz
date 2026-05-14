"""
Módulo de síntesis de texto a voz.

Convierte texto a voz usando pyttsx3 y lo reproduce por los altavoces.
Soporta configuración de voz, velocidad y volumen.

Dependencias:
    - pyttsx3: Para síntesis de texto a voz

Uso:
    from texto_a_voz import hablar, configurar_voz_femenina
    
    voz_id = configurar_voz_femenina()
    hablar("Hola mundo", voz_id)
"""

import pyttsx3


def listar_voces_disponibles():
    """
    Lista todas las voces disponibles en el sistema.
    
    Returns:
        list: Lista de objetos Voice con información de cada voz
        
    Example:
        >>> voces = listar_voces_disponibles()
        >>> for i, voz in enumerate(voces):
        ...     print(f"{i}: {voz.name}")
    """
    motor = pyttsx3.init()
    voces = motor.getProperty('voices')
    motor.stop()
    del motor
    return voces


def configurar_voz_femenina(mostrar_info=True):
    """
    Busca y retorna el ID de una voz femenina del sistema.
    
    Orden de prioridad:
    1. Helena (voz femenina en español)
    2. Zira (voz femenina en inglés)
    3. Cualquier voz que contenga 'female' en su nombre
    4. Primera voz disponible en el sistema
    
    Args:
        mostrar_info (bool): Si True, muestra información de voces (default: True)
    
    Returns:
        str: ID de la voz seleccionada
        None: Si no hay voces disponibles
        
    Example:
        >>> voz_id = configurar_voz_femenina()
        Voces disponibles en tu sistema:
          0: Microsoft Helena Desktop - Spanish (Spain)
          1: Microsoft Zira Desktop - English (United States)
        Voz seleccionada: Microsoft Helena Desktop - Spanish (Spain)
    """
    voces = listar_voces_disponibles()
    
    if mostrar_info:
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
    
    if voz_seleccionada and mostrar_info:
        print(f"Voz seleccionada: {voz_seleccionada.name}\n")
    
    return voz_seleccionada.id if voz_seleccionada else None


def hablar(texto, voz_id=None, velocidad=150, volumen=1.0):
    """
    Convierte texto a voz y lo reproduce por los altavoces.
    
    Crea una nueva instancia del motor de síntesis para cada reproducción,
    lo que evita problemas de bloqueo del motor al reutilizarlo.
    
    Args:
        texto (str): Texto que se convertirá a voz y se reproducirá
        voz_id (str): ID de la voz a usar (None = voz por defecto)
        velocidad (int): Palabras por minuto (default: 150)
        volumen (float): Volumen de 0.0 a 1.0 (default: 1.0)
        
    Returns:
        bool: True si se reprodujo correctamente, False si hubo error
        
    Example:
        >>> voz = configurar_voz_femenina(mostrar_info=False)
        >>> hablar("Hola mundo", voz)
        Reproduciendo: Hola mundo
        Audio completado
        True
    """
    if not texto:
        return False
    
    print(f"Reproduciendo: {texto}")
    try:
        # Crear nuevo motor para cada reproducción (evita bloqueos)
        motor = pyttsx3.init()
        
        # Aplicar configuración
        if voz_id:
            motor.setProperty('voice', voz_id)
        motor.setProperty('rate', velocidad)
        motor.setProperty('volume', volumen)
        
        # Reproducir audio
        motor.say(texto)
        motor.runAndWait()
        
        # Limpiar recursos
        motor.stop()
        del motor
        
        print("Audio completado")
        return True
        
    except Exception as e:
        print(f"Error al reproducir voz: {e}")
        print("Verifica que tus altavoces/audifonos esten conectados y el volumen alto")
        return False


if __name__ == "__main__":
    # Prueba del módulo
    print("=" * 60)
    print("PRUEBA DE SINTESIS DE VOZ")
    print("=" * 60)
    
    voz_id = configurar_voz_femenina()
    
    texto_prueba = "Hola! Esta es una prueba del modulo de texto a voz."
    exito = hablar(texto_prueba, voz_id)
    
    if exito:
        print("\nPrueba completada exitosamente")
    else:
        print("\nHubo un error en la prueba")
