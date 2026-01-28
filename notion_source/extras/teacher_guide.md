# Bitácora Docente 2025 — Análisis y Síntesis de Señales Musicales

## Panorama General (Estructura del Curso)

El curso está diseñado como un viaje desde la señal cruda hacia la inteligencia artificial:

- **Módulo 1: Fundamentos (S1-4)**
    - 01: Glitch Art
    - 02: Convolución
    - 03: Auto-Wah
    - 04: Dub Echo
- **Módulo 2: Espectro (S5-8)**
    - 05: STFT Robot
    - 06: Phase Vocoder
    - 07: Sinusoidal
    - 08: Chiptune
- **Módulo 3: Creación (S9-12)**
    - 09: Síntesis FM
    - 10: Karplus-Strong
    - 11: Audio Fingerprint
    - 12: Neural Style
- **Módulo 4: Evaluación**
    - Seminarios
    - Proyecto Final

## Metodología: Peer Teaching (Seminarios)

La clase se basa en que **los estudiantes enseñan** (Bloque 1) y **programan** (Bloque 2).

- **Rol del Profesor:** Moderador, "Fact-checker" en tiempo real y líder del taller de código.
- **Rol del Estudiante:** Un grupo expone el tema de la semana usando los "Seminar Kits".
- **Evaluación:** Rúbrica de seminario (Claridad, rigor técnico, calidad de demos).

## Roadmap Semanal (The Cheat Sheet)

| Sem | Tema (Seminario) | Fun Task (Taller) | Prep & Moderación |
| :--- | :--- | :--- | :--- |
| **M1** | **Fundamentos y Tiempo** | | |
| 01 | Bytes & Bits | **01 The Glitch Art** <br> *Manipular bytes crudos* | **Script:** Leer WAV con `open('rb')` y cambiar 1 byte. <br> **Leer:** Steiglitz Cap 1. |
| 02 | Convolución | **02 Impossible Spaces** <br> *IRs creativas* | **Demo:** Graba palmada real como IR. <br> **Leer:** DAFX Cap 2 (LTI). |
| 03 | Filtros LTI | **03 Auto-Wah Funk** <br> *Envelope Follower* | **Check:** Fórmula del Env. Follower. <br> **Leer:** DAFX Cap 2.3. |
| 04 | Delays | **04 Dub Echo** <br> *Feedback Saturado* | **Demo:** Feedback >1 y saturación. <br> **Leer:** Smith (Physical Audio). |
| **M2** | **Espectro y Transformadas** | | |
| 05 | STFT Basics | **05 Robot Voice** <br> *Phase=0* | **Analogía:** Fase como "tiempo relativo". <br> **Leer:** SASP Cap 8. |
| 06 | Phase Vocoder | **06 Slow-Mo Speech** <br> *Time Stretch* | **Demo:** Phasiness (error de fase). <br> **Leer:** DAFX Cap 7. |
| 07 | Sinusoidal | **07 The Morph** <br> *Timbre A -> B* | **Visual:** Tracks de McAulay-Quatieri. <br> **Leer:** Paper SMS (X. Serra). |
| 08 | Síntesis 101 | **08 Chiptune Hero** <br> *8-bit SFX* | **Historia:** NES APU y Aliasing. <br> **Leer:** Videos sobre Chiptune. |
| **M3** | **Creación Avanzada** | | |
| 09 | Síntesis FM | **09 Metallic Textures** <br> *Drones Inarmónicos* | **Tip:** Ratio 1:sqrt(2) (Campanas). <br> **Leer:** Chowning 1973. |
| 10 | Modelado Físico | **10 Magic String** <br> *Karplus-Strong* | **Demo:** Ruido vs Sawtooth en buffer. <br> **Leer:** Smith (Physical Audio). |
| 11 | MIR | **11 Dumb Shazaam** <br> *Fingerprinting* | **Code:** `find_peaks` en espectrograma. <br> **Leer:** Paper Shazam (Wang). |
| 12 | AI Audio | **12 Neural Style** <br> *Timbre Transfer* | **Demo:** Colab con RAVE/DDSP. <br> **Leer:** GitHub de RAVE. |

## Checklist Antes de Clase
- [ ] ¿Contacté al **Grupo del Seminario** para ver si necesitan ayuda?
- [ ] ¿Tengo las slides de respaldo por si el grupo falla?
- [ ] ¿Tengo el código de la *Fun Task* resuelto para el taller?
- [ ] ¿He descargado los audios de ejemplo?
