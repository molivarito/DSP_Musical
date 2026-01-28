# Desafío Semanal 02: "Espacios Imposibles"

> *"Si el mundo es una respuesta al impulso, ¿cómo suena el interior de una botella de Coca-Cola?"*

## Contexto Creativo
Ya no te interesan las salas de concierto perfectas de Viena o Boston. Quieres que tu música suene como si estuviera atrapada en espacios claustrofóbicos, metálicos o surrealistas. Tu misión es capturar (o sintetizar) la "firma acústica" de un objeto cotidiano y transportar una grabación de voz seca a ese interior.

## El Desafío (The Goal)
Debes obtener una **Respuesta al Impulso (IR)** de un espacio NO convencional (ej. una olla, un tubo de PVC largo, debajo de tu cama, o una IR sintética diseñada matemáticamente) y aplicar **reverberación por convolución** a un track seco.
El resultado debe evocar claramente la materialidad del espacio elegido.

## Instrucciones Técnicas
1. **Captura de IR (Opción A - Grabación):**
   - Genera un "impulso" acústico (palmada fuerte, globo explotando) dentro del objeto/espacio.
   - Grábalo con la mejor calidad posible (¡cuidado con el clipping!).
   - Recorta el silencio inicial para que el ataque sea inmediato.
2. **Síntesis de IR (Opción B - Matemática):**
   - Genera ruido blanco y aplícale una envolvente exponencial decreciente que filtre frecuencias agudas más rápido que las graves (simulación de aire/material).
3. **Convolución:**
   - Implementa la convolución en el dominio de la frecuencia: $\mathcal{F}^{-1}\{ \mathcal{F}\{x\} \cdot \mathcal{F}\{h\} \}$.
   - Usa `scipy.signal.fftconvolve` para eficiencia.
4. **Mix:** Implementa un control "Dry/Wet" para mezclar la señal original con la reverberada.

## Rúbrica de Showcase (30%)
- **Cool Factor (10%):** ¿Qué tan inusual es el espacio? (Puntos extra por IRs grabadas físicamente en lugares raros).
- **Correctitud (10%):** ¿La convolución suena natural o hay artefactos de wrap-around circular? (Recuerda Zero-Padding si usas FFT manual).
- **Explicación (10%):** Mostrar la foto del objeto/lugar donde grabaste la IR.

## Material de Apoyo
- **Teoría:** Teorema de la Convolución y Sistemas LTI.
- **Tip:** Si tu IR tiene mucho ruido de fondo, usa un `fade-out` al final para que no ensucie la mezcla.
