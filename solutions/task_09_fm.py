# Task 09: Metallic Textures (FM Synthesis) - Solution (Golden Script)
# Objetivo: Síntesis FM para crear campanas inarmónicas.

import numpy as np
import scipy.io.wavfile as wav
import matplotlib.pyplot as plt
import os

# Config
OUTPUT_FILE = "solutions/output/fm_bell.wav"

def run():
    fs = 44100
    duration = 4.0
    t = np.linspace(0, duration, int(fs * duration))
    
    # Parametros FM (Campana Clásica)
    # Ratios inarmónicos (ej. 1 : 1.414) generan espectros metálicos
    f_carrier = 200.0 # Pitch fundamental
    ratio = 1.0 / np.sqrt(2) # Inarmónico
    f_modulator = f_carrier * ratio
    
    # Modulation Index (I): define el brillo/cantidad de bandas laterales
    # Para una campana, el "gong" inicial es brillante (I alto) y decae a senoidal pura (I bajo)
    
    # Envolvente para el Indice (I)
    # Decaimiento exponencial
    I_max = 10.0 # Mucho ancho de banda al inicio
    mod_index_env = I_max * np.exp(-3 * t) 
    
    # Envolvente de Amplitud (A)
    # También decae, pero un poco más largo
    amp_env = np.exp(-1.0 * t)
    
    # Ecuación FM:
    # y(t) = A(t) * sin(2pi*fc*t + I(t) * sin(2pi*fm*t))
    # Nota: Matemáticamente es más correcto integrar la frecuencia instantaneous,
    # pero para pitch estático, la fórmula de fase directa funciona.
    
    carrier_phase = 2 * np.pi * f_carrier * t
    modulator_phase = 2 * np.pi * f_modulator * t
    
    modulator_signal = np.sin(modulator_phase)
    
    # FM Core
    y = amp_env * np.sin(carrier_phase + mod_index_env * modulator_signal)
    
    # Normalizar
    y = y / np.max(np.abs(y)) * 0.9

    # Guardar
    os.makedirs("solutions/output", exist_ok=True)
    wav.write(OUTPUT_FILE, fs, (y * 32767).astype(np.int16))
    print(f"FM Bell lista en: {OUTPUT_FILE}")

    # Plot
    plt.figure(figsize=(10, 8))
    
    plt.subplot(3, 1, 1)
    plt.title(f"Waveform (Carrier={f_carrier}Hz, Ratio={ratio:.2f})")
    plt.plot(t[:2000], y[:2000]) # Zoom al ataque
    
    plt.subplot(3, 1, 2)
    plt.title("Modulation Index Envelope (Brightness)")
    plt.plot(t, mod_index_env)
    
    plt.subplot(3, 1, 3)
    plt.title("Spectrogram (Note the partials decaying)")
    plt.specgram(y, Fs=fs, NFFT=1024, noverlap=512, cmap='inferno')
    plt.ylim(0, 5000) # Foco en bajos/medios
    
    plt.tight_layout()
    plt.savefig("solutions/output/fm_plot.png")
    print("Plot guardado en solutions/output/fm_plot.png")

if __name__ == "__main__":
    run()
