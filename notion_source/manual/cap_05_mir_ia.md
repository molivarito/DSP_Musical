# Capítulo 5: MIR e Inteligencia Artificial

## Introducción
La Recuperación de Información Musical (MIR, por sus siglas en inglés: *Music Information Retrieval*) es un campo interdisciplinario dedicado al desarrollo de métodos computacionales para analizar, procesar y extraer información relevante de señales musicales. MIR se apoya fuertemente en el procesamiento de señales de audio, el aprendizaje automático y la inteligencia artificial para abordar problemas complejos relacionados con la percepción, estructura y significado musical.

## Representaciones
El primer paso en la mayoría de los sistemas MIR es transformar la señal de audio en una representación que facilite la extracción de información relevante:
- **Espectrograma:** Representa la energía de la señal en el tiempo y la frecuencia.
- **Log-mel spectrogram:** Espectrograma donde las frecuencias se agrupan según la escala mel y la energía en escala logarítmica.
- **Cromas:** Resumen la energía de las notas musicales independientemente de la octava. Útiles para análisis armónico.
- **MFCCs (Mel Frequency Cepstral Coefficients):** Extraen características relacionadas con el timbre y la envolvente espectral.

### Audio Fingerprinting (Identificación de Audio)
Para identificar una canción exacta (como Shazam), usamos **Constelaciones de Picos**. Se encuentran los puntos de máxima energía en el espectrograma y se codifica su posición relativa.
**Hash:** Se forman pares de picos (ancla y objetivo) y se crea un hash: $(f_1, f_2, \Delta t)$. Este hash es invariante al offset temporal.

> **Task Link:** Crearás tu propio reconocedor de música ("Dumb Shazaam") usando esta técnica en el *Desafío 11*.

## Embeddings preentrenados
Los *embeddings* son representaciones compactas y de alta abstracción obtenidas entrenando modelos sobre grandes corpus (supervisado o auto-supervisado).
- **YAMNet:** Modelo entrenado sobre AudioSet para clasificar sonidos generales.
- **OpenL3:** Modelo auto-supervisado de representaciones multimodales.
- **CLAP:** Modelo contrastivo para alinear audio y texto.

## Métodos tradicionales de clasificación
Algoritmos clásicos que siguen siendo relevantes por su interpretabilidad:
- **K-Nearest Neighbors (KNN):** Clasifica por cercanía en el espacio de características.
- **Máquinas de Vectores de Soporte (SVM):** Buscan hiperplanos de separación óptima.
- **Random Forests:** Combinan múltiples árboles de decisión para mayor robustez.
- **Modelos de mezcla de Gaussianas (GMM):** Aproximan la distribución de los datos.

## Modelos profundos
- **CNN (Redes Convolucionales):** Detectan patrones locales en espectrogramas.
- **CRNN (Redes Convolucionales-Recurrentes):** Combinan CNN y RNN para modelar tiempo y frecuencia.
- **Transformers:** Utilizan auto-atención para capturar relaciones a largo plazo (ej. AST).

### Generación y Timbre Transfer
Modelos como **RAVE** (Realtime Audio Variational autoEncoder) o **DDSP** (Differentiable Digital Signal Processing) permiten generar audio o interpolar entre timbres en un espacio latente.

> **Task Link:** En el *Desafío 12 "Neural Style"*, usarás un modelo pre-entrenado para re-sintetizar tu voz con el timbre de una orquesta.

## Datos, partición y evaluación
Es fundamental realizar particiones por artista para evitar sesgos (como en el dataset GTZAN).
**Métricas:**
- **Accuracy / F1-score:** Para clasificación.
- **SDR / SIR:** Para separación de fuentes.

---
## Ejercicios prácticos
1. Genere espectrogramas lineales y logarítmicos y compare la detección de patrones.
2. Extraiga embeddings con YAMNet y realice un clustering con k-means.
3. Entrene un modelo CRNN básico y evalúe el impacto del data augmentation.
4. Compare un clasificador tradicional (SVM/KNN) con uno profundo (CNN).
\n## Lecturas Recomendadas\n\n- **Wang, A. (2003).** *An Industrial-Strength Audio Search Algorithm*. [Paper PDF](common/papers/Wang_2003_Shazam.pdf).\n- **Müller, M. (2015).** *Fundamentals of Music Processing*. Capítulos sobre MIR.
