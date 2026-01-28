# Clase 08: Síntesis Sustractiva y Chiptune

## Hoja de Ruta
1. Formas de Onda Primitivas
2. Chips de Sonido Retro
3. El Desafío Semanal

---

## 1. Formas de Onda Primitivas

### El Bloque Básico
- **Senoidal:** Pura, sin armónicos.
- **Cuadrada:** Solo armónicos impares ($1/n$). Sonido hueco/videojuego.
- **Diente de Sierra:** Todos los armónicos ($1/n$). Brillante, cuerda/metal.
- **Triangular:** Impares ($1/n^2$). Suave, casi flauta.

### Aliasing Digital
Si generamos matemáticamente una cuadrada perfecta, tiene armónicos infinitos. Al muestrear, los armónicos $> f_s/2$ se reflejan. Produce suciedad digital. En Chiptune 8-bit, ¡esto es deseado!

---

## 2. Chips de Sonido Retro

### NES APU (2A03)
La arquitectura de la Nintendo (1985):
- 2 Canales de Onda Cuadrada (Melodía).
- 1 Canal Triangular (Bajo).
- 1 Canal de Ruido (Percusión/Explosiones).
- 1 Canal DCM (Samples de baja calidad).
Limitaciones creativas estrictas.

---

## 3. El Desafío Semanal

### Task 08: Chiptune Hero
**Misión:** Sintetizar efectos de sonido icónicos (Moneda, Salto, Explosión) usando formas de onda primitivas.

**Concepts in Action:**
- Generación de Arrays con formas de onda (Square, Noise).
- Sweep de Frecuencia: Modular la frecuencia rápidamente para efectos de 'Salto'.
- Deterioro de bits (Bitcrushing) para autenticidad.
