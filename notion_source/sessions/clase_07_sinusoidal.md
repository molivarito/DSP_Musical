# Clase 07: Modelado Sinusoidal (Spectral Modelling)

## Hoja de Ruta
1. Más allá de los Bins
2. Modelo SMS (Serra)
3. El Desafío Semanal

---

## 1. Más allá de los Bins

### Picos vs Bins
La STFT es una rejilla fija. Los instrumentos reales tienen frecuencias que no caen exacto en un bin.
**Sinusoidal Modeling:**
- Encontrar los **Picos** locales en la magnitud.
- Interpolar parabólicamente para hallar frecuencia exacta.

### Tracking (McAulay-Quatieri)
Conectar los picos de un frame al siguiente para formar **Trajectorias** (Partials).
- Nace y muere un parcial ("Birth/Death").
- Permite manipulación elástica total.

---

## 2. Modelo SMS (Serra)

### Sines + Residual
Todo sonido se puede modelar como:
$$ x(t) = \sum A_k(t)\cos(\phi_k(t)) + e(t) $$
- **Parte Determinista:** Senoides (Armónicos).
- **Parte Estocástica (Residual):** Ruido (Soplo, arco, fricción).

---

## 3. El Desafío Semanal

### Task 07: The Morph
**Misión:** Realizar un 'Morphing' híbrido entre dos instrumentos (ej. Oboe transformándose en Voz).

**Concepts in Action:**
- Análisis de picos espectrales.
- Interpolación de parámetros: $f_{mix} = \alpha f_1 + (1-\alpha) f_2$.
- Resíntesis aditiva (suma de senoides) 'banco de osciladores'.
