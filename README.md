# Gestor de Notas Pro

Este proyecto es un gestor de notas ligero desarrollado en Python, diseñado para entornos de desarrollo y producción, con un enfoque en buenas prácticas de configuración y despliegue.

## 🚀 Características
- Gestión de configuración mediante variables de entorno (`.env`).
- Modo de depuración ajustable (Debug).
- Soporte para entornos de desarrollo y producción.
- Base de datos persistente mediante SQLite.

## 📋 Requisitos previos
- Python 3.x
- `pip` (gestor de paquetes de Python)

## 🛠 Instalación

1. Clona este repositorio:
   ```bash
   git clone <url-de-tu-repositorio>
   cd prep-examen

## Configuración
Crea un archivo `.env` en la raíz de tu proyecto siguiendo este ejemplo:

```env
# Ejemplo de configuración
APP_NAME=nombre_de_tu_app
APP_VERSION=1.0
DEBUG=False