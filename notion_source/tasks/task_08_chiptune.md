# Desafío Semanal 08: "Chiptune Hero"

> *"8 bits son suficientes para salvar a la princesa."*

## Contexto Creativo
La estética de los videojuegos de los 80s (NES, GameBoy) dependía de chips de sonido con capacidades muy limitadas. No había samples, solo osciladores básicos. Tu misión es recrear esa magia de baja fidelidad sintetizando efectos de sonido clásicos.

## El Desafío (The Goal)
Debes sintetizar exactamente 3 efectos de sonido (SFX) usando solo formas de onda primitivas (Cuadrada, Triangular, Ruido):
1. **Un Salto (Jump):** Onda cuadrada con sweep de frecuencia ascendente.
2. **Una Moneda (Coin):** Arpegio ultra-rápido de dos notas cuadradas.
3. **Una Explosión:** Ruido blanco con caída de volumen rápida y filtrado agresivo.

## Instrucciones Técnicas
1. **Formas de Onda:** Implementa funciones que generen arrays de `Square`, `Triangle` y `Noise`.
2. **Frequency Sweeps:** Para el salto, la frecuencia debe cambiar frame a frame: $f(t) = f_{start} + \Delta f \cdot t$.
3. **Envolventes AD (Attack-Decay):** Todos los efectos deben tener ataques rápidos y decaimientos exponenciales para sonar "percusivos".
4. **Aliasing Control (o falta de él):** Puedes usar un samplerate bajo (ej. 22050 Hz) para aumentar el carácter retro.
5. **Bitcrushing (Bonus):** Cuantiza la amplitud a 4 u 8 bits para ese sonido "sucio" característico.

## Rúbrica de Showcase (30%)
- **Cool Factor (10%):** ¿Tus efectos suenan a Super Mario o a ruido estático molesto?
- **Correctitud (10%):** ¿Se usaron solo formas de onda simples y envolventes (sin samples externos)?
- **Explicación (10%):** Explicar por qué la onda cuadrada suena tan distinta a la senoidal (contenido armónico).

## Material de Apoyo
- **Lectura:** Documentación de la NES APU (2A03).
- **Herramienta:** Inspírate en `sfxr` o `bfxr`.
