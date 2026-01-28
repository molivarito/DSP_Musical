# Desafío Semanal 03: "Auto-Wah Funk"

> *"El bajo no tiene suficiente groove si el filtro está quieto. ¡Dale movimiento!"*

## Contexto Creativo
Estás en una sesión de grabación de Funk en los 70s. El guitarrista olvidó su pedal CryBaby, pero tú eres el ingeniero y tienes un computador del futuro. Tu misión es construir un efecto que reaccione a la intensidad de la interpretación: si toca suave, el sonido es opaco; si golpea fuerte, el filtro se abre y "muerde" (Wah!).

## El Desafío (The Goal)
Debes implementar un **Envelope Follower** (Seguidor de Envolvente) que detecte la amplitud instantánea de la señal y usar ese valor para modular la **Frecuencia de Corte ($f_c$)** de un filtro Pasa-Bajos (Low-Pass) digital.
El resultado debe ser el clásico sonido "wacka-wacka" percusivo.

## Instrucciones Técnicas
1. **Envelope Follower:** Implementa un detector de picos simple con tiempos de ataque y liberación:
   $$ y_{env}[n] = \begin{cases} \alpha_{att} \cdot y_{env}[n-1] + (1-\alpha_{att}) \cdot |x[n]| & \text{si } |x[n]| > y_{env}[n-1] \\ \alpha_{rel} \cdot y_{env}[n-1] + (1-\alpha_{rel}) \cdot |x[n]| & \text{si } |x[n]| \le y_{env}[n-1] \end{cases} $$
   Sintoniza los coeficientes $\alpha$ para que siga el ritmo sin ser demasiado nervioso (ripple) ni demasiado lento.
2. **Mapeo:** Convierte la señal de envolvente $y_{env}[n]$ (que va de 0 a 1) a un rango de frecuencias adecuado (ej. de 200 Hz a 3000 Hz).
3. **Filtro Variable:** Diseña un filtro IIR de primer orden o un Biquad (RBJ) cuyos coeficientes se actualicen en cada muestra $n$ (o cada bloque pequeño de muestras) según la nueva $f_c[n]$.
4. **Test:** Aplícalo a una pista de guitarra, bajo o clavinet.

## Rúbrica de Showcase (30%)
- **Cool Factor (10%):** ¿El efecto tiene "groove"? ¿Responde musicalmente a la dinámica?
- **Correctitud (10%):** ¿El filtro es estable al cambiar coeficientes? (Si "explota", revisa tu rango de frecuencias).
- **Explicación (10%):** Mostrar gráfica de la Envolvente detectada superpuesta a la forma de onda.

## Material de Apoyo
- **Lectura:** Zölzer, DAFX, Cap 2 (Filtros) y Cap 4 (Control Dinámico).
- **Tip:** Un filtro de estado variable (State Variable Filter) digital suele ser más estable para modulación rápida que un Biquad forma directa II.
