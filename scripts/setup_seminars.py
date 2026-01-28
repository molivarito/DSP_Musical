import os
import shutil
import glob

# Map Class ID to Manual Chapter for instructions
CHAPTER_MAP = {
    "02": "Capítulo 2 (Tiempo)",
    "03": "Capítulo 2 (Tiempo - Filtros)",
    "04": "Capítulo 2 (Tiempo - Delays)",
    "05": "Capítulo 3 (Espectro - STFT)",
    "06": "Capítulo 3 (Espectro - Phase Vocoder)",
    "07": "Capítulo 3a (Modelado Sinusoidal)",
    "08": "Capítulo 4 (Síntesis)",
    "09": "Capítulo 4 (Síntesis - FM)",
    "10": "Capítulo 4 (Síntesis - Karplus Strong)",
    "11": "Capítulo 5 (MIR)",
    "12": "Capítulo 5 (IA)"
}

def setup_kits():
    base_dir = "seminario_kits"
    os.makedirs(base_dir, exist_ok=True)

    # Find all generated slides
    slides = glob.glob("slides/clase_*.pdf")
    
    for slide_path in slides:
        filename = os.path.basename(slide_path)
        # Parse filename: clase_02_convolucion.pdf -> id="02", name="convolucion"
        parts = filename.replace(".pdf", "").split("_")
        if len(parts) < 3:
            continue
            
        class_id = parts[1]
        topic_name = "_".join(parts[2:]).capitalize()
        
        # We start seminars from Week 02 (Week 01 is teacher intro)
        if class_id == "01":
            continue

        # Create Directive
        kit_dir = os.path.join(base_dir, f"Semana_{class_id}_{topic_name}")
        os.makedirs(kit_dir, exist_ok=True)
        
        # Copy Slide
        dest_slide = os.path.join(kit_dir, "Slides_Base.pdf")
        shutil.copy(slide_path, dest_slide)
        
        # Create Instructions
        chapter_ref = CHAPTER_MAP.get(class_id, "el Manual del Curso")
        instructions = f"""GUÍA PARA EL GRUPO DE SEMINARIO (Semana {class_id})

TEMA: {topic_name}

SU MISIÓN:
Ustedes son los encargados de enseñar este tema al resto de la clase durante el Bloque 1 (70 min).

RECURSOS ENTREGADOS:
1. Slides_Base.pdf: Presentación base con las fórmulas y estructura. Úsenla, modifíquenla o ignórenla si tienen algo mejor.
2. Manual del Curso: Lean {chapter_ref} para entender la profundidad teórica.

LO QUE SE ESPERA:
1. Claridad Conceptual: Explicar "Cómo funciona" (La intuición) y "La Matemática" (Las fórmulas).
2. Demos Auditivos: ¡Es un curso de audio! Tienen que haber ejemplos sonoros. Programen demos pequeños o busquen videos.
3. Live Q&A: Prepárense para responder dudas de sus compañeros.

TIPS:
- No lean las slides.
- Usen la pizarra si es necesario.
- Conecten el tema con música que les guste.

¡Éxito!
"""
        with open(os.path.join(kit_dir, "LEEME_GRUPO.txt"), "w") as f:
            f.write(instructions)
            
        print(f"Kit creado: {kit_dir}")

if __name__ == "__main__":
    setup_kits()
