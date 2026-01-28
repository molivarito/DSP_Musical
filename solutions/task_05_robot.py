# Task 05: Robot Voice - Solution (Golden Script)
# Objetivo: Robotización mediante eliminación de fase en la STFT.

import numpy as np
import scipy.io.wavfile as wav
import scipy.signal as signal
import matplotlib.pyplot as plt
import os

# Config
INPUT_FILE = "solutions/audio/test_sine.wav" # Mejor con voz hablada
OUTPUT_FILE = "solutions/output/robot_voice.wav"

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
    
    # Parametros STFT
    nperseg = 1024
    hop_length = nperseg // 4
    
    # 1. Análisis (Forward)
    f, t, Zxx = signal.stft(x, fs=fs, nperseg=nperseg, noverlap=nperseg-hop_length)
    
    print(f"STFT Shape: {Zxx.shape} (Freq Bins x Time Frames)")
    
    # 2. Modificación Espectral (The Robot Effect)
    # Zxx es complejo: Magnitud * exp(j * Fase)
    magnitude = np.abs(Zxx)
    
    # Forzamos Fase Cero
    # Al eliminar la fase, todas las frecuencias se alinean en cada ventana
    # Esto crea constructiva interferencia en los bordes de ventana -> Tono metálico
    Zxx_robot = magnitude * np.exp(1j * 0) 
    
    # Variación: Fase Aleatoria (Whisperization)
    # Zxx_robot = magnitude * np.exp(1j * np.random.uniform(0, 2*np.pi, Zxx.shape))
    
    # 3. Síntesis (Inverse)
    _, x_robot = signal.istft(Zxx_robot, fs=fs, nperseg=nperseg, noverlap=nperseg-hop_length)
    
    # Ajustar longitud (istft a veces agrega samples)
    x_robot = x_robot[:len(x)]
    
    # Normalizar
    x_robot = x_robot / np.max(np.abs(x_robot)) * 0.9

    # Guardar
    os.makedirs("solutions/output", exist_ok=True)
    wav.write(OUTPUT_FILE, fs, (x_robot * 32767).astype(np.int16))
    print(f"Robot Voice lista: {OUTPUT_FILE}")

    # Plot Espectrograma
    plt.figure(figsize=(10, 8))
    
    plt.subplot(2, 1, 1)
    plt.title("Espectrograma Original")
    plt.specgram(x, NFFT=1024, Fs=fs, noverlap=512)
    plt.ylabel("Freq (Hz)")
    
    plt.subplot(2, 1, 2)
    plt.title("Señal Robotizada (Fase Cero)")
    plt.plot(x_robot)
    plt.ylabel("Amplitude")
    
    plt.tight_layout()
    plt.savefig("solutions/output/robot_plot.png")
    print("Plot guardado en solutions/output/robot_plot.png")

if __name__ == "__main__":
    run()
