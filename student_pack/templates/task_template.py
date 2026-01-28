# Fun Task Template
# Nombre: [Tu Nombre]
# Tarea: Task XX - [Nombre Tarea]

import numpy as np
import scipy.io.wavfile as wav
import matplotlib.pyplot as plt
import os

# --- Configuración ---
INPUT_FILE = "../audio/test_sine.wav" # Asegúrate de tener el audio ahí
OUTPUT_FILE = "output/resultado.wav"
fs = 44100

def load_wav(path):
    """Carga un WAV y lo normaliza a float -1..1"""
    if not os.path.exists(path):
        print(f"Error: No encuentro {path}")
        return None, None
    fs_in, data = wav.read(path)
    if data.dtype == np.int16:
        data = data / 32768.0
    return fs_in, data

def save_wav(path, data, fs):
    """Guarda array float a WAV 16-bit"""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data_int16 = (data * 32767).astype(np.int16)
    wav.write(path, fs, data_int16)
    print(f"Guardado: {path}")

def process_audio(x, fs):
    """
    TU CÓDIGO VA AQUÍ
    Implementa el algoritmo de la tarea.
    Arguments:
        x: np.array con audio raw
        fs: sample rate
    Returns:
        y: audio procesado
    """
    y = x.copy() # Placeholder: Bypass (no hace nada)
    
    # --- ESPACIO PARA TU MAGIC ---
    # buffer = np.zeros(...)
    # for n in range(len(x)):
    #     ...
    
    return y

def run():
    print("--- Iniciando Tarea ---")
    
    # 1. Cargar
    fs, x = load_wav(INPUT_FILE)
    if x is None: return

    # 2. Procesar
    y = process_audio(x, fs)

    # 3. Guardar
    save_wav(OUTPUT_FILE, y, fs)

    # 4. Plot (Opcional pero recomendado)
    plt.figure(figsize=(10, 4))
    plt.plot(x[:1000], label="Input", alpha=0.5)
    plt.plot(y[:1000], label="Output", alpha=0.5)
    plt.legend()
    plt.title("Visualización de Waveform")
    plt.tight_layout()
    plt.show() # O plt.savefig("plot.png")

if __name__ == "__main__":
    run()
