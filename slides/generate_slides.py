import os

# Template for the slides
TEMPLATE = r"""\documentclass{beamer}
\usetheme{Course}

\usepackage[utf8]{inputenc}
\usepackage[spanish]{babel}
\usepackage{graphicx}
\usepackage{listings}
\usepackage{tikz}
\usepackage{amsmath}
\usepackage{amssymb}

\title{Clase %(class_num)s: %(title)s}
\subtitle{Análisis y Síntesis de Señales Musicales}
\author{Prof. Patricio de la Cuadra}
\date{2025}

\begin{document}

\frame{\titlepage}

\begin{frame}{Hoja de Ruta}
    \tableofcontents
\end{frame}

#concepts_section#

\section{El Desafío Semanal}

\begin{frame}{Task %(task_num)s: %(task_name)s}
    \begin{alertblock}{Misión}
        %(task_mission)s
    \end{alertblock}
    \vspace{0.5cm}
    \textbf{Concepts in Action:}
    \begin{itemize}
        %(task_concepts)s
    \end{itemize}
\end{frame}

\end{document}
"""

CONCEPT_SLIDE_TEMPLATE = r"""
\section{%(section_title)s}
%(slides_content)s
"""

SIMPLE_SLIDE = r"""
\begin{frame}{%(slide_title)s}
    %(slide_body)s
\end{frame}
"""

