# Task 03: Auto-Wah Funk - Solution (Golden Script)
# Objetivo: Filtro pasa-bajos cuya frecuencia de corte sigue el volumen (envolvente).

import numpy as np
import scipy.io.wavfile as wav
import matplotlib.pyplot as plt
import os

# Config
INPUT_FILE = "solutions/audio/test_guitar_synth.wav" # Idealmente usar un loop de batería o guitarra
OUTPUT_FILE = "solutions/output/autowah.wav"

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
    
    # Parametros Auto-Wah
    # 1. Envelope Follower
    attack_time = 0.01  # Segundos
    release_time = 0.1 # Segundos
    g_att = np.exp(-1.0 / (fs * attack_time))
    g_rel = np.exp(-1.0 / (fs * release_time))
    
    # 2. Variable Low Pass
    min_freq = 200.0  # Hz
    max_freq = 3000.0 # Hz
    sensitivity = 4.0 # Cuánto abre el filtro la señal
    
    # Buffers
    y = np.zeros(N)
    env = np.zeros(N)
    fc_log = np.zeros(N) # Para debug (frecuencia de corte)
    
    # Estado inicial
    current_env = 0.0
    ylp = 0.0 # Salida anterior del filtro LP

    print("Procesando sample por sample (simulando tiempo real)...")
    
    for n in range(N):
        inp = x[n]
        
        # --- A. Envelope Follower ---
        # Detectar picos absolutos
        abs_inp = abs(inp)
        if abs_inp > current_env:
            current_env = g_att * current_env + (1-g_att) * abs_inp
        else:
            current_env = g_rel * current_env + (1-g_rel) * abs_inp
        
        env[n] = current_env # Guardar para plot
        
        # --- B. Frequency Mapping ---
        # Mapear envolvente (0..1) a rango de frecuencia (min_freq..max_freq)
        # Usamos mapeo lineal aquí por simplicidad, logaritmo suele ser mejor musicalmente
        target_fc = min_freq + (max_freq - min_freq) * min(current_env * sensitivity, 1.0)
        fc_log[n] = target_fc
        
        # --- C. Variable Low Pass (One-Pole) ---
        # y[n] = y[n-1] + beta * (x[n] - y[n-1])
        # donde beta depende de fc
        # beta = 2 * pi * fc / fs (aprox para fc baja)
        # Para mayor precisión: beta = 1 - exp(-2*pi*fc/fs)
        
        beta = 1.0 - np.exp(-2.0 * np.pi * target_fc / fs)
        
        # Filtro
        ylp = ylp + beta * (inp - ylp)
        y[n] = ylp

    # Guardar
    os.makedirs("solutions/output", exist_ok=True)
    wav.write(OUTPUT_FILE, fs, (y * 32767).astype(np.int16))
    print(f"Auto-Wah listo en: {OUTPUT_FILE}")

    # Plot
    plt.figure(figsize=(10, 8))
    
    plt.subplot(3, 1, 1)
    plt.title("Input Signal")
    plt.plot(x[:5000])
    plt.ylabel("Amplitude")
    
    plt.subplot(3, 1, 2)
    plt.title("Envelope Follower + Cutoff Freq")
    plt.plot(env[:5000], label="Envelope", color="orange")
    plt.ylabel("Envelope")
    ax2 = plt.gca().twinx()
    ax2.plot(fc_log[:5000], label="Cutoff Freq (Hz)", color="green", linestyle="--")
    ax2.set_ylabel("Hz")
    
    plt.subplot(3, 1, 3)
    plt.title("Output Signal (Filtered)")
    plt.plot(y[:5000])
    plt.ylabel("Amplitude")
    
    plt.tight_layout()
    plt.savefig("solutions/output/autowah_plot.png")
    print("Plot guardado en solutions/output/autowah_plot.png")

if __name__ == "__main__":
    run()
