# Task 11: Dumb Shazaam (MIR) - Solution (Golden Script)
# Objetivo: Identificación de audio mediante "Fingerprinting" (Constelación de Picos).

import numpy as np
import scipy.io.wavfile as wav
import scipy.signal as signal
import matplotlib.pyplot as plt
import os

# Config
INPUT_FILE = "solutions/audio/test_sine.wav" # Usamos nuestra senoide de prueba

def load_wav(path):
    fs, data = wav.read(path)
    if data.dtype == np.int16:
        data = data / 32768.0
    return fs, data

def get_constellation_map(y, fs):
    """
    Genera un mapa de picos espectrales (time, freq).
    Retorna: Lista de tuplas (time_idx, freq_bin)
    """
    # 1. Spectrogram
    f, t, Zxx = signal.stft(y, fs=fs, nperseg=1024, noverlap=512)
    metadata = {'t': t, 'f': f}
    
    # 2. Peak Finding (Simple local max)
    # Usamos scipy.signal.find_peaks sobre la magnitud promedio o por frame
    # Para hacerlo robusto tipo Shazam, deberíamos buscar picos 2D.
    # Aquí simplificamos: Buscamos picos fuertes en cada frame.
    
    magnitude = np.abs(Zxx)
    peaks = []
    threshold = np.max(magnitude) * 0.1 # Solo picos top 10%
    
    num_freqs, num_times = magnitude.shape
    
    for time_idx in range(num_times):
        frame = magnitude[:, time_idx]
        locs, _ = signal.find_peaks(frame, height=threshold)
        for freq_idx in locs:
            peaks.append((time_idx, freq_idx))
            
    return peaks, metadata

def run():
    if not os.path.exists(INPUT_FILE):
        print("Error audio no encontrado")
        return

    # A. Cargar Audio "Database"
    fs, y_orig = load_wav(INPUT_FILE)
    
    # B. Crear Audio "Query" (Ruido añadido)
    noise = np.random.normal(0, 0.05, len(y_orig))
    y_query = y_orig + noise
    
    print("Generando huellas (fingerprints)...")
    peaks_orig, meta = get_constellation_map(y_orig, fs)
    peaks_query, _ = get_constellation_map(y_query, fs)
    
    print(f"Picos en Original: {len(peaks_orig)}")
    print(f"Picos en Query (Ruidoso): {len(peaks_query)}")
    
    # C. Matching (Simulando búsqueda en DB)
    # Convertimos a set para intersección rápida
    set_orig = set(peaks_orig)
    set_query = set(peaks_query)
    
    # Matches exactos (coordenada tiempo-frecuencia idéntica)
    # En la vida real (Shazam), se usa hashing relativo entre puntos para soportar desplazamientos de tiempo.
    # Aquí asumimos que están sincronizados (start time 0)
    matches = set_orig.intersection(set_query)
    
    match_score = len(matches) / len(set_orig) * 100
    
    print(f"Matches encontrados: {len(matches)}")
    print(f"Similitud (Match Score): {match_score:.2f}%")
    
    # Plot
    plt.figure(figsize=(10, 6))
    
    # Extraer coordenadas para plot
    t_orig = [p[0] for p in peaks_orig]
    f_orig = [p[1] for p in peaks_orig]
    
    t_query = [p[0] for p in peaks_query]
    f_query = [p[1] for p in peaks_query]
    
    plt.scatter(t_query, f_query, c='red', alpha=0.5, marker='x', label='Query (Noisy)')
    plt.scatter(t_orig, f_orig, c='blue', alpha=0.5, marker='o', s=80, facecolors='none', label='Original DB')
    
    plt.title(f"Audio Fingerprint Constellation Map (Match: {match_score:.1f}%)")
    plt.xlabel("Time Frame")
    plt.ylabel("Freq Bin")
    plt.legend()
    
    os.makedirs("solutions/output", exist_ok=True)
    plt.savefig("solutions/output/mir_fingerprint.png")
    print("Plot guardado en solutions/output/mir_fingerprint.png")

if __name__ == "__main__":
    run()
