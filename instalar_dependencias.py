"""
Script de instalacion automatica de dependencias.

Verifica e instala automaticamente todas las librerias necesarias
para el sistema de control de LED por comandos de voz.

Uso:
    python instalar_dependencias.py
"""

import subprocess
import sys
import importlib.util


def verificar_libreria(nombre_libreria):
    """
    Verifica si una libreria esta instalada.
    
    Args:
        nombre_libreria (str): Nombre de la libreria a verificar
        
    Returns:
        bool: True si esta instalada, False en caso contrario
    """
    spec = importlib.util.find_spec(nombre_libreria)
    return spec is not None


def instalar_libreria(nombre_paquete, nombre_import=None):
    """
    Instala una libreria usando pip.
    
    Args:
        nombre_paquete (str): Nombre del paquete en pip
        nombre_import (str): Nombre para importar (si es diferente al paquete)
        
    Returns:
        bool: True si se instalo correctamente, False si hubo error
    """
    print(f"\nInstalando {nombre_paquete}...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", nombre_paquete])
        print(f"  {nombre_paquete} instalado correctamente")
        return True
    except subprocess.CalledProcessError:
        print(f"  Error al instalar {nombre_paquete}")
        return False


def instalar_pyaudio_windows():
    """
    Instala PyAudio en Windows usando pipwin.
    
    Returns:
        bool: True si se instalo correctamente
    """
    print("\nInstalando PyAudio para Windows...")
    print("  Paso 1: Instalando pipwin...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pipwin"])
        print("  pipwin instalado correctamente")
        
        print("  Paso 2: Instalando PyAudio con pipwin...")
        subprocess.check_call([sys.executable, "-m", "pipwin", "install", "pyaudio"])
        print("  PyAudio instalado correctamente")
        return True
        
    except subprocess.CalledProcessError:
        print("\n  Error con pipwin. Intentando metodo alternativo...")
        print("  Instalando PyAudio directamente...")
        
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyaudio"])
            print("  PyAudio instalado correctamente")
            return True
        except subprocess.CalledProcessError:
            print("\n  No se pudo instalar PyAudio automaticamente.")
            print("  Descarga el wheel manualmente desde:")
            print("  https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio")
            print("  Luego instala con: pip install PyAudio-0.2.11-cp3xx-cp3xx-win_amd64.whl")
            return False


def main():
    """
    Funcion principal que verifica e instala todas las dependencias.
    """
    print("=" * 70)
    print("INSTALADOR DE DEPENDENCIAS - SISTEMA DE CONTROL DE LED POR VOZ")
    print("=" * 70)
    print()
    
    # Diccionario de dependencias: {nombre_import: nombre_paquete}
    dependencias = {
        'speech_recognition': 'SpeechRecognition',
        'pyttsx3': 'pyttsx3',
        'serial': 'pyserial',
    }
    
    # PyAudio requiere instalacion especial en Windows
    pyaudio_instalado = False
    
    # Verificar e instalar cada dependencia
    print("Verificando dependencias instaladas...")
    print()
    
    errores = []
    instalaciones_exitosas = []
    ya_instaladas = []
    
    for nombre_import, nombre_paquete in dependencias.items():
        print(f"Verificando {nombre_paquete}...", end=" ")
        
        if verificar_libreria(nombre_import):
            print("[OK]")
            ya_instaladas.append(nombre_paquete)
        else:
            print("[FALTA]")
            if instalar_libreria(nombre_paquete, nombre_import):
                instalaciones_exitosas.append(nombre_paquete)
            else:
                errores.append(nombre_paquete)
    
    # Verificar PyAudio especialmente
    print("Verificando PyAudio...", end=" ")
    if verificar_libreria('pyaudio'):
        print("[OK]")
        ya_instaladas.append('PyAudio')
        pyaudio_instalado = True
    else:
        print("[FALTA]")
        if sys.platform == 'win32':
            if instalar_pyaudio_windows():
                instalaciones_exitosas.append('PyAudio')
                pyaudio_instalado = True
            else:
                errores.append('PyAudio')
        else:
            if instalar_libreria('pyaudio'):
                instalaciones_exitosas.append('PyAudio')
                pyaudio_instalado = True
            else:
                errores.append('PyAudio')
    
    # Resumen
    print()
    print("=" * 70)
    print("RESUMEN DE INSTALACION")
    print("=" * 70)
    print()
    
    if ya_instaladas:
        print(f"Ya instaladas ({len(ya_instaladas)}):")
        for lib in ya_instaladas:
            print(f"  - {lib}")
        print()
    
    if instalaciones_exitosas:
        print(f"Instaladas exitosamente ({len(instalaciones_exitosas)}):")
        for lib in instalaciones_exitosas:
            print(f"  - {lib}")
        print()
    
    if errores:
        print(f"Errores de instalacion ({len(errores)}):")
        for lib in errores:
            print(f"  - {lib}")
        print()
        print("ATENCION: Algunas librerias no se pudieron instalar.")
        print("Revisa los mensajes de error anteriores para mas detalles.")
        print()
        return False
    else:
        print("Todas las dependencias estan instaladas correctamente!")
        print()
        
        # Verificacion final
        print("Realizando verificacion final...")
        todas_ok = True
        
        for nombre_import in list(dependencias.keys()) + ['pyaudio']:
            if not verificar_libreria(nombre_import):
                print(f"  ERROR: {nombre_import} no esta disponible")
                todas_ok = False
        
        if todas_ok:
            print("  Verificacion exitosa!")
            print()
            print("=" * 70)
            print("LISTO PARA USAR")
            print("=" * 70)
            print()
            print("Ahora puedes ejecutar el sistema:")
            print("  python main.py")
            print()
            print("O probar los modulos individuales:")
            print("  python test_voz.py        - Prueba de audio")
            print("  python voz_a_texto.py     - Prueba de reconocimiento de voz")
            print("  python texto_a_voz.py     - Prueba de sintesis de voz")
            print("  python arduino.py         - Deteccion de Arduino")
            print("  python control_led.py     - Control de LED")
            print()
            return True
        else:
            print("  Algunos modulos no se pueden importar correctamente")
            return False


if __name__ == "__main__":
    try:
        exito = main()
        sys.exit(0 if exito else 1)
    except KeyboardInterrupt:
        print("\n\nInstalacion cancelada por el usuario")
        sys.exit(1)
    except Exception as e:
        print(f"\nError inesperado durante la instalacion: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
