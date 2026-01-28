# Desafío Semanal 12: "Neural Style Transfer" (Bonus)

> *"Cuando las redes neuronales sueñan con ovejas eléctricas, ¿cómo suenan?"*

## Contexto Creativo
El "Style Transfer" revolucionó la imagen (pinta tu foto como Van Gogh). En audio, esto es el Santo Grial: hacer que tu voz suene como un violín, no solo en pitch, sino en textura y articulación. Usaremos Deep Learning para lograr este timbre transfer.

## El Desafío (The Goal)
Tu misión es utilizar un modelo pre-entrenado (ej. RAVE o DDSP) para realizar **Timbre Transfer**:
1. Tomar una señal de control (tu voz haciendo beatbox o tarareando).
2. Pasarla por un modelo entrenado con horas de audio de otro dominio (ej. Orquesta, Batería, Saxofón).
3. Generar una salida donde la red "alucina" el sonido objetivo guiado por tu input.

## Instrucciones Técnicas
1. **Setup:** Instala `torch` y la librería `rave` (IRCAM) o `ddsp` (Magenta). Se recomienda usar Google Colab si no tienes GPU.
2. **Inferencia:** Carga un checkpoint pre-entrenado (ej. `vintage_drum_machine`).
3. **Latent Walk:** Pasa tu audio de entrada al Encoder para obtener el vector latente $z$. Luego, pasa ese $z$ al Decoder del modelo.
4. **Variación:** Intenta modificar el vector latente $z$ antes de decodificar (ej. sumarle ruido) y observa cómo se degrada la reconstrucción.

## Rúbrica de Showcase (30%)
- **Cool Factor (10%):** Beatbox "neuronal" transformado en batería realista.
- **Correctitud (10%):** ¿Lograste configurar el entorno y correr la inferencia sin errores?
- **Explicación (10%):** Explicar intuitivamente qué es el "Espacio Latente".

## Material de Apoyo
- **Repo:** [RAVE - Realtime Audio Variational autoEncoder](https://github.com/v7labs/rave)
- **Lectura:** Paper de RAVE (Caillon et al. 2021).
