# Capítulo 3: Análisis en frecuencia y vocoder

## Introducción
El análisis tiempo-frecuencia es fundamental en el procesamiento de señales musicales y de audio, ya que permite representar cómo el contenido espectral de una señal varía a lo largo del tiempo. La transformada de Fourier clásica proporciona información espectral, pero asume que la señal es estacionaria durante toda su duración, lo cual no es válido para la mayoría de las señales musicales o de voz, que son inherentemente no estacionarias. Para superar esta limitación, se utilizan técnicas basadas en ventanas temporales que segmentan la señal en fragmentos cortos, permitiendo un análisis espectral local en el tiempo. Esta aproximación da lugar a la Transformada de Fourier de Tiempo Corto (STFT, por sus siglas en inglés), que es la base para muchas aplicaciones en síntesis, análisis, y procesamiento de audio.

## Definición de la STFT y parámetros
La STFT de una señal discreta $x[n]$ se define como la transformada de Fourier aplicada a segmentos de la señal multiplicados por una ventana $w[n]$ de longitud $N$, desplazada en el tiempo por un paso (hop) $R$:

$$ X(m,k) = \sum_{n=0}^{N-1} x[n + mR]\, w[n]\, e^{-j 2\pi k n / N} $$

donde $m$ es el índice de ventana (frame) y $k$ el índice de frecuencia (bin).

Los parámetros principales que afectan la STFT son:
- **Longitud de ventana** $N$: determina la resolución espectral, ya que la separación entre bins es $f_s / N$, donde $f_s$ es la frecuencia de muestreo.
- **Hop** $R$: define la resolución temporal entre frames, aproximadamente $R / f_s$.
- **Tipo de ventana** $w[n]$: afecta la cantidad de fuga espectral y el ensanchamiento de picos. Ventanas comunes incluyen Hann, Hamming y Blackman.

Existe un compromiso fundamental entre resolución temporal y espectral: ventanas largas mejoran la resolución en frecuencia pero empeoran la temporal, y viceversa. Para aplicaciones de reconstrucción de señal, como el vocoder, es importante que la ventana y el hop cumplan la condición de *Constant Overlap-Add* (COLA), que garantiza que la suma de ventanas solapadas sea constante en el tiempo:

$$ \sum_m w[n - mR] = \text{cte} $$

Ventanas como la Hann con hop $R = N/2$ y la Blackman con hop adecuado cumplen esta condición, permitiendo una reconstrucción perfecta mediante la suma solapada.

## Lectura e interpretación de espectrogramas
El espectrograma es la representación visual del módulo de la STFT en función del tiempo y la frecuencia. Permite identificar características acústicas relevantes:
- **Armónicos**: series de picos espectrales equiespaciados que corresponden a las frecuencias fundamentales y sus múltiplos, típicos en instrumentos de cuerda y voz.
- **Formantes**: picos de energía en bandas de frecuencia específicas que caracterizan la resonancia vocal.
- **Ruido**: energía espectral distribuida de manera más amplia y menos estructurada, común en percusión o sonidos fricativos.
- **Vibrato y glissandi**: variaciones periódicas o continuas en la frecuencia que se observan como oscilaciones o deslizamientos en la posición de los armónicos.

El uso del espectrograma en escala logarítmica en magnitud (log-espectrograma) mejora la perceptibilidad de componentes de baja energía y facilita la interpretación visual.

> **Ejercicio.** Visualice el espectrograma de una grabación de un instrumento musical (por ejemplo, violín o piano) y describa las características espectrales observadas, identificando armónicos, formantes o ruido.

## Vocoder de fase
El vocoder de fase es una técnica que permite modificar la duración y la altura tonal de una señal manteniendo su calidad perceptual. Parte del análisis de la STFT, que se puede expresar en términos de magnitud y fase:

$$ X(m,k) = A(m,k) e^{j \phi(m,k)} $$

donde $A(m,k)$ es la magnitud y $\phi(m,k)$ la fase del bin $k$ en el frame $m$.

Para realizar modificaciones como el time-stretching o pitch-shifting, es necesario controlar la fase de síntesis para evitar artefactos. Se calcula la fase desenvuelta de análisis como:

$$ \Delta \phi_a(m,k) = \mathrm{princ}\left(\phi(m,k) - \phi(m-1,k) - 2\pi k \frac{R_a}{N}\right) $$

donde $\mathrm{princ}(\cdot)$ es la función que devuelve el ángulo principal (fase entre $-\pi$ y $\pi$), y $R_a$ es el hop de análisis.

La fase de síntesis se obtiene integrando estas diferencias ajustadas al hop de síntesis $R_s$:

$$ \phi_s(m,k) = \phi_s(m-1,k) + \Delta \phi_a(m,k) \frac{R_s}{R_a} + 2\pi k \frac{R_s}{N} $$

Esta estrategia asegura coherencia de fase entre frames y evita discontinuidades. Sin embargo, en señales con múltiples fuentes armónicas, la coherencia puede perderse, generando artefactos. La técnica de *phase-locking* mejora la calidad al sincronizar la fase de bins cercanos a los picos armónicos con la fase de éstos, preservando la estructura armónica.

## Aplicaciones
Las técnicas basadas en la STFT y el vocoder de fase se utilizan en diversas aplicaciones:
- **Time-stretching**: alargar o acortar la duración de una señal sin cambiar su altura tonal, ajustando el hop de síntesis $R_s$ respecto al hop de análisis $R_a$.
    - **Task Link:** En el *Desafío 06 "Slow-Motion Speech"*, implementarás un Phase Vocoder con un factor de estiramiento 4x para crear texturas ambientales.
- **Pitch-shifting**: modificar la altura tonal desplazando los bins de frecuencia y corrigiendo la fase para mantener la coherencia temporal.
- **Morphing espectral**: combinar características espectrales de dos señales, por ejemplo, mezclando magnitudes de una con fases de otra.
- **Resíntesis**: reconstrucción de señales a partir de sus representaciones espectrales para aplicaciones en síntesis y efectos.
- **Efectos creativos**: manipulación directa de la magnitud y fase.
    - *Robotización*: fijar la fase a cero ($\phi(m,k)=0$) para eliminar la estructura temporal fina y generar una textura monótona y mecánica.
    - *Whisperization*: reemplazar la fase original por ruido aleatorio o la magnitud por una constante, eliminando la tonalidad y reteniendo solo la envolvente espectral (formantes).

> **Ejercicio.** Implemente un time-stretcher simple con factor 1.5 utilizando el vocoder de fase y compare la inteligibilidad y calidad en señales de voz hablada y canto.

---
**Resumen.** En este capítulo se presentó la Transformada de Fourier de Tiempo Corto (STFT) como herramienta clave para el análisis tiempo-frecuencia de señales musicales y de audio. Se discutieron los parámetros fundamentales que afectan la resolución y la reconstrucción, así como la interpretación de espectrogramas para identificar características acústicas relevantes. Se profundizó en el vocoder de fase, su funcionamiento y técnicas para mantener la coherencia de fase, incluyendo el phase-locking. Finalmente, se revisaron las principales aplicaciones prácticas y ejercicios para afianzar los conceptos.
\n## Lecturas Recomendadas\n\n- **Zölzer, U. (2011).** *DAFX: Digital Audio Effects*. Capítulos 7 (Phase Vocoder).\n- **Smith, J. O. (2011).** *Spectral Audio Signal Processing*. [Web Version](https://ccrma.stanford.edu/~jos/sasp/).
