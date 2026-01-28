# Clase 10: Modelado Físico: Karplus-Strong

## Hoja de Ruta
1. Simulando Cuerdas
2. El Desafío Semanal

---

## 1. Simulando Cuerdas

### El Algoritmo KS
Un modelo simplificado pero increíblemente realista de una cuerda pulsada.
**Noise Burst $\to$ Delay Line $\to$ LowPass Filter $\to$ Output**
1. Llenar un buffer con Ruido Blanco ('Pluck').
2. Reproducir el buffer.
3. Tomar la salida, filtrarla levemente (promedio) y re-inyectarla al inicio.

### Física Detrás
- **Delay $L$:** Largo de la cuerda ($f = f_s / L$).
- **Filtro LowPass:** Pérdida de energía. Los agudos se pierden más rápido (fricción del aire).
- **Resultado:** Empieza ruidoso, termina senoidal puro.

---

## 2. El Desafío Semanal

### Task 10: Magic String
**Misión:** Implementar el algoritmo Karplus-Strong para sintetizar una guitarra acústica.

**Concepts in Action:**
- Uso de Ring Buffers (Buffers circulares).
- Filtro de promediado simple $y[n] = 0.5(x[n] + x[n-1])$.
- Afinación precisa mediante interpolación del delay.
