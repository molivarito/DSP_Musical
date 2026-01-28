# Desafío Semanal 06: "Slow-Motion Speech"

> *"Congelar el tiempo sin bajar la tonalidad. El sueño de todo director de cine."*

## Contexto Creativo
Quieres crear una atmósfera onírica para una película. Necesitas que una frase famosa (ej. "I have a dream") dure 20 segundos en lugar de 3, pero que la voz no se convierta en un monstruo grave (como pasaría si simplemente bajaras el samplerate). Buscas una textura "etérea" y "congelada".

## El Desafío (The Goal)
Debes implementar un **Phase Vocoder** para realizar Time-Stretching con un factor de $\alpha = 4.0$ (400% de duración).
El reto no es solo usar la librería, sino entender los artefactos: ¿Qué pasa con la "coherencia de fase"? ¿Suena metálico ("phasiness")?

## Instrucciones Técnicas
1. **Hop Analysis vs Synthesis:** Define un hop de análisis $R_a$ y un hop de síntesis $R_s = \alpha \cdot R_a$.
2. **Phase Unwrapping:** Para cada bin $k$, calcula la diferencia de fase entre frames consecutivos: $\Delta \phi = \phi_m - \phi_{m-1}$.
3. **Frecuencia Instantánea:** Ajusta esa diferencia para eliminar el salto esperado por el hop size, obteniendo la desviación de frecuencia real.
4. **Phase Propagation:** Acumula esas diferencias escaladas por el factor de estiramiento para generar la nueva fase de síntesis $\phi'_m$.
5. **Síntesis:** Combina Magnitud original + Fase nueva e invierte (ISTFT).

## Rúbrica de Showcase (30%)
- **Cool Factor (10%):** ¿Lograste esa textura "Paulstretch" (suave, eterna)? (Prueba usar ventanas muy largas).
- **Correctitud (10%):** ¿Se mantiene el pitch original o hubo deriva?
- **Explicación (10%):** Explicar el concepto de "Phase Unwrapping" en tus propias palabras.

## Material de Apoyo
- **Lectura:** SASP Cap 10 / DAFX Cap 7.
- **Tip:** Si usas una ventana muy larga ($N=4096$ o más), el estiramiento suena más "ambient" y menos "metálico" para factores grandes.
