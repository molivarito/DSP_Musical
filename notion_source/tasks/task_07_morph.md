# Desafío Semanal 07: "The Morph"

> *"¿Cómo suena el hijo de un Oboe y un Violonchelo?"*

## Contexto Creativo
El Morphing es una técnica de síntesis que permite transicionar suavemente entre dos timbres distintos. No es un simple "crossfade" de volumen, sino una transformación de las propiedades físicas del sonido (frecuencias y amplitudes de sus parciales). Tu misión es crear un mutante sonoro.

## El Desafío (The Goal)
Debes realizar un **Morphing Espectral** entre dos sonidos instrumentales:
1. Extraer las trayectorias de los parciales (Sines) de ambos sonidos.
2. Interpolar linealmente sus frecuencias y amplitudes.
3. Resintetizar el sonido resultante usando síntesis aditiva.

## Instrucciones Técnicas
1. **Peak Detection & Tracking:** Identifica los picos más fuertes en cada frame de ambos sonidos. Debes tener el mismo número de parciales en ambos (ej. los 20 más fuertes).
2. **Mapeo:** Asegúrate de que el Partial 1 del Sonido A se mapee al Partial 1 del Sonido B, y así sucesivamente.
3. **Interpolación:** Define un factor de mezcla $\alpha \in [0, 1]$.
   - $f_{out} = (1-\alpha) f_A + \alpha f_B$
   - $A_{out} = (1-\alpha) A_A + \alpha A_B$
4. **Síntesis Aditiva:** Suma los osciladores: $s[n] = \sum A_{out,k} \cos(\Phi_{out,k}[n])$.
5. **Bonus:** Haz que $\alpha$ varie en el tiempo (envolvente) para que el sonido empiece como A y termine como B.

## Rúbrica de Showcase (30%)
- **Cool Factor (10%):** ¿La transición es suave o se escuchan saltos y artefactos?
- **Correctitud (10%):** ¿Se usó síntesis aditiva real o fue un crossfade de audio crudo?
- **Explicación (10%):** Explicar por qué es difícil mapear parciales si los instrumentos tienen distinto número de armónicos.

## Material de Apoyo
- **Lectura:** SMS (Serra & Smith, 1990).
- **Recurso:** Librería `sms-tools` (opcional) para inspiración.
