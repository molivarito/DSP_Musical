# Task 12: Neural Style / Timbre Matching - Solution (Pedagogical AI)
# Objetivo: Ilustrar el concepto de "Loss Function" y optimización iterativa para matching espectral.
# En lugar de usar una red neuronal gigante, usaremos Gradient Descent simple para ajustar un filtro.

import numpy as np
import scipy.io.wavfile as wav
import scipy.signal as signal
import matplotlib.pyplot as plt
import os

# Config
TARGET_FILE = "solutions/audio/test_sine.wav" # El objetivo a imitar
OUTPUT_FILE = "solutions/output/ai_timbre_transfer.wav"

def load_wav(path):
    fs, data = wav.read(path)
    if data.dtype == np.int16:
        data = data / 32768.0
    return fs, data

def run():
    if not os.path.exists(TARGET_FILE):
        print("Audio objetivo no encontrado")
        return

    # 1. Cargar Objetivo (Target)
    fs, target_audio = load_wav(TARGET_FILE)
    
    # Calcular su espectro promedio (Spectral Envelope)
    f, Pxx_target = signal.periodogram(target_audio, fs)
    # Suavizar envelope (log-freq approx)
    target_env = np.log1p(Pxx_target) 
    
    print("Objetivo cargado. Iniciando optimización...")

    # 2. Inicializar Fuente (Ruido Blanco)
    # Queremos filtrar este ruido para que suene como el objetivo
    source_audio = np.random.normal(0, 0.1, len(target_audio))
    
    # 3. Optimización Iterativa (Simulando Training Loop de una NN)
    # Vamos a aplicar un filtro FIR simple y ajustar sus coeficientes
    num_taps = 64
    filter_coeffs = np.zeros(num_taps)
    filter_coeffs[0] = 1.0 # Identidad inicial
    
    learning_rate = 0.001
    iterations = 50 # Pocas para demo rápida
    
    losses = []
    
    # NOTA: Implementar backprop real para un filtro FIR es complejo en NumPy puro.
    # Pedagogicamente: Haremos "Random Search" o "Evolutionary Strategy" simple
    # que es muy intuitivo: "Prueba un cambio aleatorio, si mejora, quédatelo".
    
    best_loss = float('inf')
    best_coeffs = filter_coeffs.copy()
    
    for i in range(iterations):
        # Mutación aleatoria de pesos
        mutation = np.random.normal(0, 0.05, num_taps)
        candidate_coeffs = best_coeffs + mutation
        
        # Procesar audio (Forward Pass)
        # cónvolve(noise, filter)
        processed = signal.lfilter(candidate_coeffs, 1.0, source_audio)
        
        # Calcular Loss (Distancia espectral)
        f, Pxx_proc = signal.periodogram(processed, fs)
        proc_env = np.log1p(Pxx_proc)
        
        # MSE Loss
        loss = np.mean((target_env - proc_env)**2)
        
        # Backward (Selection)
        if loss < best_loss:
            best_loss = loss
            best_coeffs = candidate_coeffs
            print(f"Iter {i}: Loss mejoró a {loss:.4f}")
        else:
            # Descartar mutación
            pass
            
        losses.append(best_loss)

    # 4. Generar Resultado Final
    final_audio = signal.lfilter(best_coeffs, 1.0, source_audio)
    
    # Normalizar
    final_audio = final_audio / np.max(np.abs(final_audio)) * 0.9

    # Guardar
    os.makedirs("solutions/output", exist_ok=True)
    wav.write(OUTPUT_FILE, fs, (final_audio * 32767).astype(np.int16))
    print(f"Timbre Transfer listo en: {OUTPUT_FILE}")

    # Plot
    plt.figure(figsize=(10, 8))
    
    plt.subplot(2, 1, 1)
    plt.title("Loss Curve (Training)")
    plt.plot(losses)
    plt.ylabel("MSE Spectral Distance")
    plt.xlabel("Iterations")
    
    plt.subplot(2, 1, 2)
    plt.title("Spectral Matching")
    plt.plot(f[:1000], target_env[:1000], label="Target Envelope", alpha=0.7)
    plt.plot(f[:1000], np.log1p(signal.periodogram(final_audio, fs)[1])[:1000], label="Learned Envelope", alpha=0.7)
    plt.legend()
    
    os.makedirs("solutions/output", exist_ok=True)
    plt.savefig("solutions/output/ai_training_plot.png")
    print("Plot guardado en solutions/output/ai_training_plot.png")

if __name__ == "__main__":
    run()
