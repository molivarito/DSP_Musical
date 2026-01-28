# Desafío Semanal 10: "Cuerda Mágica"

> *"Con solo ruido y un delay, invocas el espíritu de una guitarra."*

## Contexto Creativo
El algoritmo Karplus-Strong es legendario por su elegancia. Descubierto "por error" al depurar un wavetable, permite sintetizar cuerdas pulsadas (guitarras, bajos, arpas) con una eficiencia computacional absurda. Tu misión es crear un instrumento de cuerda "físicamente imposible" (ej. una cuerda de 10 metros de largo).

## El Desafío (The Goal)
Implementar el algoritmo **Karplus-Strong (KS)** básico:
1. Llenar un buffer de retardo con **Ruido Blanco** (la excitación o "pluck").
2. Reproducir el buffer cíclicamente.
3. En cada vuelta, filtrar la señal con un promedio simple ($0.5(x_n + x_{n-1})$) que actúa como Low-Pass.

El reto extra es modificar el algoritmo original para lograr **notas sostenidas largas** (el algoritmo original decae muy rápido en agudos).

## Instrucciones Técnicas
1. **Buffer Initialization:** El tamaño del buffer $N$ determina el Pitch: $f_0 \approx f_s / (N + 0.5)$.
2. **Feedback Loop:** `y[n] = 0.5 * (y[n-N] + y[n-(N+1)])`.
3. **Extension de Decay (Stretch):** Para que la nota dure más, cambia el filtro promedio por una combinación lineal con un parámetro de pérdida $\rho$:
   `y[n] = rho * 0.5 * (y[n-N] + y[n-(N+1)])` con $\rho \to 1.0$.
4. **Mecánica de Ejecución:** Crea una función que reciba una frecuencia MIDI y genere el sonido. ¡Toca una escala mayor!

## Rúbrica de Showcase (30%)
- **Cool Factor (10%):** ¿Suena como una guitarra de nylon o como un hit de tecno barato?
- **Correctitud (10%):** ¿Las notas están afinadas correctamente? (Ojo con el factor $+0.5$ del filtro).
- **Explicación (10%):** Explicar cómo el ruido blanco inicial se transforma en un tono periódico.

## Material de Apoyo
- **Lectura:** Paper original de Karplus & Strong (1983) o DAFX.
- **Tip:** Si inicializas el buffer con una onda cuadrada o triangular en vez de ruido, ¿qué instrumento simulas? (Piano vs Guitarra eléctrica).
