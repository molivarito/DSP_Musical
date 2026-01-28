# Clase 12: IA y Audio Generativo

## Hoja de Ruta
1. Deep Learning en Audio
2. Optimización de Estilo
3. El Desafío Semanal

---

## 1. Deep Learning en Audio

### Paradigmas
- **Discriminativo:** Clasificación (Género, Notas).
- **Generativo:** Crear nuevo audio. (WaveNet, RAVE, DDSP).

### Difierentiable Digital Signal Processing (DDSP)
En lugar de que la IA genere samples crudos (difícil), que controle un Sintetizador (fácil).
$$ \text{Audio} = \text{Sinte}(f(t), a(t)) $$
La red neuronal aprende a mover las perillas del sinte para imitar un sonido.

---

## 2. Optimización de Estilo

### Style Transfer
Definir una 'Pérdida' (Loss Function) que mida estilo.
$$ Loss = || S_{target} - S_{generated} ||^2 $$
Usar descenso de gradiente para modificar el ruido de entrada hasta que suene como el objetivo.

---

## 3. El Desafío Semanal

### Task 12: Neural Style
**Misión:** Entender la 'Distancia Espectral' optimizando un sonido para que se parezca a otro (Timbre Matching).

**Concepts in Action:**
- Espectrogramas logarítmicos.
- Descenso de gradiente estocástico (la base del Deep Learning).
- Optimización iterativa.
