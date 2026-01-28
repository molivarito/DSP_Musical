# Capítulo 4: Síntesis y modelado físico

La síntesis y el modelado físico constituyen pilares fundamentales en la acústica musical y el procesamiento de señales para la generación de sonidos artificiales. Estas técnicas permiten recrear o simular el comportamiento de instrumentos musicales mediante modelos matemáticos y algoritmos digitales, facilitando el control detallado de parámetros sonoros y la exploración creativa más allá de las limitaciones físicas. En este capítulo, se presentan las principales familias de síntesis y modelado físico, destacando sus principios, implementaciones y aplicaciones musicales.

## Aditiva
La síntesis aditiva se basa en el principio fundamental de que cualquier señal sonora periódica puede descomponerse en una suma de sinusoides con diferentes frecuencias, amplitudes y fases. Matemáticamente, se expresa como:

$$ x(t)=\sum_k A_k(t)\cos\!\big(2\pi f_k(t)t+\phi_k(t)\big) $$

donde cada parcial $k$ representa un componente armónico o inarmónico con su propia envolvente temporal $A_k(t)$, frecuencia $f_k(t)$ y fase $\phi_k(t)$.

El control de los parciales es esencial para la expresividad musical, permitiendo aplicar envolventes dinámicas para modelar ataques y decaimientos, vibrato para modulaciones periódicas de frecuencia, y portamento para deslizamientos tonales suaves. Estas técnicas facilitan la creación de sonidos complejos y en evolución, desde timbres instrumentales hasta texturas sintéticas.

Desde el punto de vista computacional, la síntesis aditiva puede ser costosa si se manejan muchos parciales. Para optimizar, se emplean estrategias como el uso de wavetables que almacenan formas de onda precomputadas para grupos de parciales, o la agrupación de parciales cercanos para reducir el número de osciladores activos. Además, técnicas modernas incluyen la resíntesis espectral a partir de picos extraídos mediante transformadas de Fourier de ventana corta (STFT), lo que permite la manipulación y transformación espectral de sonidos grabados, facilitando aplicaciones como el morphing espectral y la síntesis basada en análisis.

## Sustractiva
La síntesis sustractiva parte de formas de onda ricas en armónicos, como ondas en diente de sierra, cuadrada o de pulso, que luego se modelan mediante filtros para esculpir el espectro y obtener el timbre deseado. Los osciladores utilizados pueden generar estas formas básicas con alta fidelidad y estabilidad.

Para evitar artefactos de aliasing, especialmente en osciladores digitales, se aplican técnicas avanzadas de antialiasing como polyBLEP (Polynomial Band-Limited Step) y minBLEP, que suavizan las discontinuidades en las ondas de forma eficiente, preservando la calidad sonora.

Los filtros juegan un papel central en esta síntesis. Las topologías clásicas incluyen el filtro ladder, famoso por su carácter en sintetizadores analógicos, y el filtro de estado variable (SVF), que ofrece múltiples salidas y control de resonancia. La discretización mediante técnicas como el Trapezoidal Propagated Transform (TPT) garantiza estabilidad numérica y respuesta precisa en tiempo real.

Musicalmente, la síntesis sustractiva es la base de muchos sintetizadores analógicos y digitales, siendo especialmente popular en la música electrónica de baile (EDM) por su capacidad para generar sonidos potentes y modulables, desde bajos profundos hasta pads envolventes.

## FM/PM
La síntesis por modulación de frecuencia (FM) y modulación de fase (PM) genera sonidos mediante la variación rápida de la frecuencia o fase de una portadora por una señal moduladora. La forma básica de FM es:

$$ x(t)=A\cos\!\big(2\pi f_c t+I\sin(2\pi f_m t)\big) $$

donde $f_c$ es la frecuencia portadora, $f_m$ la frecuencia moduladora, y $I$ el índice de modulación que determina la amplitud de la desviación de frecuencia.

El espectro resultante de la señal FM se puede describir mediante funciones de Bessel $J_n(I)$.
- Si la relación $f_c : f_m$ es entera (ej. 1:1, 2:1), el espectro es armónico.
- Si es irracional (ej. $1:\sqrt{2}$), el espectro es inarmónico (metálico).

