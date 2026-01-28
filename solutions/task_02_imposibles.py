# Task 02: Impossible Spaces - Solution (Golden Script)
# Objetivo: Convolución creativa para simular espacios acústicos irreales.

import numpy as np
import scipy.io.wavfile as wav
import scipy.signal as signal
import matplotlib.pyplot as plt
import os

# Config
INPUT_FILE = "solutions/audio/test_sine.wav"
OUTPUT_FILE = "solutions/output/impossible_space.wav"

def load_wav(path):
    fs, data = wav.read(path)
    # Convertir a float -1..1
    if data.dtype == np.int16:
        data = data / 32768.0
    return fs, data

def generate_impulse_response(fs, duration_sec=1.0):
    """Genera una IR sintética: Ruido blanco con decaimiento exponencial"""
    t = np.linspace(0, duration_sec, int(fs * duration_sec))
    noise = np.random.normal(0, 0.5, len(t))
    envelope = np.exp(-5 * t) # Decaimiento rápido
    return noise * envelope

def run():
    # 1. Cargar Audio Seco
    if not os.path.exists(INPUT_FILE):
        print("Corre generate_sample.py primero!")
        return
    
    fs, dry_signal = load_wav(INPUT_FILE)
    print(f"Audio cargado. FS: {fs}, Samples: {len(dry_signal)}")

    # 2. Generar Impulse Response (IR) "Imposible"
    # Podría ser un archivo cargado, pero aquí lo sintetizamos
    ir_signal = generate_impulse_response(fs, duration_sec=1.5)
    print(f"IR Generada. Samples: {len(ir_signal)}")

    # 3. Convolución (FFT Convolve es más rápido para señales largas)
    # output = dry * ir
    wet_signal = signal.fftconvolve(dry_signal, ir_signal, mode='full')
    
    # 4. Normalizar para evitar clipping
    wet_signal = wet_signal / np.max(np.abs(wet_signal)) * 0.9

    # 5. Guardar
    os.makedirs("solutions/output", exist_ok=True)
    wav.write(OUTPUT_FILE, fs, (wet_signal * 32767).astype(np.int16))
    print(f"Convolución lista: {OUTPUT_FILE}")

    # 6. Plot de comprobación
    plt.figure(figsize=(10, 6))
    plt.subplot(3, 1, 1)
    plt.title("Dry Signal")
    plt.plot(dry_signal[:4000]) # Zoom in
    plt.subplot(3, 1, 2)
    plt.title("Impulse Response (Synthetic)")
    plt.plot(ir_signal)
    plt.subplot(3, 1, 3)
    plt.title("Wet Signal (Convolved)")
    plt.plot(wet_signal)
    plt.tight_layout()
    plt.savefig("solutions/output/convolution_plot.png")
    print("Plot guardado en solutions/output/convolution_plot.png")

if __name__ == "__main__":
    run()
