# Capítulo 3a: Modelado Sinusoidal y SMS

## Introducción
Mientras que la STFT nos da una "foto" de píxeles (bins) del espectro, el Modelado Sinusoidal busca entender el sonido como una suma de osciladores individuales que evolucionan en el tiempo. Esta idea, formalizada por McAulay y Quatieri (1986) para voz y extendida por Smith y Serra (1990) para música (Spectral Modeling Synthesis o SMS), es la base de transformaciones modernas como el morphing y la síntesis de alta calidad.

## De la FFT a los Picos: Peak Detection
El primer paso es dejar de pensar en bins y empezar a pensar en "parciales". Un pico espectral se define como un máximo local en la magnitud de la FFT.

$$ |X(k)| > |X(k-1)| \quad \text{y} \quad |X(k)| > |X(k+1)| $$

Sin embargo, la frecuencia real de un parcial casi nunca cae exactamente en un bin entero $k$. Para encontrar la frecuencia exacta, usamos **Interpolación Parabólica**: ajustamos una parábola a los tres puntos más altos (el pico y sus vecinos) y encontramos su máximo. Esto mejora la precisión de frecuencia drásticamente, superando la resolución básica $f_s/N$.

## Conectando puntos: Peak Tracking
Una vez detectados los picos en cada frame $m$, el desafío es conectar el pico del frame actual con el correspondiente en el frame siguiente $m+1$. Esto se llama "Tracking".

El algoritmo de McAulay-Quatieri (MQ) resuelve esto buscando, para cada pico en $m$, el pico en $m+1$ que esté más cerca en frecuencia dentro de un rango de tolerancia.

- **Birth (Nacimiento):** Si un pico en $m+1$ no tiene "padre" en $m$, nace una nueva trayectoria.
- **Death (Muerte):** Si un pico en $m$ no encuentra "hijo" en $m+1$, la trayectoria muere (se hace fade-out).
- **Match:** Si se encuentran, se interpolan amplitud, frecuencia y fase.

## Descomposición Sines + Noise (SMS)
Xavier Serra propuso que no todo el sonido son sinusoides. El "aire", el roce del arco, o el soplido de una flauta son estocásticos. El modelo SMS (Spectral Modeling Synthesis) descompone la señal $x[n]$ en:

$$ x[n] = x_{det}[n] + x_{stoc}[n] $$

Donde $x_{det}$ (determinista) son las sinusoides trackeadas, y $x_{stoc}$ (estocástico) es el RUIDO residual.

Para obtener el residuo, se sintetizan las sinusoides y se restan de la señal original: $r[n] = x[n] - s[n]$. Luego, este residuo puede modelarse simplificadamente (ej. como ruido blanco filtrado por LPC).

## Aplicaciones: Morphing
Al tener el sonido parametrizado como objetos (frecuencia, amplitud), podemos hacer cosas imposibles con samples:

- **Morphing:** Interprolar las trayectorias de un violín hacia las de una voz.
- **Cambio de Género:** Modificar la escala de los formantes independientemente del pitch.

> **Task Link:** El objetivo supremo del *Desafío 07 "The Morph"* es lograr una interpolación fluida entre dos timbres distintos usando estas técnicas.

---
**Lecturas:** Smith y Serra (1990), McAulay y Quatieri (1986).
\n## Lecturas Recomendadas\n\n- **Serra, X. & Smith, J. O.** *Spectral Modeling Synthesis: Past and Present*. [Paper PDF](common/papers/serra_cmj_spectral.pdf).\n- **DAFX.** Capítulo 10.
