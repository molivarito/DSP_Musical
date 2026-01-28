# Clase 02: Convolución y Espacios

## Hoja de Ruta
1. Teoría de la Convolución
2. Convolución Rápida
3. El Desafío Semanal

---

## 1. Teoría de la Convolución

### Definición Matemática
La operación fundamental de los sistemas lineales e invariantes en el tiempo (LTI).
$$ y[n] = (x * h)[n] = \sum_{k=-\infty}^{\infty} x[k]h[n-k] $$
- **x[k]:** La señal de entrada.
- **h[n-k]:** La respuesta al impulso, invertida y desplazada.
**Interpretación:** Cada muestra de entrada 'dispara' una copia escalada de la respuesta al impulso.

### Respuesta al Impulso (IR)
**La Huella Dactilar Acústica:** Si la entrada es un impulso unitario $\delta[n]$, la salida es $h[n]$. Una IR captura TODA la información lineal de un espacio o filtro:
- Reverberación de una iglesia.
- La resonancia de una caja de guitarra.
- Un filtro Low-Pass.

---

## 2. Convolución Rápida

### Teorema de la Convolución
La convolución en el tiempo es **multiplicación** en la frecuencia.
$$ x[n] * h[n] \iff X[k] \cdot H[k] $$
- Calcular en el dominio del tiempo: $O(N^2)$ (Lento).
- Calcular vía FFT: $O(N \log N)$ (Muy Rápido).
- `scipy.signal.fftconvolve` hace esto por ti.

---

## 3. El Desafío Semanal

### Task 02: Impossible Spaces
**Misión:** Usar convolución para poner tu voz en espacios que no existen físicamente (IRs creativas).

**Concepts in Action:**
- Cargar una IR no convencional (ej. sonido de morder una galleta).
- Realizar la convolución con `fftconvolve`.
- Normalizar el resultado para evitar clipping.
- Escuchar cómo la textura temporal de la IR se 'imprime' en la voz.
