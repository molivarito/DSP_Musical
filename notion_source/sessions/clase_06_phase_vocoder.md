# Clase 06: Phase Vocoder & Time Stretching

## Hoja de Ruta
1. El Problema del Tiempo
2. Fase Desenvuelta
3. El Desafío Semanal

---

## 1. El Problema del Tiempo

### Time Stretching
Objetivo: Cambiar la duración sin cambiar el tono (Pitch).
**Método Naive (Mal):** Repetir frames de STFT.
- Problema: Discontinuidad de fase en los bordes.
- Resultado: 'Phasiness', sonido metálico y reverberante.

### La Solución
Debemos calcular la **Frecuencia Instantánea** y propagar la fase correctamente para el nuevo tiempo.

---

## 2. Fase Desenvuelta

### Phase Unwrapping
La fase salta entre $-\pi$ y $\pi$. Para interpolar, necesitamos la diferencia real:
$$ \Delta \phi = \text{princ}(\phi_{curr} - \phi_{prev} - \Omega_{esperada}) $$
- $\Omega_{esperada}$: El avance de fase natural de ese bin.
Si corregimos esto, mantenemos la coherencia de la onda al estirar el tiempo.

---

## 3. El Desafío Semanal

### Task 06: Slow-Motion Speech
**Misión:** Implementar un Time-Stretcher extremo (400%) para convertir voz en texturas ambientales.

**Concepts in Action:**
- Calculo de diferencias de fase entre frames sucesivos.
- Acumulación de fase para síntesis (Phase Integration).
- Estética 'PaulStretch': Sonidos etéreos y congelados.
