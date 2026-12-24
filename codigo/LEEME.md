# Código de las frutinovelas

- `eng.py`: personajes (aspecto fijo). `base.py`: fondos y utilidades. `voces.py`: voces Kokoro y colores.
- `tts.py`, `render.py`, `mixlib.py`: voces, imagen y música/efectos (todo sintetizado, sin música de terceros).
- `capNN/`: guion (`story.py`), escenas (`scenes.py`; desde el Cap. 3 reutiliza fondos del Cap. 2), `mix.py` y `cover.py` de cada capítulo publicado.
- `cap01/`: Cap. 1 de La Pera Traicionada adaptado al motor común (regenerado el 2026-12-24 para el video largo).
- `largo/`: video largo horizontal con la historia completa (`titulos.py` para títulos y portada, `armar.sh` para unir los capítulos).

Requisitos: `pip install skia-python kokoro-onnx soundfile scipy`, ffmpeg, modelos `kokoro-v1.0.onnx` y `voices-v1.0.bin`
(kokoro-onnx, versión model-files-v1.0) y fuentes LilitaOne-Regular.ttf y Caveat.ttf (google/fonts) en la carpeta de trabajo.

    export PYTHONPATH=codigo:codigo/cap02
    python3 codigo/tts.py && python3 codigo/capNN/mix.py
    python3 codigo/render.py 0 99999 vid.mp4   # luego unir vid.mp4 + mix.wav con ffmpeg
    python3 codigo/capNN/cover.py
