# Task 04: Dub Echo - Solution (Golden Script)
# Objetivo: Delay Line con Feedback y Saturación (Tape Echo simulation).

import numpy as np
import scipy.io.wavfile as wav
import matplotlib.pyplot as plt
import os

# Config
INPUT_FILE = "solutions/audio/test_sine.wav"
OUTPUT_FILE = "solutions/output/dubecho.wav"

def load_wav(path):
    fs, data = wav.read(path)
    if data.dtype == np.int16:
        data = data / 32768.0
    return fs, data

def run():
    if not os.path.exists(INPUT_FILE):
        print(f"Error: {INPUT_FILE} no existe.")
        return

    fs, x = load_wav(INPUT_FILE)
    N = len(x)
    
    # Parametros Delay
    bpm = 120
    note_div = 3/4 # Dotted Eight Note (Tipico Dub)
    delay_sec = (60.0 / bpm) * note_div
    delay_samples = int(delay_sec * fs)
    
    feedback = 1.1 # ¡Mayor a 1.0! Para probar que la saturación salva el día
    saturation_limit = 0.95
    
    print(f"Delay Time: {delay_sec:.3f}s ({delay_samples} samples)")
    print(f"Feedback: {feedback} (Unstable!) - Saturation ON")
    
    # Buffer Circular
    # Longitud suficiente para el delay maximo
    # Un "Ring Buffer" real escribiría y leería con punteros % L
    # Aquí simularemos la delay line de forma eficiente en Python
    # Yendo muestra por muestra es lento en Python puro, pero pedagógico.
    
    y = np.zeros(N)
    
    # Delay Line
    # buffer de memoria
    dline = np.zeros(delay_samples + 1) 
    w_ptr = 0 # Write pointer
    
    for n in range(N):
        inp = x[n]
        
        # Leer del delay (hace delay_samples atrás)
        # r_ptr está fijo relativo a w_ptr en delay simple
        r_ptr = (w_ptr + 1) % len(dline) # El valor más viejo
        
        delayed_sig = dline[r_ptr]
        
        # Feedback process
        fb_sig = delayed_sig * feedback
        
        # --- SATURATION (The "Tape" Effect) ---
        # Soft clipping con tanh para evitar explosión digital
        fb_sig = np.tanh(fb_sig)
        
        # Opcional: Filtro LowPass en el feedback (Dark Echo)
        # (Omitido por simplicidad, pero iría aquí: fb_sig = filter(fb_sig))
        
        # Output mix
        y[n] = inp + delayed_sig * 0.7 
        
        # Escribir al delay buffer
        # Input + Feedback entra al delay
        write_val = inp + fb_sig
        
        # Overwrite buffer
        dline[w_ptr] = write_val
        
        # Advance pointer
        w_ptr = (w_ptr + 1) % len(dline)

    # Normalizar salida
    y = y / np.max(np.abs(y)) * 0.9

    # Guardar
    os.makedirs("solutions/output", exist_ok=True)
    wav.write(OUTPUT_FILE, fs, (y * 32767).astype(np.int16))
    print(f"Dub Echo listo en: {OUTPUT_FILE}")

    # Plot
    plt.figure(figsize=(10, 6))
    plt.subplot(2, 1, 1)
    plt.title("Input Signal")
    plt.plot(x)
    plt.grid(True)
    
    plt.subplot(2, 1, 2)
    plt.title("Dub Echo Output (Feedback > 1.0 + Tanh)")
    plt.plot(y)
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig("solutions/output/dubecho_plot.png")
    print("Plot guardado en solutions/output/dubecho_plot.png")

if __name__ == "__main__":
    run()
