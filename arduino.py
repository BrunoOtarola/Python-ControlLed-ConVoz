"""
Modulo de deteccion automatica de Arduino.

Busca puertos COM/serie disponibles y detecta automaticamente
donde esta conectado un Arduino. Proporciona configuracion
lista para usar con pyserial.

Dependencias:
    - pyserial: Para comunicacion serial

Uso:
    from arduino import detectar_arduino, obtener_puerto_arduino
    
    puerto = detectar_arduino()
    if puerto:
        print(f"Arduino encontrado en {puerto}")
"""

import serial
import serial.tools.list_ports
import time


def listar_puertos_disponibles():
    """
    Lista todos los puertos serie disponibles en el sistema.
    
    Returns:
        list: Lista de objetos ListPortInfo con informacion de cada puerto
        
    Example:
        >>> puertos = listar_puertos_disponibles()
        >>> for puerto in puertos:
        ...     print(f"{puerto.device}: {puerto.description}")
    """
    puertos = serial.tools.list_ports.comports()
    return list(puertos)


def es_arduino(puerto_info):
    """
    Determina si un puerto corresponde a un Arduino.
    
    Verifica si en la descripcion o fabricante del puerto
    aparecen palabras clave relacionadas con Arduino.
    
    Args:
        puerto_info: Objeto ListPortInfo del puerto a verificar
        
    Returns:
        bool: True si parece ser un Arduino, False en caso contrario
    """
    # Palabras clave que indican que es un Arduino
    keywords = ['arduino', 'ch340', 'ch341', 'cp210', 'ftdi', 'usb serial']
    
    descripcion = puerto_info.description.lower()
    fabricante = puerto_info.manufacturer.lower() if puerto_info.manufacturer else ''
    
    for keyword in keywords:
        if keyword in descripcion or keyword in fabricante:
            return True
    
    return False


def detectar_arduino(mostrar_info=True):
    """
    Detecta automaticamente el puerto donde esta conectado un Arduino.
    
    Busca en todos los puertos serie disponibles y retorna el primero
    que coincida con las caracteristicas de un Arduino.
    
    Args:
        mostrar_info (bool): Si True, muestra informacion de busqueda (default: True)
        
    Returns:
        str: Nombre del puerto (ej: 'COM3', '/dev/ttyUSB0')
        None: Si no se encuentra ningun Arduino
        
    Example:
        >>> puerto = detectar_arduino()
        Buscando Arduino en puertos disponibles...
        Puertos encontrados:
          COM3: USB-SERIAL CH340 (COM3)
        Arduino detectado en: COM3
        >>> print(puerto)
        'COM3'
    """
    if mostrar_info:
        print("Buscando Arduino en puertos disponibles...")
    
    puertos = listar_puertos_disponibles()
    
    if mostrar_info:
        print(f"Puertos encontrados: {len(puertos)}")
        for puerto in puertos:
            print(f"  {puerto.device}: {puerto.description}")
    
    # Buscar Arduino
    for puerto in puertos:
        if es_arduino(puerto):
            if mostrar_info:
                print(f"\nArduino detectado en: {puerto.device}")
            return puerto.device
    
    if mostrar_info:
        print("\nNo se encontro ningun Arduino conectado")
    
    return None


def obtener_conexion_arduino(puerto=None, baudrate=9600, timeout=2):
    """
    Obtiene una conexion serial configurada para Arduino.
    
    Si no se especifica puerto, intenta detectarlo automaticamente.
    
    Args:
        puerto (str): Puerto COM a usar (None = deteccion automatica)
        baudrate (int): Velocidad de comunicacion en baudios (default: 9600)
        timeout (int): Timeout de lectura en segundos (default: 2)
        
    Returns:
        serial.Serial: Objeto de conexion serial configurado
        None: Si no se pudo establecer conexion
        
    Example:
        >>> arduino = obtener_conexion_arduino()
        Arduino detectado en: COM3
        Conexion establecida con Arduino en COM3
        >>> if arduino:
        ...     arduino.write(b'1')  # Enviar comando
        ...     arduino.close()
    """
    # Si no se especifica puerto, detectar automaticamente
    if puerto is None:
        puerto = detectar_arduino()
        if puerto is None:
            return None
    
    try:
        # Crear conexion serial
        conexion = serial.Serial(puerto, baudrate, timeout=timeout)
        
        # Esperar a que Arduino se resetee (importante!)
        time.sleep(2)
        
        print(f"Conexion establecida con Arduino en {puerto}")
        return conexion
        
    except serial.SerialException as e:
        print(f"Error al conectar con {puerto}: {e}")
        return None
    except Exception as e:
        print(f"Error inesperado: {e}")
        return None


def verificar_conexion(conexion):
    """
    Verifica si una conexion serial esta activa.
    
    Args:
        conexion (serial.Serial): Conexion a verificar
        
    Returns:
        bool: True si la conexion esta activa, False en caso contrario
    """
    if conexion is None:
        return False
    
    try:
        return conexion.is_open
    except:
        return False


if __name__ == "__main__":
    # Prueba del modulo
    print("=" * 60)
    print("DETECCION DE ARDUINO")
    print("=" * 60)
    print()
    
    # Listar todos los puertos
    print("1. Listando todos los puertos disponibles:")
    puertos = listar_puertos_disponibles()
    if puertos:
        for p in puertos:
            print(f"   {p.device}")
            print(f"   Descripcion: {p.description}")
            print(f"   Fabricante: {p.manufacturer}")
            print(f"   Es Arduino?: {es_arduino(p)}")
            print()
    else:
        print("   No hay puertos disponibles")
    
    print()
    
    # Detectar Arduino
    print("2. Detectando Arduino automaticamente:")
    puerto_arduino = detectar_arduino()
    
    if puerto_arduino:
        print(f"\n3. Intentando conectar con {puerto_arduino}...")
        arduino = obtener_conexion_arduino(puerto_arduino)
        
        if arduino:
            print("   Conexion exitosa!")
            print(f"   Puerto: {arduino.port}")
            print(f"   Baudrate: {arduino.baudrate}")
            print(f"   Timeout: {arduino.timeout}")
            arduino.close()
            print("   Conexion cerrada")
    else:
        print("\nNo se pudo detectar un Arduino")
        print("Asegurate de que:")
        print("  - El Arduino este conectado por USB")
        print("  - Los drivers esten instalados correctamente")
