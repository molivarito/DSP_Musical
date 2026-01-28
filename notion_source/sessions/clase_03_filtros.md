# Clase 03: Filtros LTI y Efectos Dinámicos

## Hoja de Ruta
1. Filtros Digitales
2. Filtros Variantes en el Tiempo
3. El Desafío Semanal

---

## 1. Filtros Digitales

### La Ecuación en Diferencias
Un filtro digital se define recursivamente:
$$ y[n] = \sum_{k=0}^{M} b_k x[n-k] - \sum_{l=1}^{N} a_l y[n-l] $$
- **FIR ($a_l=0$):** Solo 'feedforward'. Respuesta finita. Siempre estables.
- **IIR ($a_l \neq 0$):** Con 'feedback'. Respuesta infinita. Más eficientes pero riesgo de inestabilidad.

### Resonancia (Polos)
La ubicación de los **Polos** en el plano complejo $z$ determina la resonancia.
- Polo cerca del círculo unitario $\to$ Resonancia fuerte (pico espectral).
- Polo fuera del círculo $\to$ El filtro explota (inestable).
Al mover los polos, cambiamos el timbre dinámicamente.

---

## 2. Filtros Variantes en el Tiempo

### El Efecto Wah-Wah
Un filtro Pasa-Banda con frecuencia central $f_c$ variable.
- **LFO Wah:** $f_c$ oscila automáticamente (senoide).
- **Auto-Wah:** $f_c$ sigue la amplitud de la señal (Envelope Follower).

### Envelope Follower
¿Cómo medimos el volumen instantáneo?
$$ y_{env}[n] = |x[n]| + \alpha \cdot y_{env}[n-1] $$
- $\alpha \approx 0.99$: Memoria del sistema.
- Funciona como un rectificador + filtro Low-Pass muy suave.
Resultado: Una señal de control suave que sigue el volumen.

---

## 3. El Desafío Semanal

### Task 03: Auto-Wah Funk
**Misión:** Construir un pedal de Wah que reaccione automáticamente a la intensidad de tu interpretación.

**Concepts in Action:**
- Implementar el Seguidor de Envolvente (Envelope Follower).
- Mapear la amplitud (0 a 1) a frecuencia (ej. 500Hz a 3000Hz).
- Calcular coeficientes de un filtro Biquad frame a frame.
