# Recorridos y altura de un árbol · v1.0.0

Se validó en Magi el HEAD de producción `198e8b50db68d829c68496bcd470343d5e03d56b` en dev. El commit siguiente contiene únicamente este informe y los textos para revisión. Se obtiene su identificador con `git rev-parse HEAD`, ya que incluirlo en su propio contenido cambiaría el identificador.

## Medición

Se ejecutó `python3 src/arbol/arbol.py`. A tiene como hijos a B y C, mientras que B tiene a D y E. Se fijó F como hijo derecho de C para definir el inorden sin ambigüedad.

- Preorden · A B D E C F
- Inorden · D B E A C F
- Postorden · D E B F C A

Se obtuvieron 3 listas distintas de 6 nodos sin repeticiones. Se midió una altura de 3 niveles al contar los nodos del camino más largo desde A hasta una hoja, por ejemplo A, B y D. Al árbol vacío se le asignó altura cero.

## Verificación

Se generó el vídeo con `python3 -m src.arbol.render` desde la raíz, con Pillow, NumPy, Montserrat Variable de ~/.fonts y FFmpeg. Se utilizó Pillow para dibujar los fotogramas con las dependencias disponibles. Pygame figuraba como sugerencia. La composición original sintetizada por musica se ofrece bajo CC0 1.0.

- `python3 -m pytest -q` · 7 passed.
- MD5 de `video/arbol-recorridos-altura-9x16-v100.mp4` · `2638faf895ea9b7d7c8e2f140ce9e89a`.
- ffprobe · H.264, 1080 × 1920, 30/1 fps, 1350 fotogramas, 45,0 s. AAC mono, 48 000 Hz, 2111 tramas, 45,0 s.
- FFmpeg volumedetect sobre el AAC decodificado · media de −20,0 dB y máximo de −6,5 dB, sin recorte.

Se leyeron del MP4 el gancho a 0 s, el preorden a 6 s, el código a 22 s, la comparación a 30 s, la altura a 39 s y la tarjeta a 43,5 s. Se verificó el movimiento inicial por diferencias de píxeles y la igualdad de la portada con el fotograma 900. Se comprobaron los rótulos de los 1350 fotogramas durante su generación, incluido el inicio de la tarjeta en el fotograma 1260.

## Alcance y pendientes

Se redujo la letra de la pregunta para conservar el texto completo en una línea. Se separaron los resultados a los 36, 37,5 y 39 s para mostrar una cifra por plano.

Solo se dispone del remoto privado de Gitea. Se dejó un enlace relativo al código fuera del texto publicable para evitar difundir una dirección privada. Queda pendiente la URL pública del código para YouTube. El texto de X tiene 217 caracteres.

Los textos quedan sujetos a revisión de Francisco. No se programaron publicaciones. El SPEC reserva los crons al agente principal de publicación y no se dispone aquí de un mecanismo de carga de las cinco cuentas. Quedan pendientes las gestiones de Facebook y YouTube del 2 de marzo de 2027 a las 19:00 y de X a las 19:15, así como Instagram y Threads el 30 de marzo a las 19:00, hora de Ciudad de México. La salida prevista para las cinco redes es el 30 de marzo a las 19:00.
