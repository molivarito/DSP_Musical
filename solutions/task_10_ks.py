# Task 10: Magic String (Karplus-Strong) - Solution (Golden Script)
# Objetivo: Modelado físico de cuerda pulsada mediante algoritmo KS.

import numpy as np
import scipy.io.wavfile as wav
import matplotlib.pyplot as plt
import os

# Config
OUTPUT_FILE = "solutions/output/ks_string.wav"

def karplus_strong(freq, fs, duration):
    """
    Genera una nota usando KS.
    L = fs / freq
    """
    N = int(fs * duration)
    L = int(fs / freq) # Longitud del delay determina el tono
    
    # 1. Burst Inicial (Excitación)
    # Llenamos el delay line con ruido blanco (un "pluck" enérgico)
    y = np.zeros(N)
    
    # El "estado" inicial del delay es ruido
    # Usamos ruido solo para los primeros L samples
    noise_burst = (np.random.rand(L) - 0.5)
    y[:L] = noise_burst
    
    # 2. Feedback Loop con Low Pass
    # y[n] = 0.5 * (y[n-L] + y[n-L-1])
    # En Python, iterar es lento, pero mostraremos la lógica.
    # Para optimizar usamos un puntero.
    
    # Versión simple iterativa (para que se entienda la fórmula)
    # Como el buffer 'y' ya tiene el ruido en [0..L], empezamos desde L
    
    # Decay factor (0.99 para que dure más, 0.5 es muy seco si el filtro es muy agresivo)
    # El algoritmo original es 0.5 * (...), que implica promedio exacto (LP fuerte)
    # Para cuerdas más brillantes o largas se usan filtros más sutiles.
    
    # KS Stardard: alpha = 1.0 (promedio simple tiene ganancia < 1 en agudos)
    # Ecuación: y[n] = 0.99 * 0.5 * (y[n-L] + y[n-(L+1)])
    
    decay = 0.996 # Cuánto dura la nota
    
    for n in range(L, N):
        # Promedio de los dos valores previos en el delay (filtro lowpass básico)
        avg = 0.5 * (y[n-L] + y[n-L-1])
        y[n] = avg * decay

    return y

def run():
    fs = 44100
    duration = 4.0
    
    # Generar un acorde (Do Mayor: C3, E3, G3)
    freqs = [130.81, 164.81, 196.00, 261.63] # Do3, Mi3, Sol3, Do4
    
    mixed = np.zeros(int(fs * duration))
    
    print("Rasgueando cuerdas virtuales...")
    
    # Simulamos un "Strum" (retraso en el inicio de cada nota)
    strum_delay = 0.05 # 50ms entre cuerdas
    
    for i, f in enumerate(freqs):
        string_sig = karplus_strong(f, fs, duration)
        
        # Desplazar en el tiempo (Strum)
        start_idx = int(i * strum_delay * fs)
        end_idx = min(start_idx + len(string_sig), len(mixed))
        length = end_idx - start_idx
        
        mixed[start_idx:end_idx] += string_sig[:length]

    # Normalizar
    mixed = mixed / np.max(np.abs(mixed)) * 0.9

    # Guardar
    os.makedirs("solutions/output", exist_ok=True)
    wav.write(OUTPUT_FILE, fs, (mixed * 32767).astype(np.int16))
    print(f"KS String Chord listo en: {OUTPUT_FILE}")

    # Plot
    plt.figure(figsize=(10, 6))
    plt.subplot(2, 1, 1)
    plt.title("Karplus-Strong Chord (Strummed)")
    plt.plot(mixed)
    
    plt.subplot(2, 1, 2)
    plt.title("Zoom-in (Waveform Periodicity)")
    plt.plot(mixed[10000:11000]) # Zoom para ver la forma de onda cuasi-periódica
    
    plt.tight_layout()
    plt.savefig("solutions/output/ks_plot.png")
    print("Plot guardado en solutions/output/ks_plot.png")

if __name__ == "__main__":
    run()
