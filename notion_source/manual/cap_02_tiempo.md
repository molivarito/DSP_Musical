# Capítulo 2: Procesamiento en el dominio del tiempo

El procesamiento en el dominio del tiempo constituye una de las bases fundamentales en el tratamiento digital de señales de audio. Consiste en operar directamente sobre las muestras discretas de la señal, aplicando algoritmos que modifican su forma temporal para lograr efectos deseados, correcciones o mejoras perceptuales. Esta aproximación es especialmente relevante en aplicaciones como filtrado, retardo y manipulación dinámica, donde la relación temporal entre muestras es crucial para la calidad y naturalidad del resultado.

Históricamente, los filtros digitales tienen sus raíces en las primeras aplicaciones de telecomunicaciones y radio, donde la necesidad de separar bandas de frecuencia y eliminar interferencias impulsó el desarrollo de técnicas de filtrado eficientes y estables. De manera similar, los compresores y limitadores se originaron en la radiodifusión para controlar la dinámica de la señal y evitar saturaciones, evolucionando hasta los sofisticados procesadores actuales.

## Filtros digitales y diseño
Los filtros digitales se definen por una relación de recurrencia que relaciona la salida actual con entradas y salidas pasadas. Matemáticamente, un filtro lineal e invariante en el tiempo se expresa como:

$$ y[n]=\sum_{k=0}^{M}b_k x[n-k]-\sum_{l=1}^{N}a_l y[n-l] $$

Aquí, $x[n]$ es la señal de entrada, $y[n]$ la salida, $b_k$ y $a_l$ son los coeficientes del filtro, y $M$, $N$ definen el orden del filtro.

### Filtros FIR: respuesta al impulso y aplicaciones
Los filtros FIR (Finite Impulse Response) son aquellos para los cuales $N=0$, es decir, la salida depende únicamente de una suma ponderada de entradas pasadas:

$$ y[n] = \sum_{k=0}^{M} b_k x[n-k] $$

Su respuesta al impulso es finita y coincide con el vector de coeficientes $\{b_k\}$. Esto garantiza estabilidad absoluta y permite diseñar filtros con fase lineal, lo que preserva la forma de la señal temporal sin distorsionar la fase relativa de sus componentes.

**Implicaciones prácticas.** La fase lineal es especialmente útil en aplicaciones como mastering y procesamiento de audio donde la integridad temporal es crítica. Por ejemplo, un filtro FIR puede suavizar vibratos o ruidos sin afectar la articulación.

**Ejemplo.** El promedio móvil, definido por $b_k=1/(M+1)$, actúa como un filtro pasa-bajos simple que reduce fluctuaciones rápidas. Si $M$ es pequeño en comparación con el período del vibrato, el filtro atenúa el vibrato leve sin destruir la expresión musical.

**Compromisos.** Los filtros FIR suelen requerir un orden mayor que los IIR para lograr transiciones de banda abruptas, lo que implica mayor coste computacional y retardo.

> **Ejercicio.** Implementa un filtro FIR promedio móvil para suavizar una señal con vibrato. Varía $M$ y escucha cómo afecta la claridad y suavidad. Analiza la respuesta al impulso y la fase.

### Filtros IIR: polos, ceros y estabilidad
Los filtros IIR (Infinite Impulse Response) incluyen retroalimentación, con $N>0$, lo que permite respuestas al impulso infinitas:

$$ y[n]=\sum_{k=0}^{M}b_k x[n-k]-\sum_{l=1}^{N}a_l y[n-l] $$

Este mecanismo introduce polos en el plano complejo que determinan la estabilidad y respuesta del filtro.

**Polos y ceros.** Los ceros corresponden a las raíces del polinomio en $b_k$ y afectan las frecuencias atenuadas, mientras que los polos (raíces del polinomio en $a_l$) determinan la resonancia y estabilidad. Para que el filtro sea estable, todos los polos deben estar dentro del círculo unitario en el plano $z$.

