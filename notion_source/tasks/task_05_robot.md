# Desafío Semanal 05: "Robot Voice"

> *"A veces, la ausencia de expresividad es la máxima expresividad."*

## Contexto Creativo
Desde el vocoder de Kraftwerk hasta el autotune duro de T-Pain, la "robotización" de la voz depende de eliminar las características naturales de la entonación y la fase. Tu objetivo es entrar al quirófano espectral (STFT) y lobotomizar una señal para convertirla en un androide.

## El Desafío (The Goal)
Debes implementar dos "hacks" espectrales sobre una Transformada de Fourier de Tiempo Corto (STFT) y resintetizar:
1. **Robotización:** Forzar rigurosamente la Fase a Cero.
2. **Whisperization (Susurro):** Destruir la estructura armónica reemplazando la Fase por Ruido Aleatorio.

## Instrucciones Técnicas
1. **Análisis STFT:** Implementa (o usa) la STFT con ventana Hann y hop size de $N/4$ o $N/2$. Obtén $X(m,k)$.
2. **Hack 1 (Robot):** Construye un nuevo espectro $Y_{rob}(m,k) = |X(m,k)| \cdot e^{j \cdot 0}$. Al hacer la fase cero en cada ventana, impones una periodicidad artificial a la tasa de frame, creando un tono monótono.
3. **Hack 2 (Whisper):** Construye $Y_{whisp}(m,k) = |X(m,k)| \cdot e^{j \cdot \text{rand}(0, 2\pi)}$. Esto difunde la energía de los armónicos, dejando solo el "color" (formantes) de la voz, simulando un susurro.
4. **Síntesis (ISTFT):** Invierte la transformación usando Overlap-Add. ¡Importante usar la ventana de síntesis correcta para cumplir COLA!

## Rúbrica de Showcase (30%)
- **Cool Factor (10%):** ¿Tu voz robótica suena como un Cylon o como un error de zoom? (Prueba distintos Hop Sizes).
- **Correctitud (10%):** ¿Hay clics entre ventanas? (Si hay clics, falló el Overlap-Add).
- **Explicación (10%):** Explicar por qué la fase cero suena como un tono constante.

## Material de Apoyo
- **Lectura:** DAFX Cap 8.
- **Tip:** Para "Robotización" extrema, usa un Hop Size pequeño igual al periodo de la nota que quieres que "cante" el robot.
