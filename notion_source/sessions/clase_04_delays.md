# Clase 04: Delays, Ecos y Feedback

## Hoja de Ruta
1. Líneas de Retardo
2. El Genero Dub
3. El Desafío Semanal

---

## 1. Líneas de Retardo

### Delay Simple vs Feedback Delay
- **Delay Simple:** $y[n] = x[n-D]$
- **Feedback Delay (Eco):** $y[n] = x[n] + g \cdot y[n-D]$
    - $D$: Tiempo de retardo en muestras ($ms \times f_s$).
    - $g$: Ganancia de feedback ($< 1$ para estabilidad).
    - Produce una serie infinita de ecos que decaen.

### Filtro Peine (Comb Filter)
En frecuencia, sumar una señal con su versión retardada cancela ciertas frecuencias:
- Se crean 'notch' (valles) periódicos.
- Sonido metálico característico.
- Base de Flangers y Chorus (cuando $D$ varía).

---

## 2. El Genero Dub

### Estética del Dub
El estudio como instrumento (King Tubby, Lee Perry).
**La Técnica:** Insertar una consola entera en el bucle de feedback del delay.
- Saturación (Tape Distorsion).
- EQ (Cortar bajos/altos en cada repetición).
- Spring Reverb en el eco.

---

## 3. El Desafío Semanal

### Task 04: The Dub Echo
**Misión:** Crear una unidad de eco saturada y caótica, emulando la saturación de cinta.

**Concepts in Action:**
- Buffer Circular: Escribir en índice $n$, leer en $n-D$.
- Feedback saturado: Insertar $\tanh(\cdot)$ en el lazo para evitar explosión digital.
- Pitch Shifting: Cambiar la velocidad de lectura simulando la física de la cinta.
