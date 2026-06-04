import os
from dotenv import load_dotenv

# Cargamos las variables de entorno al inicio
load_dotenv()

# Variables globales siguiendo estándares de nombrado (mayúsculas)
APP_NAME = os.getenv("APP_NAME", "sin nombre")
APP_VERSION = os.getenv("APP_VERSION", "1.0")
# Convertimos el string del .env a un booleano real
DEBUG = os.getenv("DEBUG", "False") == "True"


def mostrar_config():
    """Muestra la configuración actual del sistema."""
    if DEBUG:
        print(f"[DEBUG] App: {APP_NAME} v{APP_VERSION}")
    else:
        print(f"App: {APP_NAME} v{APP_VERSION}")

    return {"app": APP_NAME, "version": APP_VERSION, "debug": DEBUG}


# Ejecución del programa
config = mostrar_config()
print(f"Configuración cargada: {len(config)} variables")


def calcular_promedio(notas):
    """
    Calcula el promedio de una lista de notas numéricas.

    Si la lista está vacía, la función retorna 0.0 para evitar errores de
    división por cero. Es capaz de procesar tanto números enteros como
    de punto flotante.
    """
    if not notas:
        return 0.0
    return sum(notas) / len(notas)
