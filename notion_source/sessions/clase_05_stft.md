# Clase 05: Análisis Espectral: La STFT

## Hoja de Ruta
1. Transformada de Tiempo Corto (STFT)
2. Manipulación de Fase
3. El Desafío Semanal

---

## 1. Transformada de Tiempo Corto (STFT)

### Definición STFT
La FFT asume señales eternas. Para música, necesitamos 'ventanas'.
$$ X(m,k) = \sum_{n=0}^{N-1} x[n+mR] \cdot w[n] \cdot e^{-j 2\pi k n / N} $$
- **w[n]:** Ventana (Hann, Hamming) para suavizar bordes.
- **R (Hop):** Salto entre ventanas (ej. N/2 o N/4).
- Resultado: Una matriz compleja (Tiempo x Frecuencia).

### Reconstrucción (Overlap-Add)
Para volver al tiempo sin distorsión, las ventanas deben sumar constante:
$$ \sum_{m} w[n-mR] = C $$
**Ejemplo:** Ventana Hann con 50% de Overlap es perfecta.

---

## 2. Manipulación de Fase

### Magnitud vs Fase
$X(m,k) = |X| \cdot e^{j\phi}$
- **Magnitud:** Cuánta energía hay en esa frecuencia.
- **Fase:** Dónde empieza la onda. (Crucial para el tiempo y transientes).

### Creative Phases
- **Fase Cero:** Alineamos todos los cosenos. Suena metálico/robótico ('Robotization').
- **Fase Aleatoria:** Desordenamos el tiempo. Suena a susurro suave ('Whisperization').

---

## 3. El Desafío Semanal

### Task 05: Robot Voice
**Misión:** Implementar un procesador STFT que destruya la información de fase para crear voces artificiales.

**Concepts in Action:**
- Calcular STFT con `scipy.signal.stft`.
- Separar Magnitud y Fase (`np.abs`, `np.angle`).
- Forzar nueva fase (0 o Random) y reconstruir con `istft`.
- Observar la importancia de la condición COLA.
