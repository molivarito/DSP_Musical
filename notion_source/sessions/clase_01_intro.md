# Clase 01: Introducción y Fundamentos

## Hoja de Ruta de Hoy
1. Filosofía del Curso
2. Audio Digital 101
3. La Anatomía de un WAV
4. Desafío Semanal 01

---

## 1. Filosofía del Curso

### ¿Qué vamos a aprender?
**Objetivo:** Entender el audio digital desde sus moléculas (bits) hasta la inteligencia artificial.
- **Módulo 1: Fundamentos:** Bytes, Filtros, Delays.
- **Módulo 2: Espectro:** FFT, Vocoders, Morphing.
- **Módulo 3: Creación:** Síntesis FM, Modelado Físico, AI.

### Metodología "Active Learning"
Olvida las clases de 3 horas de ecuaciones en la pizarra.
- **Fun Tasks (Semanales):** Desafíos de código creativos.
- **Proyectos (Hitos):** Construcción de herramientas complejas.
- **Showcase:** Cada clase empieza mostrando TU tarea.

---

## 2. Audio Digital 101

### Sonido Analógico vs Digital
- **Analógico:** Continuo en tiempo y amplitud. Infinitos detalles.
- **Digital:** Discreto en tiempo ($f_s$) y amplitud (bits). Una lista de números.

### Sampling Rate ($f_s$)
¿Cuántas fotos por segundo tomamos del sonido?
- **Nyquist-Shannon:** $f_s > 2 \times f_{max}$
- **CD Quality:** 44,100 Hz (Cubre hasta 22 kHz).

---

## 3. La Anatomía de un WAV
No es magia, son bytes. Un archivo WAV tiene dos partes:
1. **Header (Cabecera):** Los primeros 44 bytes. Dice: "Soy un WAV", "Tengo 2 canales", "44100 Hz".
2. **Payload (Datos):** El resto del archivo. Son las muestras de audio (PCM).

### Bytes Crudos
Si abrimos un WAV como texto/hexadecimal:
`52 49 46 46 24 08 00 00 57 41 56 45 66 6D 74 20 ...`
`|R  I  F  F| Size      |W  A  V  E| f  m  t   | ...`

> **¡Cuidado!** Si rompes el Header, el reproductor no sabrá qué hacer. Si rompes el Payload, crearás **Glitch Art**.

---

## 4. Desafío Semanal 01

### Task 01: The Glitch Art
**Tu Misión:** Escribir un script en Python que corrompa un archivo de audio INTENCIONALMENTE, pero manteniéndolo reproducible.

**Reglas:**
1. Leer el archivo como `bytes` (modo 'rb').
2. NO tocar los primeros 44 bytes (Header).
3. Modificar aleatoriamente bytes del cuerpo.
4. Guardar y escuchar el resultado.
