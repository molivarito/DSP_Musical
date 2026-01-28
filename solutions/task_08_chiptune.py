# Task 08: Chiptune Hero - Solution (Golden Script)
# Objetivo: Síntesis de ondas básicas y efectos Lo-Fi (Bitcrusher).

import numpy as np
import scipy.io.wavfile as wav
import matplotlib.pyplot as plt
import os

# Config
OUTPUT_FILE = "solutions/output/chiptune.wav"

def square_wave(freq, fs, duration):
    t = np.linspace(0, duration, int(fs * duration), endpoint=False)
    # signal.square o manual con sign(sin)
    val = np.sign(np.sin(2 * np.pi * freq * t))
    return val

def triangle_wave(freq, fs, duration):
    t = np.linspace(0, duration, int(fs * duration), endpoint=False)
    val = 2 * np.abs(2 * (t * freq - np.floor(t * freq + 0.5))) - 1
    return val

def bitcrusher(x, bits=8, downsample=4):
    """
    Efecto Lo-Fi:
    1. Downsample (Sample & Hold)
    2. Quantization (Bit reduction)
    """
    # 1. Downsample (naive)
    y = x[::downsample] # Tomar 1 de cada N muestras
    y = np.repeat(y, downsample) # Repetir para mantener long
    # Ajustar longitud si sobra/falta
    y = y[:len(x)]
    
    # 2. Quantization
    steps = 2 ** bits
    y = np.round(y * (steps / 2)) / (steps / 2)
    return y

def run():
    fs = 44100
    bpm = 140
    step_dur = 60 / bpm / 2 # Corcheas
    
    # Melodía (Frecuencias) - Estilo Mario/Retro
    melody = [
        660, 660, 0, 660, 0, 523, 660, 0,
        784, 0, 0, 0, 392, 0, 0, 0
    ] # Mi, Mi, -, Mi, -, Do, Mi, -, Sol, -, -, -, Sol_low...
    
    full_song = []
    
    print("Sintetizando Chiptune...")
    
    for note in melody:
        if note == 0:
            wave = np.zeros(int(fs * step_dur))
        else:
            # Mezcla Square (Lead) + Triangle (Bass/Body) - octava abajo
            sq = square_wave(note, fs, step_dur) * 0.5
            tri = triangle_wave(note/2, fs, step_dur) * 0.5
            
            # Envelope percusivo simple
            env = np.linspace(1.0, 0.1, len(sq))
            wave = (sq + tri) * env
            
        full_song.append(wave)
        
    # Concatenar
    raw_mix = np.concatenate(full_song)
    
    # Aplicar Efecto 8-bit
    final_mix = bitcrusher(raw_mix, bits=4, downsample=8) # Muy agresivo para que se note
    
    # Normalizar
    if np.max(np.abs(final_mix)) > 0:
        final_mix = final_mix / np.max(np.abs(final_mix)) * 0.8

    # Guardar
    os.makedirs("solutions/output", exist_ok=True)
    wav.write(OUTPUT_FILE, fs, (final_mix * 32767).astype(np.int16))
    print(f"Chiptune Song lista en: {OUTPUT_FILE}")

    # Plot
    plt.figure(figsize=(10, 6))
    plt.subplot(2, 1, 1)
    plt.title("Original Waveform (Square + Triangle)")
    plt.plot(raw_mix[:1000])
    plt.ylim(-1.2, 1.2)
    
    plt.subplot(2, 1, 2)
    plt.title("Bitcrushed Output (4-bit, Downsample x8)")
    plt.plot(final_mix[:1000], color='orange', drawstyle='steps-mid')
    plt.ylim(-1.2, 1.2)
    
    plt.tight_layout()
    plt.savefig("solutions/output/chiptune_plot.png")
    print("Plot guardado en solutions/output/chiptune_plot.png")

if __name__ == "__main__":
    run()
