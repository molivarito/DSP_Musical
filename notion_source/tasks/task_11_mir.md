# Desafío Semanal 11: "Dumb Shazaam"

> *"Tu algoritmo es sordo, pero sorprendentemente bueno para reconocer 'Despacito'."*

## Contexto Creativo
Shazam cambió el mundo identificando música en bares ruidosos. Su secreto no es IA avanzada, sino geometría simple sobre espectrogramas. Tu misión es crear una versión "tonta" (Dumb) pero funcional que pueda identificar cuál de las 5 canciones de una base de datos está sonando en un archivo de prueba con ruido.

## El Desafío (The Goal)
Debes implementar un sistema de **Audio Fingerprinting** simplificado:
1. **Constelaciones:** Detectar picos prominentes (frecuencia, tiempo) en el espectrograma.
2. **Hashing:** Crear "huellas" o hashes combinando pares de picos cercanos.
3. **Matching:** Comparar los hashes de una grabación ruidosa con los de la base de datos y encontrar la que tenga más coincidencias alineadas en el tiempo.

## Instrucciones Técnicas
1. **Fingerprinting:** Usa `scipy.signal.find_peaks` o similar sobre un espectrograma (STFT). Filtra para quedarte solo con los picos más fuertes (ej. top 50 por frame).
2. **Fingerprint:** Para cada pico (ancla), busca otro pico en una "zona objetivo" futura cercana. Guarda la tupla $(f1, f2, \Delta t)$ como el hash.
3. **Database:** Procesa 3 o 4 canciones en WAV y guarda sus listas de hashes en un diccionario/JSON.
4. **Query:** Toma un clip de 10 segundos de una de esas canciones, agrégale ruido blanco, y extrae sus hashes.
5. **Match:** Cuenta cuántos hashes del query coinciden con cada canción de la DB. ¡La ganadora es la canción!

## Rúbrica de Showcase (30%)
- **Cool Factor (10%):** Demostración en vivo: Reproducir una canción en el celu y que el script diga el nombre.
- **Correctitud (10%):** ¿Es robusto al ruido blanco? (Prueba con diferentes SNR).
- **Explicación (10%):** Explicar por qué usar pares de picos es mejor que usar picos individuales.

## Material de Apoyo
- **Lectura:** Paper original de Wang (Shazam, 2003).
- **Tip:** No necesitas una base de datos SQL, usa un diccionario de Python en memoria para esta prueba conceptual.
