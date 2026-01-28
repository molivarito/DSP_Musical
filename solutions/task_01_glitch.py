# Task 01: The Glitch Art - Solution (Golden Script)
# Objetivo: Manipular audio a nivel de byte sin destruir el header WAV.

import os
import random
import shutil

# Config
INPUT_FILE = "solutions/audio/test_sine.wav"
OUTPUT_FILE = "solutions/output/glitch_art.wav"
HEADER_SIZE = 44 # Standard WAV header size (puede variar, pero 44 es safe bet)

# Asegurar directorios
os.makedirs("solutions/output", exist_ok=True)
if not os.path.exists(INPUT_FILE):
    print(f"Error: No existe {INPUT_FILE}. Ejecuta generate_sample.py primero.")
    exit()

def glitch_file(input_path, output_path, intensity=0.01):
    """
    Lee un archivo en modo binario, salta el header, y corrompe bytes al azar.
    intensity: Probabilidad de modificar un byte (0.0 a 1.0)
    """
    try:
        with open(input_path, "rb") as f_in:
            data = bytearray(f_in.read())
        
        # Separar Header y Payload
        header = data[:HEADER_SIZE]
        payload = data[HEADER_SIZE:]
        
        # Validar que sea un archivo suficientemente grande
        if len(payload) == 0:
            print("El archivo es demasiado pequeño o solo tiene header.")
            return

        print(f"File Size: {len(data)} bytes | Header: {len(header)} | Payload: {len(payload)}")
        
        # GLITCHING LOOP
        # Iteramos sobre el payload y modificamos bytes al azar
        mod_count = 0
        for i in range(len(payload)):
            if random.random() < intensity:
                # Opciones de glitch:
                # 1. Random byte replacement
                # 2. Bitwise operation (XOR)
                op = random.choice(['replace', 'xor'])
                
                if op == 'replace':
                    payload[i] = random.randint(0, 255)
                elif op == 'xor':
                    payload[i] = payload[i] ^ random.randint(1, 127) # XOR sutil
                
                mod_count += 1
        
        # Reconstruir archivo
        new_data = header + payload
        
        with open(output_path, "wb") as f_out:
            f_out.write(new_data)
            
        print(f"Glitch completado! {mod_count} bytes modificados ({mod_count/len(payload)*100:.2f}%).")
        print(f"Guardado en: {output_path}")

    except Exception as e:
        print(f"Ocurrió un error: {e}")

if __name__ == "__main__":
    print("--- Generando Glitch Art ---")
    # Intensidad muy baja para que siga sonando "musical" pero roto
    glitch_file(INPUT_FILE, OUTPUT_FILE, intensity=0.0005) 
