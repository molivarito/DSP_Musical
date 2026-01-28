import numpy as np
import scipy.io.wavfile as wav
import os

def generate_signals():
    os.makedirs("solutions/audio", exist_ok=True)
    fs = 44100
    duration = 5.0
    t = np.linspace(0, duration, int(fs*duration), endpoint=False)

    # 1. Sine Wave (Reference)
    sine = 0.5 * np.sin(2 * np.pi * 440 * t)
    wav.write("solutions/audio/test_sine.wav", fs, (sine * 32767).astype(np.int16))

    # 2. Dynamic Plucks (For Wah/Compressor testing)
    # Series of decaying bursts (like a guitar strumming)
    plucks = np.zeros_like(t)
    
    bpm = 120
    beat_interval = 60 / bpm
    samples_per_beat = int(fs * beat_interval)
    
    # Fundamental freqs for a simple chord progression (A minor)
    freqs = [220, 261.63, 329.63, 392.0] 
    
    current_sample = 0
    idx = 0
    while current_sample < len(t):
        if idx % 4 == 0:
            freq = 110 # Bass note on 1
        else:
            freq = freqs[idx % len(freqs)]
            
        # Create burst
        L = min(samples_per_beat, len(t) - current_sample)
        local_t = np.arange(L) / fs
        envelope = np.exp(-10 * local_t) # Fast attack, slow decay
        signal = np.sin(2 * np.pi * freq * local_t)
        
        # Add harmonics for Wah to filter
        signal += 0.5 * np.sin(2 * np.pi * freq * 2 * local_t)
        signal += 0.25 * np.sin(2 * np.pi * freq * 3 * local_t)
        
        plucks[current_sample:current_sample+L] += signal * envelope * 0.8
        
        current_sample += samples_per_beat
        idx += 1

    wav.write("solutions/audio/test_guitar_synth.wav", fs, (plucks * 32767).astype(np.int16))
    print("Generated solutions/audio/test_guitar_synth.wav")

if __name__ == "__main__":
    generate_signals()
