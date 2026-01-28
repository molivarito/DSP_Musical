# Análisis y Síntesis de Señales Musicales (2025)

Repositorio central del curso. Aquí se encuentran todos los materiales docentes, código fuente y documentos de planificación.

## 📂 Estructura del Repositorio

| Directorio | Descripción |
| :--- | :--- |
| **`manual/`** | **El "Reader" del Curso.** Código fuente LaTeX (Book) con la teoría profunda (Caps 1-5). |
| **`slides/`** | **Presentaciones de Clase.** PDFs generados para dar soporte a las clases y seminarios. |
| **`tareas/`** | **Las "Fun Tasks".** 12 desafíos de código creativo + Proyecto Final. (PDF Sources). |
| **`student_pack/`** | **Kit del Estudiante.** Entorno Python, templates y audio assets para distribuir a los alumnos. |
| **`seminario_kits/`** | **Paquetes para Peer Teaching.** Carpetas listas para enviar a los grupos que expondrán los temas. |
| **`solutions/`** | **Soluciones de Referencia.** Código Python implementado por el profesor para las 12 tareas. |
| **`scripts/`** | **Utilidades.** Scripts de mantenimiento (`setup_seminars.py`, limpieza, etc). |
| **`teacher_guide/`** | **Bitácora Docente.** Planificación detallada y "hoja de ruta" semana a semana. |
| **`_ADMIN/`** | Documentos administrativos, programas antiguos y burocracia. |

---

## 🚀 Metodología: Active Learning & Peer Teaching

Este curso opera bajo dos principios:

1.  **Peer Teaching (Seminarios):** Los estudiantes preparan y exponen los temas teóricos usando los materiales de `seminario_kits/`.
2.  **Fun Tasks (Hands-on):** Cada semana se lanza un desafío práctico de programación creativa (ej. "Programar un Auto-Wah").

Detalles completos en: **[SYLLABUS_2025.md](SYLLABUS_2025.md)**.

---

## 🛠️ Instrucciones Técnicas

### Compilación de Documentos
Toda la documentación está en LaTeX. Para compilar manuales o tareas:

```bash
latexmk -pdf manual/main.tex
latexmk -pdf tareas/all_fun_tasks.tex
```

### Generación de Slides
Las slides se generan programáticamente para asegurar consistencia:

```bash
cd slides
python3 generate_slides.py
latexmk -pdf clase_*.tex
```

### Entorno de Python
El código requiere `numpy`, `scipy`, `matplotlib`. Ver `student_pack/requirements.txt`.
