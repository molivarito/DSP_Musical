# Clase 09: Síntesis FM (Frecuencia Modulada)

## Hoja de Ruta
1. Teoría FM
2. El Desafío Semanal

---

## 1. Teoría FM

### La Fórmula de Chowning
Modular la frecuencia de un oscilador con otro oscilador.
$$ y(t) = A \sin(2\pi f_c t + I \sin(2\pi f_m t)) $$
- **Carrier ($f_c$):** Tono base.
- **Modulator ($f_m$):** Define el timbre.
- **Index ($I$):** Cantidad de armónicos (Brillo).

### Bandas Laterales (Sidebands)
Aparecen frecuencias en $f_c \pm k \cdot f_m$.
**Regla de Oro:**
- $f_c / f_m$ Racional (1:2, 2:1) $\to$ Sonido Armónico (Clarinete, Oboe).
- $f_c / f_m$ Irracional ($1:\sqrt{2}$) $\to$ Inarmónico (Campanas, Gongs).

---

## 2. El Desafío Semanal

### Task 09: Metallic Textures
**Misión:** Diseñar sonidos metálicos complejos (Campanas, Drones) usando FM simple.

**Concepts in Action:**
- Implementar la ecuación FM en vectores de tiempo.
- Envolventes separadas para Amplitud e Índice de Modulación (Dinámica tímbrica).
- Exploración de ratios inarmónicos.
