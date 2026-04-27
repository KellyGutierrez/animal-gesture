# Animal Gesture Recognition

Este proyecto es una aplicación de reconocimiento de gestos de mano que utiliza MediaPipe para detectar gestos específicos y mostrar imágenes de animales correspondientes en tiempo real a través de la cámara web.

## Características

- **Detección de gestos en tiempo real**: Utiliza la cámara web para capturar video y detectar gestos de mano.
- **Gestos soportados**:
  - ✌️ **PEACE** (Paz): Muestra una imagen de hamster.
  - 👍 **THUMBS_UP** (Pulgar arriba): Muestra una imagen de gato.
  - 🖐️ **OPEN_HAND** (Mano abierta): Muestra una imagen de gato2.
  - 🤲 **HANDS_HEAD** (Manos en la cabeza): Muestra una imagen de gato3.
  - ✊✊ **DOUBLE_FIST** (Doble puño): Muestra una imagen de hamster2.
  - 🤙 **LEFT_SHOCKER**: Muestra una imagen de gato4.
- **Interfaz visual**: Muestra el video de la cámara junto con la imagen del animal correspondiente al gesto detectado.
- **Congelación temporal**: La imagen se mantiene visible por 1 segundo después de detectar un gesto para una mejor visualización.

## Requisitos del Sistema

- **Python**: Versión 3.7 o superior.
- **Librerías de Python**:
  - `opencv-python` (OpenCV)
  - `mediapipe`
  - `numpy`
- **Hardware**: Cámara web funcional.

## Instalación

1. **Clona o descarga el repositorio**:
   ```bash
   git clone https://github.com/KellyGutierrez/animal-gesture.git
   cd animal-gesture
   ```

2. **Instala las dependencias**:
   ```bash
   pip install opencv-python mediapipe numpy
   ```

3. **Descarga el modelo de MediaPipe**:
   Ejecuta el script de descarga del modelo:
   ```bash
   python download_model.py
   ```
   Este script descargará automáticamente el archivo `hand_landmarker_lite.task` necesario para el reconocimiento de manos.

## Estructura del Proyecto

```
animal-gesture/
├── animal_gesture.py          # Script principal de la aplicación
├── download_model.py          # Script para descargar el modelo de MediaPipe
├── hand_landmarker_lite.task  # Modelo de MediaPipe (descargado automáticamente)
├── imagenes/                  # Carpeta con imágenes de animales
│   ├── gato.jpg
│   ├── gato2.jpg
│   ├── gato3.jpg
│   ├── gato4.jpg
│   ├── hamster.jpg
│   └── hamster2.jpg
└── README.md                  # Este archivo
```

## Uso

1. Asegúrate de que el modelo esté descargado (ver paso 3 de instalación).
2. Ejecuta la aplicación:
   ```bash
   python animal_gesture.py
   ```
3. Se abrirá una ventana mostrando el video de tu cámara web.
4. Realiza uno de los gestos soportados frente a la cámara.
5. La aplicación detectará el gesto y mostrará la imagen correspondiente del animal en el lado derecho de la pantalla.
6. Presiona 'q' para salir de la aplicación.

## Cómo Funciona

- La aplicación utiliza MediaPipe Hand Landmarker para detectar landmarks (puntos de referencia) en las manos.
- Analiza la posición de los dedos y la muñeca para identificar gestos específicos.
- Cada gesto está asociado con una imagen de animal que se muestra cuando se detecta.
- El sistema soporta gestos con una o dos manos, con prioridades definidas para gestos más complejos.

## Solución de Problemas

- **Error: "Falta hand_landmarker_lite.task"**: Ejecuta `python download_model.py` para descargar el modelo.
- **La cámara no se abre**: Verifica que tu cámara web esté conectada y no esté siendo usada por otra aplicación.
- **Gestos no se detectan**: Asegúrate de que tus manos estén bien iluminadas y visibles en el frame de la cámara.
- **Problemas de rendimiento**: Si la aplicación es lenta, reduce la resolución de la cámara en el código (líneas 325-330 en `animal_gesture.py`).

## Contribuciones

Si deseas contribuir al proyecto:
1. Haz un fork del repositorio.
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`).
3. Haz commit de tus cambios (`git commit -am 'Agrega nueva funcionalidad'`).
4. Push a la rama (`git push origin feature/nueva-funcionalidad`).
5. Abre un Pull Request.

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo LICENSE para más detalles.

## Créditos

- **MediaPipe**: Para el reconocimiento de gestos de mano.
- **OpenCV**: Para el procesamiento de video.
- Imágenes de animales: Proporcionadas en el proyecto.</content>
<parameter name="filePath">c:\Users\diaz-\OneDrive\Documentos\proyectos personales\README.md