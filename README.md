# 🎬 Cómo defender el proyecto ante el jurado — vídeo animado

Vídeo de animación en HTML puro (sin dependencias) con **voz de IA (TTS)** que resume el
documento *«Cómo defender el proyecto ante el jurado»* (Exporecerca, filtro WiFi con panal
metálico).

## ▶️ Cómo verlo

Abre **[`index.html`](index.html)** — es un único archivo autocontenido: el audio de la
narración va incrustado en base64, así que funciona con doble clic en cualquier navegador,
sin servidor ni internet.

- 13 escenas animadas sincronizadas con la narración (~5 min)
- Voz TTS de IA: Microsoft Edge Neural `es-ES-ElviraNeural` (y `en-US-AriaNeural` para la escena en inglés)
- Controles: play/pausa, escena anterior/siguiente, barra de progreso (clicable), puntos de escena, pantalla completa
- Subtítulos breves por escena

## 📚 Escenas

1. **Portada** — 10 minutos, 4 personas, 1 idea
2. **La idea esencial** — un hueco deja pasar una onda solo si cabe
3. **La pregunta** — ¿por qué el mismo metal frena unas ondas y deja pasar otras? (123 mm vs 58 mm)
4. **Caja y tubos** — frontera a = λ/2 (61/29 mm), onda evanescente (0,59 dB/mm)
5. **Los números de memoria** — las 8 cifras clave del documento
6. **Rejilla de alambre** — polarización, ley de Malus, tres rejillas (0,25·P₀)
7. **El edificio** — panal de 41 mm, selectividad ≈ 20 dB, límites honestos
8. **Estructura de 10 minutos** — reparto por personas y minutos
9. **Cómo enseñar los datos** — 4 gráficas y 5 hábitos
10. **Preguntas del jurado** — idea primero, dato después
11. **La defensa en inglés** — resumen de 1 minuto y vocabulario
12. **Errores que hay que evitar** — los 8 errores clásicos
13. **Ensayos y plan B** — los 5 ensayos y el cierre

## 🔧 Regenerar (opcional)

```bash
pip install edge-tts
python3 build/generate_tts.py   # regenera audio/ con edge-tts
python3 build/build.py          # reconstruye index.html incrustando el audio
```

- `build/narration.json` — textos de la narración (edítalos y regenera)
- `build/template.html` — plantilla con las animaciones
- `audio/` — los MP3 generados (fuente de los incrustados en `index.html`)

## ✏️ Personalizar

- Cambiar la voz: `VOICE_ES` / `VOICE_EN` en `build/generate_tts.py`
  (lista de voces: `python3 -m edge_tts --list-voices`)
- Velocidad: parámetro `rate` en el mismo archivo
- Añadir/editar escenas: `build/narration.json` + `build/template.html`, y `python3 build/build.py`

## 📄 Fuente

`documento-fuente.docx` — el documento original del que se extrajo todo el contenido.
