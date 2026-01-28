# Capítulo 1: Fundamentos del Audio y Percepción

El estudio del audio y su percepción es fundamental para comprender cómo se generan, transmiten y perciben las señales musicales. En este capítulo abordaremos de manera detallada cuatro pilares esenciales: (i) la física del sonido, que nos permite entender las ondas acústicas y sus propiedades; (ii) los principios de psicoacústica, que explican cómo el oído humano y el cerebro interpretan estas señales, con impacto directo en la música; (iii) la digitalización del audio, incluyendo muestreo, cuantificación y técnicas de dithering para preservar la calidad sonora; y finalmente (iv) el marco teórico de sistemas lineales e invariantes en el tiempo (LTI) y convolución, que constituyen la base del procesamiento digital de audio.

## Ondas sonoras, energía e intensidad

El sonido es una onda mecánica que se propaga a través de un medio, como el aire, mediante variaciones de presión. En una dimensión espacial, la presión acústica $p(x,t)$ satisface la ecuación de onda:

$$ \frac{\partial^2 p}{\partial x^2} = \frac{1}{c^2} \frac{\partial^2 p}{\partial t^2} $$

donde $c$ es la velocidad del sonido en el medio (aproximadamente 343 m/s en aire a temperatura ambiente). Una solución típica para una onda armónica plana es:

$$ p(x,t) = \hat{p} \cos(2\pi f t - k x + \phi) $$

donde $\hat{p}$ es la amplitud máxima de presión, $f$ la frecuencia, $k = 2\pi/\lambda$ el número de onda, $\lambda$ la longitud de onda, y $\phi$ la fase inicial.

La frecuencia $f = c/\lambda$ determina el tono percibido; por ejemplo, la nota La4 tiene una frecuencia de 440 Hz. La amplitud está relacionada con la sonoridad o volumen, mientras que la fase influye en la forma de la onda y en fenómenos de interferencia y espacialidad sonora.

Para ilustrar, consideremos instrumentos musicales: un violín produce ondas sonoras con frecuencias fundamentales y armónicos que definen su timbre característico. La fase relativa entre armónicos afecta la forma de la onda, lo que puede alterar la percepción espacial y la claridad del sonido. Por ejemplo, un piano y un violín tocando la misma nota tienen diferentes espectros armónicos y fases, lo que permite distinguirlos auditivamente.

La energía transportada por una onda sonora se mide a través de la intensidad acústica $I$, que es el flujo de energía por unidad de área y se calcula como la presión multiplicada por la velocidad de partícula promedio:

$$ I = \overline{p v} = \frac{\overline{p^2}}{\rho_0 c} $$

donde $\rho_0$ es la densidad del aire. La intensidad está directamente relacionada con la percepción del volumen.

### Frecuencia, amplitud y fase
La **frecuencia** es el parámetro que define el tono musical. Por ejemplo, una frecuencia de 261.63 Hz corresponde a la nota Do4. La **amplitud** está relacionada con la energía de la onda y, por ende, con la sonoridad. La **fase** determina cómo se suman o cancelan señales cuando se combinan, afectando la forma de onda resultante y la percepción espacial. En síntesis sonora, la manipulación de la fase puede crear efectos estéreo y profundidad.

### Representación en frecuencia
Las señales acústicas pueden analizarse en el dominio de la frecuencia mediante la transformada de Fourier. Para una señal temporal $x(t) \in L^2$, su transformada es:

$$ X(f) = \int_{-\infty}^\infty x(t) e^{-j 2 \pi f t} dt $$

y la señal se puede reconstruir con la transformada inversa:

$$ x(t) = \int_{-\infty}^\infty X(f) e^{j 2 \pi f t} df $$

La serie de Fourier descompone señales periódicas en sumas de armónicos, cada uno con amplitud $A_k$ y fase $\phi_k$, que definen el timbre. Por ejemplo, la diferencia entre un clarinete y una flauta tocando la misma nota se debe a la distinta amplitud y fase de sus armónicos.

## Psicoacústica esencial
La psicoacústica estudia la relación entre las propiedades físicas del sonido y la percepción humana. Esta área es clave para entender cómo diseñar sistemas de audio y compresión eficientes.

### Sonoridad y dB SPL
La presión sonora se mide en decibelios de nivel de presión sonora (dB SPL):

$$ L_p = 20 \log_{10} \left( \frac{p_{\mathrm{rms}}}{p_0} \right) \text{ dB} $$

donde $p_{\mathrm{rms}}$ es la presión eficaz y $p_0 = 20\, \mu\mathrm{Pa}$ es el umbral de audición. Cambios de aproximadamente 10 dB suelen percibirse como un “doble” o “mitad” de volumen, aunque esto depende del contexto.

Una referencia histórica fundamental es la curva de Fletcher-Munson, que muestra la sensibilidad del oído humano a diferentes frecuencias y niveles de presión. Estas curvas indican que el oído es más sensible en el rango de 2 a 5 kHz, lo que explica por qué sonidos en estas frecuencias se perciben más fuertes.

### Bandas críticas y enmascaramiento
El oído humano no procesa todas las frecuencias de manera independiente, sino que agrupa la información en bandas críticas, aproximadamente 1 Bark de ancho, que varían con la frecuencia. La escala Bark es una representación perceptual que divide el espectro audible en regiones que corresponden a zonas de procesamiento auditivo.

Otra escala importante es la tasa de bandas equivalentes rectangulares (ERB), que se usa para modelar la selectividad del oído y es fundamental en la síntesis y análisis de señales auditivas.

