# Código de las frutinovelas

- `eng.py`: personajes (aspecto fijo). `base.py`: fondos y utilidades. `voces.py`: voces Kokoro y colores.
- `tts.py`, `render.py`, `mixlib.py`: voces, imagen y música/efectos (todo sintetizado, sin música de terceros).
- `capNN/`: guion (`story.py`), escenas (`scenes.py`; desde el Cap. 3 reutiliza fondos del Cap. 2), `mix.py` y `cover.py` de cada capítulo publicado.
- `cap01/`: Cap. 1 de La Pera Traicionada adaptado al motor común (regenerado el 2026-12-24 para el video largo).
- `vr01/` ... (vr04 añade el camerino, la taza de té, el maletín y el frasco de ají; `vr04/rasp.py` pone la voz ronca: correrlo después de tts.py): capítulos de **La Voz Robada** (serie desde el 2026-12-25; `vrNN` = capítulo NN). Personajes nuevos en `eng.py` (`mora`, `tomate`, `granada`, `maracuya`) y voces en `voces.py` (MORA, TOMÁS, GIANNA, MARACUYÁ). Usar `PYTHONPATH=codigo:codigo/vrNN`.
- `vr05/`: Cap. 5 (canasta, guitarrita, contrato, registro con sello, jaula dorada, manos del pacto, recuerdo en sepia). Gianna joven: `char('granada',...,variant='calle')` (pañoleta roja y vestido azul, en `eng.py`). Voz ronca: `vr05/rasp.py` (cada capítulo usa su propia copia para leer su `story.py`).
- `vr06/`: Cap. 6 (letrero GRAN FINAL, luz EN VIVO, cámaras de TV, cabina de sonido `booth_bg`, consola con palanca MIC `console`, cable cortado, parlantes, micrófono apagado `micoff`). En la cabina usar cam con fy≈1450 para que el letrero GIANNA de la ventana no choque con el rótulo superior.
- `vr07/`: Cap. 7 (final): trofeo, escoba, taquilla de boletos, sello ANULADO, cable enredado, corazones y frutas del FIN. Voz grabada por parlantes: lista RADIO en `story.py` y correr `vr07/radio.py` después de tts.py.
- `largo/titulos_vr.py` y `largo/armar_vr.sh`: video largo de La Voz Robada (`PYTHONPATH=codigo:codigo/vr07`).
- `np01/` ...: capítulos de **La Naranja Prohibida** (serie desde el 2027-01-01; `npNN` = capítulo NN). Personajes nuevos en `eng.py` (`naranja` = Clara, `banano` = Bruno, `toronja` = Tía Toronja con variant `lentes`, `naranjo` = Don Naranjo) y voces en `voces.py` (CLARA, BRUNO, TORONJA, DON NARANJO). Fondos en `np01/scenes.py` (valle, orilla con el puente viejo, juguera y sus ruinas, casa de los Naranja). Usar `PYTHONPATH=codigo:codigo/npNN`.
- `largo/`: video largo horizontal con la historia completa (`titulos.py` para títulos y portada, `armar.sh` para unir los capítulos).

Requisitos: `pip install skia-python kokoro-onnx soundfile scipy`, ffmpeg, modelos `kokoro-v1.0.onnx` y `voices-v1.0.bin`
(kokoro-onnx, versión model-files-v1.0) y fuentes LilitaOne-Regular.ttf y Caveat.ttf (google/fonts) en la carpeta de trabajo.

    export PYTHONPATH=codigo:codigo/cap02
    python3 codigo/tts.py && python3 codigo/capNN/mix.py
    python3 codigo/render.py 0 99999 vid.mp4   # luego unir vid.mp4 + mix.wav con ffmpeg
    python3 codigo/capNN/cover.py
