# 🍎 Bitácora Docente: Análisis y Síntesis de Señales Musicales 2025

Esta es tu hoja de ruta operativa. Formato simplificado para visualización rápida.

## 🧠 Panorama General (Course Mindmap)

```text
BLOQUE 1: ATOMS (Semanas 1-4)
[Fundamentos & Tiempo]
    |
    |-- Bases:  Audio Digital (Bytes) -> Convolución (Sistemas LTI)
    |-- FX:     Filtros Dinámicos (Wah) -> Delays & Feedback (Dub)
    |
    v
BLOQUE 2: SPECTRA (Semanas 5-8)
[Frecuencia & Análisis]
    |
    |-- STFT:   Ventanas -> Espectrogramas -> Fase (Robot)
    |-- Time:   Phase Vocoder (Time Stretching)
    |-- Model:  Sinusoidal Tracking (Morphing)
    |-- Synth:  Generación de Ondas (Chiptune)
    |
    v
BLOQUE 3: CREATION (Semanas 9-12)
[Síntesis Avanzada & IA]
    |
    |-- FM:     Modulación de Frecuencia (Texturas)
    |-- Phys:   Karplus-Strong (Cuerdas Físicas)
    |-- MIR:    Audio Fingerprinting (Shazam)
    |-- AI:     Neural Style Transfer (Timbre)
    |
    v
PROYECTO FINAL (Semanas 13-15)
[Integración]
```

---

## 📅 Roadmap Semanal (The Cheat Sheet)

| Sem | Tema Principal | Fun Task (Desafío) | 👨‍🏫 Teacher's Prep (Tu Tarea) |
| :--- | :--- | :--- | :--- |
| **01** | **Bytes & Bits** | `01_Glitch` <br> *Manipular bytes crudos* | **Script Python:** Leer WAV con `open('rb')` y cambiar 1 byte. <br> **Leer:** Steiglitz Cap 1. |
| **02** | **Convolución** | `02_Imposibles` <br> *IRs creativas* | **Demo:** Graba una palmada real y úsala de IR. <br> **Leer:** DAFX Cap 2 (LTI Systems). |
| **03** | **Filtros (LTI)** | `03_AutoWah` <br> *Envelope Follower* | **Code Check:** Revisa la fórmula del Envelope Follower. <br> **Leer:** DAFX Cap 2.3. |
| **04** | **Delays** | `04_DubEcho` <br> *Feedback Saturado* | **Demo:** Feedback > 1.0 (Explosión controlada). <br> **Leer:** Smith (Physical Audio) -> Delay Lines. |
| | | | |
| **05** | **STFT Basics** | `05_Robot` <br> *Phase=0* | **Analogía:** Explica la Fase como "tiempo relativo". <br> **Leer:** SASP (Smith) Cap 8. |
| **06** | **Phase Vocoder** | `06_SlowMo` <br> *Xtreme Stretch* | **Demo:** "Phasiness" (cómo suena el error de fase). <br> **Leer:** DAFX Cap 7. |
| **07** | **Sinusoidal** | `07_Morph` <br> *Timbre A -> B* | **Visual:** Muestra tracks sinusoidales (McAulay-Quatieri). <br> **Leer:** Paper Xavier Serra (SMS). |
| **08** | **Síntesis Bases**| `08_Chiptune` <br> *8-bit SFX* | **Historia:** Videos sobre la NES APU. <br> **Demo:** Aliasing en ondas cuadradas simples. |
| | | | |
| **09** | **Síntesis FM** | `09_Metallic` <br> *Drones Inarmónicos* | **Tip:** Ratio $1:\sqrt{2}$ para sonidos de campana. <br> **Leer:** Chowning 1973. |
| **10** | **Karplus-Strong**| `10_MagicString`<br> *Cuerda Infinita* | **Demo:** Ruido blanco vs Diente de sierra en el buffer. <br> **Leer:** Smith (Physical Audio). |
| **11** | **MIR (Retrieval)**| `11_DumbShazaam`<br> *Fingerprinting* | **Code:** Muestra `scipy.signal.find_peaks` en vivo. <br> **Leer:** Paper Shazam (Wang). |
| **12** | **AI Audio** | `12_NeuralStyle`<br> *Timbre Transfer* | **Demo:** Colab con RAVE/DDSP corriendo en vivo. <br> **Repo:** GitHub de RAVE. |

## ✅ Checklist de Preparación (Antes de Clase)
*   [ ] ¿Tengo el PDF de la clase (Slides) compilado?
*   [ ] ¿Tengo el código de la "Fun Task" resuelto por mí para mostrar si se traban?
*   [ ] ¿Tengo el dataset/audio de ejemplo descargado (no confiar en el WiFi)?
