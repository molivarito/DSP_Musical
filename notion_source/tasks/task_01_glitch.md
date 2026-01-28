# Desafío Semanal 01: "The Glitch Art"

> *"En el error digital reside una estética oculta. Tu tarea es encontrarla sin romper el archivo."*

## Contexto Creativo
Eres un artista sonoro experimental. Te has aburrido de la perfección del audio digital de 24-bits. Quieres explorar qué sucede cuando los datos crudos se corrompen intencionalmente. Tu objetivo es hacer "Data Moshing" auditivo: destruir la información, pero mantener la estructura necesaria para que el reproductor siga funcionando.

## El Desafío (The Goal)
Tu misión es escribir un script en Python que abra un archivo `.wav` como **datos binarios puros** (bytes), altere zonas aleatorias de su contenido (payload), pero **respete intacto el encabezado (Header)** para que el archivo siga siendo reproducible.
El resultado debe sonar reconocible pero violentamente transformado: ruidos digitales, saltos, clics rítmicos y texturas agresivas.

## Instrucciones Técnicas
1. **Lectura Raw:** Carga un archivo WAV usando `open(archivo, 'rb')`. Lee todos los bytes.
2. **Header Preservation:** Identifica los primeros 44 bytes (Standard WAV Header). **¡No los toques!**
3. **Byte Bending:** Itera sobre el resto de los bytes (el payload de audio).
   - Reemplaza chunks aleatorios por ceros, por ruido aleatorio, o repite fragmentos.
   - Bonus: Invierte bits específicos u opera con XOR sobre los datos.
4. **Escritura:** Guarda el resultado en un nuevo archivo `.wav`.
5. **Validación:** Comprueba que abra en un reproductor común (VLC, QuickTime).

## Rúbrica de Showcase (30%)
- **Cool Factor (10%):** ¿Lograste un glitch estéticamente interesante o es solo ruido blanco molesto?
- **Correctitud (10%):** ¿El archivo es reproducible? (Si el header está roto, es un 0 en esta parte).
- **Explicación (10%):** Explicar qué bytes modificaste y por qué sonó así.

## Material de Apoyo
- **Recurso:** Estructura de archivo WAV (RIFF Header specification).
- **Tip:** Si modificas el byte de "Block Align" o "Sample Rate" en el header, el reproductor fallará o reproducirá a otra velocidad/pitch (¡lo cual también puede ser un efecto interesante si es controlado!).
