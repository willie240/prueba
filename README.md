# Chat en Python

Esta carpeta contiene un ejemplo básico de chat en Python con varias versiones.

## Requisitos

- Python 3.x

## Opción 1: aplicación web tipo chatbot

1. Ejecuta:
   ```bash
   python app.py
   ```
2. Abre tu navegador en:
   ```text
   http://127.0.0.1:5000
   ```

## Opción 2: interfaz visual de escritorio

1. Inicia el servidor:
   ```bash
   python server.py
   ```
2. En otra terminal ejecuta la interfaz:
   ```bash
   python chat_gui.py
   ```
3. Repite el paso anterior para abrir más ventanas del chat.

## Opción 3: modo consola

1. Abre una terminal en esta carpeta.
2. Inicia el servidor:
   ```bash
   python server.py
   ```
3. Abre otra terminal y ejecuta el cliente:
   ```bash
   python client.py
   ```
4. Repite el paso anterior para abrir más clientes.

## Uso

- En la web, escribe un mensaje y presiona Enter o el botón Enviar.
- En consola, usa /salir para cerrar la sesión.
