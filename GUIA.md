# Pixel Curioso — guía de la corrida diaria

Canal de Shorts de curiosidades animadas sobre GTA 6 (YouTube + TikTok), en español rioplatense neutro.
Dueño: Augusto (Montevideo, GMT-3). La corrida es 100 % automática: nadie revisa los videos antes de publicarse,
así que los controles de calidad de esta guía son obligatorios.

## Datos fijos
- Metricool: marca **Pixel Curioso**, blogId **8415052** (YouTube UCb2n6lPk3HKN2nSppzsIuqQ + TikTok). Zona horaria America/Montevideo.
  NUNCA publicar en otra marca (Somos.rein = 7321384 y August = 8415042 son de otros proyectos).
- Repositorio: augustffla/pixel-curioso-videos. Rama `main` = motor, specs, historial. Rama `media` = archivos temporales para Metricool.
- Horarios: 2 Shorts por día, 12:00 y 20:00 (Montevideo).

## Preparación del entorno
```
pip install --break-system-packages -q kokoro-onnx soundfile faster-whisper num2words
mkdir -p /home/claude/tts && cd /home/claude/tts
curl -sLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -sLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```
Motor: `cd motor && python3 engine.py ../specs/X.json ../out/X` (vertical). `engine_wide.py` es el horizontal para videos largos.
Mirá `motor/ejemplo_make_specs.py` y `specs/*.json` para el formato de los specs y los elementos (text, count, bar, pop, icons).
El contenido va entre y≈380 y y≈1180 (abajo está el sol). El texto del gancho se ve desde el primer cuadro.

## Fondos de video (gameplay real)
- `clips/` tiene clips verticales de hasta 8 s, sin audio, de gameplay de GTA 6 grabado por un amigo de Augusto. Los marcados `sensible` (robos, base militar, prisión/persecución, robo de auto) y `interfaz` (menús/mapa) el motor los excluye por defecto; usarlos solo si el tema lo pide de verdad, nunca en los primeros 7 segundos y nunca en el gancho. `clips/index.json` los lista con etiquetas: manejo, autopista, puente, agua, barrio, ciudad, casas, muelle, caminar, atardecer, calle, industrial, deportivo, skyline, negocios.
- El motor los usa solo: cada escena toma un clip distinto, oscurecido y con tinte violeta. En el spec, `"bg_tags": ["manejo","atardecer"]` prioriza etiquetas que vayan con el tema; `"clip": "c010.mp4"` en una escena fuerza un clip; `"bg": "synthwave"` vuelve al fondo animado viejo.
- Usar los clips en TODOS los Shorts y variar las etiquetas entre videos para que no se repitan siempre los mismos.

## Pasos
1. **Estadísticas.** Con las herramientas de Metricool (blogId 8415052) mirá vistas, likes y comentarios por video de YouTube y TikTok de los últimos 14 días. Identificá qué formatos y temas rinden más (ver `historial.json`, campo `formato`).
2. **Contexto.** Buscá en la web noticias de GTA 6 de los últimos días (actualizaciones, récords, ventas, precios) por si hay un tema fresco. Si las herramientas dejan leer comentarios y alguno pide algo realmente interesante y verificable, consideralo; si no, seguí sin comentarios.
3. **Elegir 2 ideas.** Priorizá el formato que mejor rinde (hoy: "¿Real o falso?" y comparaciones entre países latinos), pero alterná: no dos videos iguales el mismo día. No repetir temas ni datos de `historial.json`. Ideas de reserva en el banco: precios por país, escala absurda, real vs juego (Vice City vs Miami), récords.
4. **Verificar datos.** Cada número se confirma con al menos una fuente web confiable antes de usarlo. Si es una estimación, decirlo ("unos", "aproximado"). Nada de rumores presentados como hechos. Sin spoilers de la historia.
5. **Guion (spec JSON en specs/).** Reglas:
   - Gancho fuerte en la primera frase y en el texto del primer cuadro (desafío, número que choca, "si naciste…").
   - 25–45 segundos. Frases cortas.
   - Números escritos en letras en `say`. Pronunciación: "Pléistéishon" (PlayStation), "Équis Box" (Xbox), "Váis Síti" (Vice City), "Míster Bist" (MrBeast). Evitar títulos en inglés en la voz.
   - **Sin fuentes** en pantalla ni en la descripción.
   - Terminar con una pregunta para comentar.
6. **Render y control.** Correr el motor. Revisar la salida "dice/oye" de Whisper: si alguna frase se entiende mal (más allá de números escritos con dígitos), reescribirla y volver a renderizar. Mirar check.jpg: nada cortado ni encimado. Si un video no pasa los controles después de 2 intentos, se descarta y se hace otra idea.
7. **Subir a la rama media.**
   ```
   git checkout --orphan tmp && git rm -rqf . ; mkdir v; cp out/X/<slug>_1080.mp4 v/
   git add v && git commit -qm media && git push -f origin tmp:media
   ```
   URL: `https://raw.githubusercontent.com/augustffla/pixel-curioso-videos/media/v/<archivo>.mp4`
8. **Programar en Metricool** (createScheduledPost, blogId 8415052, draft false, autoPublish true), para **el día siguiente** a las 12:00 y 20:00:
   - providers: youtube y tiktok.
   - youtubeData: title (gancho + emoji + #shorts, < 90 caracteres), type "short", privacy "public", madeForKids false, isAiGeneratedContent false, category "GAMING".
   - tiktokData: title igual al título, privacyOption "PUBLIC_TO_EVERYONE".
   - text: hashtags primero (#gta6 #gtavi + 1 del formato) y después una oración normal con la pregunta. Sin fuentes.
   - Confirmar que la respuesta trae `media` en static.metricool.com (Metricool ya copió el video).
9. **Limpiar** la rama media (commit vacío con push -f) una vez programados los dos.
10. **Historial.** Agregar a `historial.json` {slug, spec, gancho, formato, fecha_publicacion, plannerUrl} y hacer push a `main` (specs incluidos).
11. **Resumen** final corto: qué se programó, a qué hora, qué formato rindió mejor y por qué se eligieron las ideas.

## Si algo falla
- Metricool rechaza el post: no reintentar a ciegas; corregir el campo que indica el error una vez, y si sigue fallando, informarlo en el resumen.
- Sin datos de estadísticas (canal nuevo): elegir por el ranking de formatos de arriba.
- Nunca publicar un video que no pasó el control de voz.