El **enmascaramiento** ocurre cuando un sonido fuerte en una banda crítica oculta sonidos más débiles cercanos en frecuencia o tiempo. Este fenómeno es la base de los códecs de compresión perceptual, como MP3 y AAC, que eliminan información inaudible para reducir la tasa de datos sin afectar la calidad percibida.

## Digitalización: muestreo, cuantificación y dithering
La digitalización convierte señales analógicas en digitales para su procesamiento y almacenamiento.

### Nyquist–Shannon y aliasing
La frecuencia de muestreo $f_s$ debe ser al menos el doble de la frecuencia máxima $f_{\max}$ de la señal para evitar aliasing, un fenómeno donde frecuencias altas se pliegan y aparecen como frecuencias bajas, generando artefactos no deseados. Esto se expresa como:

$$ f_s \geq 2 f_{\max} $$

Por ejemplo, el estándar de audio CD usa $f_s = 44.1$ kHz, permitiendo representar sonidos hasta aproximadamente 22 kHz, que cubre el rango audible humano. En audio profesional, frecuencias de muestreo de 48 kHz o incluso 96 kHz se emplean para capturar detalles más finos.

Antes del ADC (convertidor analógico-digital), se usan filtros antialiasing para eliminar componentes de frecuencia superiores a $f_s/2$.

### Cuantificación y SNR
La cuantificación convierte valores continuos en valores discretos. Un cuantificador uniforme con $B$ bits ofrece una relación señal-ruido (SNR) aproximada de:

$$ \mathrm{SNR}_{\mathrm{dB}} \approx 6.02 B + 1.76 $$

Por ejemplo, un audio de 16 bits (CD) tiene un SNR teórico de aproximadamente 98 dB, mientras que 24 bits aumentan la resolución y reducen el ruido de cuantificación.

El **dither** es un ruido aleatorio añadido antes de la cuantificación para des-correlacionar el error de cuantización y evitar distorsiones audibles. Puede entenderse como “suavizar” la cuantificación al mezclar pequeñas fluctuaciones que evitan patrones repetitivos y artefactos. Una analogía es agregar un poco de ruido blanco para que los errores de redondeo no se acumulen, mejorando la calidad sonora.

## Estructura de archivos y manipulación de bytes
Para entender realmente el audio digital, debemos mirar "bajo el capó": cómo se ordenan los bits en el disco.

### El formato WAV (RIFF)
Un archivo WAV estándar consta de un **Header** (Encabezado) de 44 bytes seguido del **Payload** (Datos PCM).
- **Chunk Descriptor (bytes 0-11):** Identifica el archivo como "RIFF" y "WAVE".
- **fmt Sub-chunk (bytes 12-35):** Describe el formato de audio: PCM, número de canales, samplerate y profundidad de bits.
- **data Sub-chunk (bytes 36-43):** Marca el inicio de los datos ("data") y su tamaño.
- **Sample Data:** A partir del byte 44, cada bloque de bytes representa una muestra de audio. En 16-bit estéreo, cada muestra ocupa 4 bytes (2 bytes por canal L/R).

### Glitch Art y Datamoshing
Si abrimos un archivo de audio como texto o binario crudo y modificamos sus bytes *después* del header, generamos errores de decodificación que se perciben como ruido digital, saltos o texturas agresivas. Este es el principio del **Glitch Art**: romper la data sin romper el contenedor, creando una estética del error.

> **Task Link:** En el *Desafío 01 "The Glitch Art"*, manipularás directamente estos bytes crudos en Python para crear tu propia pieza de ruido digital.

## Sistemas LTI y convolución
Los sistemas lineales e invariantes en el tiempo (LTI) son fundamentales en el procesamiento de audio. La salida $y$ de un sistema LTI ante una entrada $x$ está dada por la convolución con la respuesta impulsional $h$:

$$ y[n] = \sum_k x[k]\, h[n-k] $$

y en frecuencia:

$$ Y(e^{j\omega}) = H(e^{j\omega}) X(e^{j\omega}) $$

Ejemplos prácticos incluyen filtros paso-bajo que atenúan frecuencias altas para eliminar ruido, reverberaciones que simulan la acústica de una sala mediante convolución con respuestas impulsionales medidas, y convolución cruzada para análisis de señales.

Herramientas de software como MATLAB y Python (con librerías como NumPy y SciPy) permiten implementar e visualizar estos conceptos fácilmente, facilitando la experimentación y comprensión.

> **Ejercicio.** Graba una palmada en tu sala, construye una respuesta impulsional simple y convoluciona una pista monofónica. Observa cómo cambian la claridad, el pre-eco y la densidad sonora.

---
**Resumen.** En este capítulo hemos establecido los fundamentos físicos y perceptuales del audio, así como las bases para su digitalización y procesamiento. Estos conceptos son esenciales para entender las técnicas avanzadas que se presentarán en los siguientes capítulos. En particular, la Transformada de Fourier de Tiempo Corto (STFT) será la herramienta central para el análisis musical, permitiendo estudiar la evolución temporal y espectral de las señales, crucial para la síntesis, análisis y procesamiento musical.
\n## Lecturas Recomendadas\n\n- **Steiglitz, K. (1996).** *A Digital Signal Processing Primer*. Capítulos 1 y 2.\n- **Oppenheim & Schafer (2010).** *Discrete-Time Signal Processing*. Capítulo 2.