A medida que el índice de modulación $I$ crece (de 0 a 10), la energía se transfiere de la portadora hacia las bandas laterales, permitiendo transiciones tímbricas dinámicas.

> **Task Link:** Explorarás estas texturas inarmónicas en el *Desafío 09 "Metallic Textures"*.

Los algoritmos implementados en el sintetizador Yamaha DX7, uno de los más emblemáticos en FM, utilizan operadores conectados en configuraciones en serie y paralelo para crear estructuras sonoras complejas. Estos operadores actúan como osciladores moduladores y portadores, y su interconexión define la arquitectura tonal.

## Karplus–Strong
El algoritmo Karplus–Strong es un método simple y eficiente para la síntesis de sonidos de cuerda pulsada. Consiste en un retardo retroalimentado que se inicializa con un ruido blanco o una señal de excitación breve, simulando el ataque del toque sobre la cuerda.

En el núcleo del algoritmo, un delay line se retroalimenta y se filtra con un filtro pasa-bajo que modela la pérdida de energía y el amortiguamiento de altas frecuencias en la cuerda real. La longitud del delay determina la frecuencia fundamental del sonido generado.

Extensiones del algoritmo incluyen la incorporación de filtros all-pass en el lazo para introducir dispersión de fase, lo que simula la propagación no ideal y la dispersión modal en cuerdas reales.

**Control de Decaimiento:** El filtro de promedio móvil simple ($0.5 (x_n + x_{n-1})$) produce un decaimiento muy rápido en altas frecuencias. Para lograr notas largas ("sustain"), se utiliza una versión ponderada:

$$ y[n] = \rho \cdot \left( \frac{x[n] + x[n-1]}{2} \right) $$

donde $\rho$ es un factor cercano a 1 (ej. 0.999).

> **Task Link:** Implementarás este "Extended Karplus-Strong" en el *Desafío 10 "Cuerda Mágica"* para sintetizar sonidos de cuerda con duración infinita.

## Síntesis modal
La síntesis modal se fundamenta en la descomposición física de un objeto vibrante en sus modos naturales de vibración, cada uno caracterizado por una frecuencia de resonancia y una tasa de amortiguamiento. La señal sintetizada se expresa como:

$$ x(t)=\sum_k A_k e^{-\lambda_k t}\cos(2\pi f_k t+\phi_k) $$

donde $\lambda_k$ representa la constante de decaimiento exponencial del modo $k$.

Este enfoque es especialmente adecuado para modelar instrumentos con modos inarmónicos, como campanas, láminas metálicas o placas, donde la relación entre las frecuencias no es estrictamente armónica.

## Waveguides
La teoría de waveguides digitales modela la propagación de ondas acústicas en medios unidimensionales mediante líneas de retardo bidireccionales que representan las ondas que viajan en ambas direcciones a lo largo del instrumento.

Las uniones o condiciones de frontera, como puentes o embocaduras, se modelan mediante coeficientes de reflexión y transmisión que determinan cómo las ondas se reflejan o transmiten en los extremos o en puntos de discontinuidad. La inclusión de no linealidades locales permite simular fenómenos complejos y expresivos.

## Comparación y aplicaciones
Cada método presenta ventajas y limitaciones. La síntesis aditiva ofrece un control detallado, la sustractiva es eficiente para espectros ricos, FM/PM destaca por su riqueza inarmónica, Karplus-Strong es efectivo para cuerdas, y los waveguides equilibran realismo y eficiencia para instrumentos de viento y cuerda.

> **Ejercicio.** Implementar una cuerda Karplus–Strong con un filtro en lazo para controlar el decaimiento de las frecuencias agudas. Experimente modificando las características del filtro, como la pendiente y el tipo (pasa-bajo, all-pass), y observe cómo afectan la duración y el color del sonido.
\n## Lecturas Recomendadas\n\n- **Chowning, J. (1973).** *The Synthesis of Complex Audio Spectra by Means of Frequency Modulation*. [Paper PDF](common/papers/Chowning_1973_FM.pdf).\n- **Smith, J. O. (2010).** *Physical Audio Signal Processing*. Section on Waveguides.