**Ejemplos comunes.** Los filtros Butterworth ofrecen una respuesta suave y monótona en frecuencia, ideales para aplicaciones generales. Los Chebyshev tipo I y II permiten un compromiso entre ondulación en banda y atenuación en banda de parada. Los filtros elípticos proporcionan la transición más rápida a costa de ondulaciones en ambas bandas.

**Aplicaciones en audio.** Los IIR se usan para ecualización, filtros paso bajo y paso alto con resonancia, generando efectos de realce o corte que influyen en el timbre. Su bajo orden los hace eficientes para procesamiento en tiempo real.

> **Ejercicio.** Diseña un filtro IIR paso bajo Butterworth de orden 2 y observa su respuesta en frecuencia y fase. Aplica el filtro a una señal musical y evalúa el efecto en el timbre y la claridad.

## Ecualización (EQ) y timbre
La ecualización es una herramienta esencial para modificar el contenido espectral y, por ende, el timbre de una señal de audio. Existen dos paradigmas principales:

### Ecualización gráfica vs paramétrica
**Ecualización gráfica.** Consiste en un conjunto fijo de bandas con ganancias ajustables, visualizadas en una interfaz gráfica. Es intuitiva pero menos flexible.

**Ecualización paramétrica.** Permite controlar parámetros precisos como la frecuencia central $f_0$, el factor de calidad $Q$ (ancho de banda) y la ganancia en decibelios, usando filtros biquad. Esto posibilita intervenciones quirúrgicas y modelado detallado del espectro.

**Aspectos psicoacústicos.** El oído humano percibe el timbre en función de la distribución de energía en bandas críticas, que varían según la frecuencia. La ecualización puede enfatizar o atenuar estas bandas para modificar la percepción de brillo, calidez o presencia.

**Ejemplo.** Un filtro notch (rechazo) puede eliminar resonancias molestas, mientras que un peak puede realzar la claridad de un instrumento.

> **Ejercicio.** Implementa una EQ paramétrica con control de $f_0$, $Q$ y ganancia. Experimenta con diferentes configuraciones para modificar el timbre de una grabación y describe las sensaciones auditivas.

## Retardos: eco, chorus y flanger
Los retardos introducen desplazamientos temporales en la señal, generando efectos espaciales y modulación espectral.

### Fundamentos y percepción del eco
La línea básica de retardo es:

$$ y[n]=x[n-D] $$

donde $D$ es el retardo en muestras. Cuando se suma la señal retardada a la original (信号seca), se genera un filtro peine, caracterizado por muescas periódicas en la respuesta en frecuencia.

**Percepción del eco.** El oído humano detecta ecos a partir de ciertos umbrales temporales (aproximadamente 30-50 ms). Por debajo de este tiempo, el fenómeno de Haas produce una sensación de espacialidad sin percepción clara de eco.

**Aplicaciones.** Los retardos se usan para crear profundidad, ancho estéreo y efectos especiales. El chorus y flanger emplean retardos modulados para generar variaciones temporales y espectrales que enriquecen la textura sonora.

**Modulación con LFO.** La modulación del retardo $D(n)$ con un oscilador de baja frecuencia (LFO) genera efectos como:
- **Chorus:** retardos entre 10 y 30 ms, que simulan múltiples fuentes sonoras ligeramente desfasadas.
- **Flanger:** retardos cortos (1-5 ms) con realimentación, que producen barridos espectrales característicos.

**Interpolación fraccionaria.** Para retardos no enteros, se emplean técnicas de interpolación (lineal, Lagrange, all-pass) para evitar artefactos audibles.

> **Ejercicio.** Implementa un flanger con retardo $D(n) = D_0 + \Delta D \sin(2\pi f_m n T)$ y realimentación $\beta$. Analiza cómo varía la posición de las muescas en la respuesta en frecuencia y escucha el efecto resultante.

