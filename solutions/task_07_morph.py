# Task 07: The Morph - Solution (Golden Script)
# Objetivo: Morphing de timbre interpolando parámetros sinusoidales (Amplitud, Frecuencia).

import numpy as np
import scipy.io.wavfile as wav
import scipy.signal as signal
import matplotlib.pyplot as plt
import os

# Config
OUTPUT_FILE = "solutions/output/morph.wav"

def generate_tone(fs, duration, freqs, amps):
    """Genera tonos sintéticos para usar como fuentes A y B"""
    t = np.linspace(0, duration, int(fs * duration))
    y = np.zeros_like(t)
    for f, a in zip(freqs, amps):
        y += a * np.sin(2 * np.pi * f * t)
    # Envelope
    env = np.exp(-3 * t) # Percussive
    return y * env

def analyze_peaks(y, fs, num_partials=10):
    """
    Simplificación de análisis sinusoidal:
    Toma el espectro promedio y busca los N picos más fuertes.
    Retorna: (frequencias, amplitudes) ordenadas por frecuencia.
    """
    f, Pxx = signal.periodogram(y, fs)
    # Trouver picos
    peaks, _ = signal.find_peaks(Pxx, height=np.max(Pxx)*0.01)
    
    # Sort by Amplitude (descending) to find strongest
    peak_amps = Pxx[peaks]
    sorted_idxs = np.argsort(peak_amps)[::-1]
    top_peaks = peaks[sorted_idxs][:num_partials]
    
    # Sort parts by Frequency (ascending) for easier matching
    top_peaks = np.sort(top_peaks)
    
    return f[top_peaks], np.sqrt(Pxx[top_peaks]) # Return Amplitudes (sqrt of Power)

def run():
    fs = 44100
    duration = 4.0
    
    # 1. Crear Fuentes Sintéticas (para asegurar que el morph sea claro)
    # Source A: Armónico (tipo Cuerda) - 440 Hz
    freqs_a = [440 * i for i in range(1, 6)]
    amps_a = [1.0, 0.5, 0.3, 0.2, 0.1]
    source_a = generate_tone(fs, duration, freqs_a, amps_a)

    # Source B: Inarmónico (tipo Campana) - 600 Hz base
    freqs_b = [600, 850, 1100, 1400, 2000] 
    amps_b = [0.8, 0.6, 0.4, 0.4, 0.3]
    source_b = generate_tone(fs, duration, freqs_b, amps_b)
    
    # 2. Análisis (Extraer parámetros)
    # En un caso real leeríamos WAVs aquí.
    num_partials = 5
    f_a, a_a = analyze_peaks(source_a, fs, num_partials)
    f_b, a_b = analyze_peaks(source_b, fs, num_partials)
    
    # Padding si no encontramos suficientes picos (seguridad)
    if len(f_a) < num_partials:
        f_a = np.pad(f_a, (0, num_partials - len(f_a)), constant_values=0)
        a_a = np.pad(a_a, (0, num_partials - len(a_a)), constant_values=0)
    if len(f_b) < num_partials:
        f_b = np.pad(f_b, (0, num_partials - len(f_b)), constant_values=0)
        a_b = np.pad(a_b, (0, num_partials - len(a_b)), constant_values=0)

    print(f"Partials A (Hz): {f_a}")
    print(f"Partials B (Hz): {f_b}")

    # 3. Morph Synthesis (Additive Interpolation)
    t = np.linspace(0, duration, int(fs * duration))
    y_morph = np.zeros_like(t)
    
    # Morphing Parameter (Alpha)
    # 0.0 -> Source A
    # 1.0 -> Source B
    # Evoluciona en el tiempo: empieza en A, termina en B
    alpha = np.linspace(0, 1, len(t))
    alpha = alpha ** 2 # Curva no lineal para efecto más dramático
    
    for i in range(num_partials):
        # Interpolación instantánea de parámetros
        f_inst = (1 - alpha) * f_a[i] + alpha * f_b[i]
        a_inst = (1 - alpha) * a_a[i] + alpha * a_b[i]
        
        # Integrar fase (importante porque f cambia en el tiempo)
        # phase = integral(2*pi*f(t) dt)
        # Aproximación discreta: cumsum
        phase = np.cumsum(2 * np.pi * f_inst / fs)
        
        # Oscilador
        y_morph += a_inst * np.sin(phase)

    # 4. Envolvente Global (para que no suene a generador de señales infinito)
    y_morph = y_morph * np.exp(-0.5 * t)
    
    # Normalizar
    y_morph = y_morph / np.max(np.abs(y_morph)) * 0.9

    # Guardar
    os.makedirs("solutions/output", exist_ok=True)
    wav.write(OUTPUT_FILE, fs, (y_morph * 32767).astype(np.int16))
    print(f"Morph Sound listo en: {OUTPUT_FILE}")

    # Plot
    plt.figure(figsize=(10, 6))
    plt.subplot(2, 1, 1)
    plt.title("Spectrogram Source A vs B (Concept)")
    plt.plot(f_a, a_a, 'bo', label="Source A")
    plt.plot(f_b, a_b, 'rx', label="Source B")
    plt.legend()
    plt.xlim(0, 3000)
    
    plt.subplot(2, 1, 2)
    plt.title("Morphed Signal Spectrogram")
    plt.specgram(y_morph, Fs=fs, NFFT=1024, noverlap=512)
    plt.ylim(0, 3000)
    
    plt.tight_layout()
    plt.savefig("solutions/output/morph_plot.png")
    print("Plot guardado en solutions/output/morph_plot.png")

if __name__ == "__main__":
    run()