# Database of Classes (02 to 12)
CLASSES = [
    {
        "id": "02",
        "filename": "clase_02_convolucion",
        "title": "Convolución y Espacios",
        "sections": [
            ("Teoría de la Convolución", [
                ("Definición Matemática", r"""
                    La operación fundamental de los sistemas lineales e invariantes en el tiempo (LTI).
                    \begin{equation*}
                        y[n] = (x * h)[n] = \sum_{k=-\infty}^{\infty} x[k]h[n-k]
                    \end{equation*}
                    \begin{itemize}
                        \item \textbf{x[k]:} La señal de entrada.
                        \item \textbf{h[n-k]:} La respuesta al impulso, invertida y desplazada.
                        \item \textbf{Interpretación:} Cada muestra de entrada 'dispara' una copia escalada de la respuesta al impulso.
                    \end{itemize}
                """),
                ("Respuesta al Impulso (IR)", r"""
                    \begin{block}{La Huella Dactilar Acústica}
                        Si la entrada es un impulso unitario $\delta[n]$, la salida es $h[n]$.
                    \end{block}
                    \vspace{0.5cm}
                    Una IR captura TODA la información lineal de un espacio o filtro:
                    \begin{itemize}
                        \item Reverberación de una iglesia.
                        \item La resonancia de una caja de guitarra.
                        \item Un filtro Low-Pass.
                    \end{itemize}
                """)
            ]),
            ("Convolución Rápida", [
                ("Teorema de la Convolución", r"""
                    La convolución en el tiempo es \textbf{multiplicación} en la frecuencia.
                    \begin{equation*}
                        x[n] * h[n] \iff X[k] \cdot H[k]
                    \end{equation*}
                    \begin{itemize}
                        \item Calcular en el dominio del tiempo: $O(N^2)$ (Lento).
                        \item Calcular vía FFT: $O(N \log N)$ (Muy Rápido).
                        \item \texttt{scipy.signal.fftconvolve} hace esto por ti.
                    \end{itemize}
                """)
            ])
        ],
        "task_name": "Impossible Spaces",
        "task_mission": "Usar convolución para poner tu voz en espacios que no existen físicamente (IRs creativas).",
        "task_concepts": [
            r"Cargar una IR no convencional (ej. sonido de morder una galleta).",
            r"Realizar la convolución con \texttt{fftconvolve}.",
            r"Normalizar el resultado para evitar clipping.",
            r"Escuchar cómo la textura temporal de la IR se 'imprime' en la voz."
        ]
    },
    {
        "id": "03",
        "filename": "clase_03_filtros",
        "title": "Filtros LTI y Efectos Dinámicos",
        "sections": [
            ("Filtros Digitales", [
                ("La Ecuación en Diferencias", r"""
                    Un filtro digital se define recursivamente:
                    \begin{equation*}
                        y[n] = \sum_{k=0}^{M} b_k x[n-k] - \sum_{l=1}^{N} a_l y[n-l]
                    \end{equation*}
                    \begin{itemize}
                        \item \textbf{FIR ($a_l=0$):} Solo 'feedforward'. Respuesta finita. Siempre estables.
                        \item \textbf{IIR ($a_l \neq 0$):} Con 'feedback'. Respuesta infinita. Más eficientes pero riesgo de inestabilidad.
                    \end{itemize}
                """),
                ("Resonancia (Polos)", r"""
                    La ubicación de los \textbf{Polos} en el plano complejo $z$ determina la resonancia.
                    \begin{itemize}
                        \item Polo cerca del círculo unitario $\to$ Resonancia fuerte (pico espectral).
                        \item Polo fuera del círculo $\to$ El filtro explota (inestable).
                        \item Al mover los polos, cambiamos el timbre dinámicamente.
                    \end{itemize}
                """)
            ]),
            ("Filtros Variantes en el Tiempo", [
                ("El Efecto Wah-Wah", r"""
                    Un filtro Pasa-Banda con frecuencia central $f_c$ variable.
                    \vspace{0.3cm}
                    \begin{itemize}
                        \item \textbf{LFO Wah:} $f_c$ oscila automáticamente (senoide).
                        \item \textbf{Auto-Wah:} $f_c$ sigue la amplitud de la señal (Envelope Follower).
                    \end{itemize}
                """),
                ("Envelope Follower", r"""
                    ¿Cómo medimos el volumen instantáneo?
                    \begin{equation*}
                        y_{env}[n] = |x[n]| + \alpha \cdot y_{env}[n-1]
                    \end{equation*}
                    \begin{itemize}
                        \item $\alpha \approx 0.99$: Memoria del sistema.
                        \item Funciona como un rectificador + filtro Low-Pass muy suave.
                        \item Resultado: Una señal de control suave que sigue el volumen.
                    \end{itemize}
                """)
            ])
        ],
        "task_name": "Auto-Wah Funk",
        "task_mission": "Construir un pedal de Wah que reaccione automáticamente a la intensidad de tu interpretación.",
        "task_concepts": [
            r"Implementar el Seguidor de Envolvente (Envelope Follower).",
            r"Mapear la amplitud (0 a 1) a frecuencia (ej. 500Hz a 3000Hz).",
            r"Calcular coeficientes de un filtro Biquad frame a frame."
        ]
    },
    {
        "id": "04",
        "filename": "clase_04_delays",
        "title": "Delays, Ecos y Feedback",
        "sections": [
            ("Líneas de Retardo", [
                ("Delay Simple vs Feedback Delay", r"""
                    \textbf{Delay Simple:} $y[n] = x[n-D]$
                    \vspace{0.3cm}
                    \textbf{Feedback Delay (Eco):}
                    \begin{equation*}
                        y[n] = x[n] + g \cdot y[n-D]
                    \end{equation*}
                    \begin{itemize}
                        \item $D$: Tiempo de retardo en muestras ($ms \times f_s$).
                        \item $g$: Ganancia de feedback ($< 1$ para estabilidad).
                        \item Produce una serie infinita de ecos que decaen.
                    \end{itemize}
                """),
                ("Filtro Peine (Comb Filter)", r"""
                    En frecuencia, sumar una señal con su versión retardada cancela ciertas frecuencias:
                    \begin{itemize}
                        \item Se crean 'notch' (valles) periódicos.
                        \item Sonido metálico característico.
                        \item Base de Flangers y Chorus (cuando $D$ varía).
                    \end{itemize}
                """)
            ]),
            ("El Genero Dub", [
                ("Estética del Dub", r"""
                    El estudio como instrumento (King Tubby, Lee Perry).
                    \vspace{0.3cm}
                    \begin{alertblock}{La Técnica}
                        Insertar una consola entera en el bucle de feedback del delay.
                        \begin{itemize}
                            \item Saturación (Tape Distorsion).
                            \item EQ (Cortar bajos/altos en cada repetición).
                            \item Spring Reverb en el eco.
                        \end{itemize}
                    \end{alertblock}
                """)
            ])
        ],
        "task_name": "The Dub Echo",
        "task_mission": "Crear una unidad de eco saturada y caótica, emulando la saturación de cinta.",
        "task_concepts": [
            r"Buffer Circular: Escribir en índice $n$, leer en $n-D$.",
            r"Feedback saturado: Insertar $\tanh(\cdot)$ en el lazo para evitar explosión digital.",
            r"Pitch Shifting: Cambiar la velocidad de lectura simulando la física de la cinta."
        ]
    },
    {
        "id": "05",
        "filename": "clase_05_stft",
        "title": "Análisis Espectral: La STFT",
        "sections": [
            ("Transformada de Tiempo Corto (STFT)", [
                ("Definición STFT", r"""
                    La FFT asume señales eternas. Para música, necesitamos 'ventanas'.
                    \begin{equation*}
                        X(m,k) = \sum_{n=0}^{N-1} x[n+mR] \cdot w[n] \cdot e^{-j 2\pi k n / N}
                    \end{equation*}
                    \begin{itemize}
                        \item \textbf{w[n]:} Ventana (Hann, Hamming) para suavizar bordes.
                        \item \textbf{R (Hop):} Salto entre ventanas (ej. N/2 o N/4).
                        \item Resultado: Una matriz compleja (Tiempo x Frecuencia).
                    \end{itemize}
                """),
                ("Reconstrucción (Overlap-Add)", r"""
                    Para volver al tiempo sin distorsión, las ventanas deben sumar constante:
                    \begin{equation*}
                        \sum_{m} w[n-mR] = C
                    \end{equation*}
                    \textbf{Ejemplo:} Ventana Hann con 50\%% de Overlap es perfecta.
                """)
            ]),
            ("Manipulación de Fase", [
                ("Magnitud vs Fase", r"""
                    $X(m,k) = |X| \cdot e^{j\phi}$
                    \begin{itemize}
                        \item \textbf{Magnitud:} Cuánta energía hay en esa frecuencia. (Lo que vemos en el espectrograma).
                        \item \textbf{Fase:} Dónde empieza la onda. (Crucial para el tiempo y transientes).
                    \end{itemize}
                """),
                ("Creative Phases", r"""
                    ¿Qué pasa si borramos la fase?
                    \begin{itemize}
                        \item \textbf{Fase Cero:} Alineamos todos los cosenos. Suena metálico/robótico ('Robotization').
                        \item \textbf{Fase Aleatoria:} Desordenamos el tiempo. Suena a susurro suave ('Whisperization').
                    \end{itemize}
                """)
            ])
        ],
        "task_name": "Robot Voice",
        "task_mission": "Implementar un procesador STFT que destruya la información de fase para crear voces artificiales.",
        "task_concepts": [
            r"Calcular STFT con \texttt{scipy.signal.stft}.",
            r"Separar Magnitud y Fase (`np.abs`, `np.angle`).",
            r"Forzar nueva fase (0 o Random) y reconstruir con \texttt{istft}.",
            r"Observar la importancia de la condición COLA."
        ]
    },
    {
        "id": "06",
        "filename": "clase_06_phase_vocoder",
        "title": "Phase Vocoder \\& Time Stretching",
        "sections": [
            ("El Problema del Tiempo", [
                ("Time Stretching", r"""
                    Objetivo: Cambiar la duración sin cambiar el tono (Pitch).
                    \vspace{0.3cm}
                    \textbf{Método Naive (Mal):}
                    Repetir frames de STFT.
                    \begin{itemize}
                        \item Problema: Discontinuidad de fase en los bordes.
                        \item Resultado: 'Phasiness', sonido metálico y reverberante.
                    \end{itemize}
                """),
                ("La Solución", r"""
                    Debemos calcular la \textbf{Frecuencia Instantánea} y propagar la fase correctamente para el nuevo tiempo.
                """)
            ]),
            ("Fase Desenvuelta", [
                ("Phase Unwrapping", r"""
                    La fase salta entre $-\pi$ y $\pi$. Para interpolar, necesitamos la diferencia real:
                    \begin{equation*}
                        \Delta \phi = \text{princ}(\phi_{curr} - \phi_{prev} - \Omega_{esperada})
                    \end{equation*}
                    \begin{itemize}
                        \item $\Omega_{esperada}$: El avance de fase natural de ese bin.
                        \item Si corregimos esto, mantenemos la coherencia de la onda al estirar el tiempo.
                    \end{itemize}
                """)
            ])
        ],
        "task_name": "Slow-Motion Speech",
        "task_mission": "Implementar un Time-Stretcher extremo (400%%) para convertir voz en texturas ambientales.",
        "task_concepts": [
            r"Calculo de diferencias de fase entre frames sucesivos.",
            r"Acumulación de fase para síntesis (Phase Integration).",
            r"Estética 'PaulStretch': Sonidos etéreos y congelados.",
        ]
    },
    {
        "id": "07",
        "filename": "clase_07_sinusoidal",
        "title": "Modelado Sinusoidal (Spectral Modelling)",
        "sections": [
            ("Más allá de los Bins", [
                ("Picos vs Bins", r"""
                    La STFT es una rejilla fija. Los instrumentos reales tienen frecuencias que no caen exacto en un bin.
                    \vspace{0.3cm}
                    \textbf{Sinusoidal Modeling:}
                    \begin{itemize}
                        \item Encontrar los \textbf{Picos} locales en la magnitud.
                        \item Interpolar parabólicamente para hallar frecuencia exacta.
                    \end{itemize}
                """),
                ("Tracking (McAulay-Quatieri)", r"""
                    Conectar los picos de un frame al siguiente para formar \textbf{Trajectorias} (Partials).
                    \begin{itemize}
                        \item Nace y muere un parcial ("Birth/Death").
                        \item Permite manipulación elástica total.
                    \end{itemize}
                """)
            ]),
            ("Modelo SMS (Serra)", [
                ("Sines + Residual", r"""
                    Todo sonido se puede modelar como:
                    \begin{equation*}
                        x(t) = \sum A_k(t)\cos(\phi_k(t)) + e(t)
                    \end{equation*}
                    \begin{itemize}
                        \item \textbf{Parte Determinista:} Senoides (Armónicos).
                        \item \textbf{Parte Estocástica (Residual):} Ruido (Soplo, arco, fricción).
                    \end{itemize}
                """)
            ])
        ],
        "task_name": "The Morph",
        "task_mission": "Realizar un 'Morphing' híbrido entre dos instrumentos (ej. Oboe transformándose en Voz).",
        "task_concepts": [
            r"Análisis de picos espectrales.",
            r"Interpolación de parámetros: $f_{mix} = \alpha f_1 + (1-\alpha) f_2$.",
            r"Resíntesis aditiva (suma de senoides) 'banco de osciladores'.",
        ]
    },
    {
        "id": "08",
        "filename": "clase_08_sintesis",
        "title": "Síntesis Sustractiva y Chiptune",
        "sections": [
            ("Formas de Onda Primitivas", [
                ("El Bloque Básico", r"""
                    \begin{itemize}
                        \item \textbf{Senoidal:} Pura, sin armónicos.
                        \item \textbf{Cuadrada:} Solo armónicos impares ($1/n$). Sonido hueco/videojuego.
                        \item \textbf{Diente de Sierra:} Todos los armónicos ($1/n$). Brillante, cuerda/metal.
                        \item \textbf{Triangular:} Impares ($1/n^2$). Suave, casi flauta.
                    \end{itemize}
                """),
                ("Aliasing Digital", r"""
                    Si generamos matemáticamente una cuadrada perfecta, tiene armónicos infinitos.
                    \begin{itemize}
                        \item Al muestrear, los armónicos $> f_s/2$ se reflejan.
                        \item Produce suciedad digital. En Chiptune 8-bit, ¡esto es deseado!
                    \end{itemize}
                """)
            ]),
            ("Chips de Sonido Retro", [
                ("NES APU (2A03)", r"""
                    La arquitectura de la Nintendo (1985):
                    \begin{itemize}
                        \item 2 Canales de Onda Cuadrada (Melodía).
                        \item 1 Canal Triangular (Bajo).
                        \item 1 Canal de Ruido (Percusión/Explosiones).
                        \item 1 Canal DCM (Samples de baja calidad).
                    \end{itemize}
                    Limitaciones creativas estrictas.
                """)
            ])
        ],
        "task_name": "Chiptune Hero",
        "task_mission": "Sintetizar efectos de sonido icónicos (Moneda, Salto, Explosión) usando formas de onda primitivas.",
        "task_concepts": [
            r"Generación de Arrays con formas de onda (Square, Noise).",
            r"Sweep de Frecuencia: Modular la frecuencia rápidamente para efectos de 'Salto'.",
            r"Deterioro de bits (Bitcrushing) para autenticidad.",
        ]
    },
    {
        "id": "09",
        "filename": "clase_09_fm",
        "title": "Síntesis FM (Frecuencia Modulada)",
        "sections": [
            ("Teoría FM", [
                ("La Fórmula de Chowning", r"""
                    Modular la frecuencia de un oscilador con otro oscilador.
                    \begin{equation*}
                        y(t) = A \sin(2\pi f_c t + I \sin(2\pi f_m t))
                    \end{equation*}
                    \begin{itemize}
                        \item \textbf{Carrier ($f_c$):} Tono base.
                        \item \textbf{Modulator ($f_m$):} Define el timbre.
                        \item \textbf{Index ($I$):} Cantidad de armónicos (Brillo).
                    \end{itemize}
                """),
                ("Bandas Laterales (Sidebands)", r"""
                    Aparecen frecuencias en $f_c \pm k \cdot f_m$.
                    \begin{block}{Regla de Oro}
                        \begin{itemize}
                            \item $f_c / f_m$ Racional (1:2, 2:1) $\to$ Sonido Armónico (Clarinete, Oboe).
                            \item $f_c / f_m$ Irracional ($1:\sqrt{2}$) $\to$ Inarmónico (Campanas, Gongs).
                        \end{itemize}
                    \end{block}
                """)
            ])
        ],
        "task_name": "Metallic Textures",
        "task_mission": "Diseñar sonidos metálicos complejos (Campanas, Drones) usando FM simple.",
        "task_concepts": [
            r"Implementar la ecuación FM en vectores de tiempo.",
            r"Envolventes separadas para Amplitud e Índice de Modulación (Dinámica tímbrica).",
            r"Exploración de ratios inarmónicos.",
        ]
    },
    {
        "id": "10",
        "filename": "clase_10_ks",
        "title": "Modelado Físico: Karplus-Strong",
        "sections": [
            ("Simulando Cuerdas", [
                ("El Algoritmo KS", r"""
                    Un modelo simplificado pero increíblemente realista de una cuerda pulsada.
                    \begin{figure}
                        \centering
                        %% \includegraphics... Diagrama conceptual
                        Noise Burst $\to$ Delay Line $\to$ LowPass Filter $\to$ Output
                    \end{figure}
                    \begin{enumerate}
                        \item Llenar un buffer con Ruido Blanco ('Pluck').
                        \item Reproducir el buffer.
                        \item Tomar la salida, filtrarla levemente (promedio) y re-inyectarla al inicio.
                    \end{enumerate}
                """),
                ("Física Detrás", r"""
                    \begin{itemize}
                        \item \textbf{Delay $L$:} Largo de la cuerda ($f = f_s / L$).
                        \item \textbf{Filtro LowPass:} Pérdida de energía. Los agudos se pierden más rápido (fricción del aire).
                        \item \textbf{Resultado:} Empieza ruidoso, termina senoidal puro.
                    \end{itemize}
                """)
            ])
        ],
        "task_name": "Magic String",
        "task_mission": "Implementar el algoritmo Karplus-Strong para sintetizar una guitarra acústica.",
        "task_concepts": [
            r"Uso de Ring Buffers (Buffers circulares).",
            r"Filtro de promediado simple $y[n] = 0.5(x[n] + x[n-1])$.",
            r"Afinación precisa mediante interpolación del delay.",
        ]
    },
    {
        "id": "11",
        "filename": "clase_11_mir",
        "title": "MIR \\& Audio Fingerprinting",
        "sections": [
            ("Music Information Retrieval", [
                ("Features", r"""
                    Extraer información semántica de la señal cruda.
                    \begin{itemize}
                        \item \textbf{Bajo Nivel:} Zero-Crossing Rate, Spectral Centroid, MFCCs.
                        \item \textbf{Alto Nivel:} Acordes, BPM, Género, Key.
                    \end{itemize}
                """),
                ("El Algoritmo Shazam", r"""
                    ¿Cómo identificar una canción en ambiente ruidoso?
                    \textbf{Landmark-based Fingerprinting (Wang, 2003):}
                    \begin{enumerate}
                        \item Encontrar picos locales fuertes en el espectrograma (Constelación).
                        \item Formar pares (Anclas y Puntos Objetivo).
                        \item Hash = (Frec1, Frec2, DeltaTiempo).
                    \end{enumerate}
                    Es robusto al ruido porque los picos más fuertes sobreviven.
                """)
            ])
        ],
        "task_name": "Dumb Shazaam",
        "task_mission": "Crear un sistema de identificación de canciones resistente al ruido.",
        "task_concepts": [
            r"Peak Picking en 2D (Espectrograma).",
            r"Hashing geométrico.",
            r"Matching eficiente con diccionarios.",
        ]
    },
    {
        "id": "12",
        "filename": "clase_12_ai",
        "title": "IA y Audio Generativo",
        "sections": [
            ("Deep Learning en Audio", [
                ("Paradigmas", r"""
                    \begin{itemize}
                        \item \textbf{Discriminativo:} Clasificación (Género, Notas).
                        \item \textbf{Generativo:} Crear nuevo audio. (WaveNet, RAVE, DDSP).
                    \end{itemize}
                """),
                ("Difierentiable Digital Signal Processing (DDSP)", r"""
                    En lugar de que la IA genere samples crudos (difícil), que controle un Sintetizador (fácil).
                    \begin{equation*}
                        \text{Audio} = \text{Sinte}(f(t), a(t))
                    \end{equation*}
                    La red neuronal aprende a mover las perillas del sinte para imitar un sonido.
                """)
            ]),
            ("Optimización de Estilo", [
                ("Style Transfer", r"""
                    Definir una 'Pérdida' (Loss Function) que mida estilo.
                    \begin{equation*}
                        Loss = || S_{target} - S_{generated} ||^2
                    \end{equation*}
                    Usar descenso de gradiente para modificar el ruido de entrada hasta que suene como el objetivo.
                """)
            ])
        ],
        "task_name": "Neural Style",
        "task_mission": "Entender la 'Distancia Espectral' optimizando un sonido para que se parezca a otro (Timbre Matching).",
        "task_concepts": [
            r"Espectrogramas logarítmicos.",
            r"Descenso de gradiente estocástico (la base del Deep Learning).",
            r"Optimización iterativa.",
        ]
    }
]

def generate():
    for cls in CLASSES:
        # Build Concept Sections
        sections_str = ""
        for sec_title, slides in cls["sections"]:
            slides_content = ""
            for slide_title, slide_body in slides:
                slides_content += SIMPLE_SLIDE % {
                    "slide_title": slide_title,
                    "slide_body": slide_body
                }
            
            sections_str += CONCEPT_SLIDE_TEMPLATE % {
                "section_title": sec_title,
                "slides_content": slides_content
            }
        
        # Build Task Concepts
        task_concept_str = "\n        ".join([fr"\item {c}" for c in cls["task_concepts"]])

        # Fill Template
        content = TEMPLATE.replace("#concepts_section#", sections_str) % {
            "class_num": cls["id"],
            "title": cls["title"],
            "task_num": cls["id"],
            "task_name": cls["task_name"],
            "task_mission": cls["task_mission"],
            "task_concepts": task_concept_str
        }

        # Write File
        fname = f"{cls['filename']}.tex"
        with open(fname, "w") as f:
            f.write(content)
        print(f"Generated {fname}")

if __name__ == "__main__":
    generate()
