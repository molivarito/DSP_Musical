# Desafío Semanal 04: "Dub Echo Machine"

> *"El eco infinito no existe en la física, pero sí en Jamaica (y en tu código)."*

## Contexto Creativo
King Tubby y Lee "Scratch" Perry inventaron el Dub abusando de sus equipos. Tomaban un eco (delay) y reinyectaban la salida a la entrada (feedback), pero pasándola por un filtro y saturándola. El resultado es un eco que no solo se repite, sino que se transforma: se oscurece y distorsiona con cada repetición hasta convertirse en una atmósfera densa.

## El Desafío (The Goal)
Debes construir un **Tape Delay Emulador** que incluya tres elementos clave en el lazo de realimentación (feedback loop):
1. **Delay Line:** Retardo variable (con interpolación si quieres modular el tiempo).
2. **Filtro (Tone):** Un filtro Pasa-Bajos o Pasa-Altos que "desgaste" las repeticiones.
3. **Saturador (Dirt):** Una función no lineal (ej. `tanh`) que comprima y distorsione el sonido si el volumen crece demasiado.

¡Cuidado con la auto-oscilación! Ahí es donde ocurre la magia (y donde se rompen los parlantes).

## Instrucciones Técnicas
La ecuación en diferencias del sistema es:
$$ y[n] = x[n] + x_{fb}[n] $$
Donde la señal de feedback $x_{fb}[n]$ se calcula procesando la salida retardada $y[n-D]$:
$$ x_{fb}[n] = \text{Saturate}\left( G \cdot \text{Filter}( y[n-D] ) \right) $$

- $G$: Ganancia de feedback (prueba valores $>1.0$ gracias al saturador).
- Implementa un buffer circular para la línea de retardo.
- Usa una función de saturación suave como $f(x) = \tanh(x)$ o un hard clipper controlado.

## Rúbrica de Showcase (30%)
- **Cool Factor (10%):** ¿Logras llevar el delay al borde de la oscilación y controlarlo musicalmente?
- **Correctitud (10%):** Implementación correcta del buffer circular (sin clicks al dar la vuelta).
- **Explicación (10%):** Demo en vivo moviendo el feedback para generar una "explosión de dub" controlada.

## Material de Apoyo
- **Lectura:** DAFX, Cap 3 (Delays) y Sección de Efectos de Cinta.
- **Tip:** Si filtras los agudos en cada repetición (LFP), el eco se aleja y se siente más "analógico".
