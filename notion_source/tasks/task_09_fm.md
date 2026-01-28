# Desafío Semanal 09: "Metallic Textures"

> *"El espacio exterior suena como una campana gigante golpeada por una fórmula matemática."*

## Contexto Creativo
La síntesis FM (Frecuencia Modulada), popularizada por el Yamaha DX7 en los 80s, demostró que se podían crear sonidos increíblemente complejos y "metálicos" con solo dos osciladores senoidales. Tu misión es diseñar un drone o paisaje sonoro de ciencia ficción que evolucione en el tiempo.

## El Desafío (The Goal)
Debes implementar un sintetizador FM simple de 2 operadores ($Modulador \to Portadora$) y automatizar el **Índice de Modulación ($I$)** para crear una textura que pase de "puro" a "caótico".
La ecuación base es:
$$ y(t) = A \cdot \sin(2\pi f_c t + I(t) \cdot \sin(2\pi f_m t)) $$
Lo crucial es la relación $C:M$ (Ratio Portadora:Moduladora) inarmónico (ej. $1:\sqrt{2}$) para obtener timbres metálicos (campanas, gongs).

## Instrucciones Técnicas
1. **Osciladores:** Implementa dos osciladores senoidales.
2. **Ratios Inarmónicos:** Fija $f_c$ en una frecuencia base (ej. 200 Hz) y $f_m = f_c \cdot 1.414$ (raíz de 2 es excelente para inarmonicidad).
3. **Automatización de $I(t)$:** Haz que el índice de modulación varíe lentamente (LFO lento o Envolvente) desde 0 hasta 10. Observa cómo aparecen las bandas laterales (Sidebands) de Bessel.
4. **Stereo Spread (Bonus):** Haz dos sintetizadores FM (Canal L y R) con parámetros ligeramente distintos para crear una imagen estéreo masiva.

## Rúbrica de Showcase (30%)
- **Cool Factor (10%):** ¿Suena como el soundtrack de Blade Runner o interstelar?
- **Correctitud (10%):** ¿La implementación es FM verdadera (modulando la frecuencia/fase) y no suma de señales?
- **Explicación (10%):** Explicar qué relación C:M usaste y por qué suena inarmónico.

## Material de Apoyo
- **Lectura:** Artículo fundacional de John Chowning (1973).
- **Recurso:** Gráficos de Funciones de Bessel (para entender las bandas laterales).
