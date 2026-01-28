# Clase 11: MIR & Audio Fingerprinting

## Hoja de Ruta
1. Music Information Retrieval
2. El Algoritmo Shazam
3. El Desafío Semanal

---

## 1. Music Information Retrieval

### Features
Extraer información semántica de la señal cruda.
- **Bajo Nivel:** Zero-Crossing Rate, Spectral Centroid, MFCCs.
- **Alto Nivel:** Acordes, BPM, Género, Key.

---

## 2. El Algoritmo Shazam
¿Cómo identificar una canción en ambiente ruidoso?
**Landmark-based Fingerprinting (Wang, 2003):**
1. Encontrar picos locales fuertes en el espectrograma (Constelación).
2. Formar pares (Anclas y Puntos Objetivo).
3. Hash = (Frec1, Frec2, DeltaTiempo).

Es robusto al ruido porque los picos más fuertes sobreviven.

---

## 3. El Desafío Semanal

### Task 11: Dumb Shazaam
**Misión:** Crear un sistema de identificación de canciones resistente al ruido.

**Concepts in Action:**
- Peak Picking en 2D (Espectrograma).
- Hashing geométrico.
- Matching eficiente con diccionarios.