### Caso de Estudio: Dub Echo y Saturación
En el género Dub, los ingenieros utilizaban ecos de cinta (Tape Delays) realimentados a través de la consola de mezcla. Al saturar la señal en cada vuelta ("feedback loop") y filtrar los agudos, lograban ecos oscuros y distorsionados que no "explotaban" en volumen infinito gracias a la compresión natural de la cinta magnética.

> **Task Link:** Recrearás este sistema no-lineal en el *Desafío 04 "Dub Echo Machine"*.

## Procesamiento dinámico
El control dinámico modifica la amplitud de la señal en función de su nivel, mejorando la inteligibilidad y la percepción sonora.

### Compresión
La compresión reduce el rango dinámico, atenuando señales fuertes y permitiendo elevar las partes suaves. La curva estática en decibelios se define como:

$$ G(L) = \begin{cases} L, & L \leq T \\ T + \frac{L - T}{R}, & L > T \end{cases} $$

donde $L$ es el nivel de entrada, $T$ el umbral, y $R$ la relación de compresión (ratio).

**Parámetros clave.**
- **Umbral (Threshold):** nivel donde comienza la compresión.
- **Ratio:** cuánto se reduce la ganancia por encima del umbral. Por ejemplo, 4:1 significa que por cada 4 dB que sube la señal, la salida sube solo 1 dB.
- **Knee:** suaviza la transición en el umbral para evitar artefactos.
- **Ataque y liberación:** controlan la velocidad con que el compresor responde a cambios de nivel, moldeando los transitorios.

### Caso de Estudio: Auto-Wah Funk
Un efecto clásico de guitarra, el *Auto-Wah*, combina un seguidor de envolvente (similar a la etapa de detección de un compresor) con un filtro variable. En lugar de reducir la ganancia, la envolvente modula la frecuencia de corte ($f_c$) de un filtro paso-bajos resonante. El ataque y el release del seguidor determinan el "groove" del efecto.

> **Task Link:** Diseñarás este procesador dinámico en el *Desafío 03 "Auto-Wah Funk"*.

**Motivación psicoacústica.** La compresión ayuda a manejar el enmascaramiento y la percepción de loudness, mejorando la claridad y presencia en mezclas complejas.

> **Ejercicio.** Implementa un compresor con control de umbral, ratio, ataque, liberación y knee. Aplica a una pista vocal y evalúa cómo afecta la inteligibilidad y la expresividad.

### Limitación y look-ahead
El limitador actúa como un compresor con ratio muy alto, evitando que la señal supere un nivel máximo (“brickwall”). El uso de *look-ahead* permite anticipar picos y aplicar la reducción de ganancia sin distorsión.

**Mediciones.** Los estándares LUFS y True Peak (TP) se emplean para medir y controlar la distribución dinámica en producción y transmisión.

**Estudio de caso.** Compara compresión paralela (mezcla de señal comprimida y original) versus compresión en serie en una mezcla pop. Evalúa la pegada, inteligibilidad y naturalidad.

---
### Ejercicios finales
1. Diseña y compara un filtro FIR y un filtro IIR para un mismo objetivo de filtrado paso bajo. Analiza diferencias en respuesta en frecuencia y fase.
2. Implementa una ecualización paramétrica y realiza pruebas auditivas para identificar cambios en timbre y percepción espacial.
3. Desarrolla un efecto de chorus y flanger, ajustando parámetros de modulación y realimentación. Describe las diferencias perceptivas.
4. Programa un compresor dinámico con parámetros ajustables y evalúa su impacto en diferentes tipos de señales musicales.
\n## Lecturas Recomendadas\n\n- **Zölzer, U. (2011).** *DAFX: Digital Audio Effects*. Capítulos 2-6.\n- **Smith, J. O. (2010).** *Physical Audio Signal Processing*. [Web Version](https://ccrma.stanford.edu/~jos/pasp/).
