#!/bin/bash
# Este script busca y elimina de forma recursiva los archivos auxiliares de LaTeX.

# Lista de extensiones de archivos a eliminar
# Puedes personalizar esta lista según tu proyecto.
extensions=(
    "*.aux"
    "*.log"
    "*.nav"
    "*.out"
    "*.snm"
    "*.toc"
    "*.bbl"
    "*.blg"
    "*.dvi"
    "*.idx"
    "*.ind"
    "*.ilg"
    "*.lof"
    "*.lot"
    "*.fls"
    "*.synctex.gz"
    "*.fdb_latexmk"
)

# Itera sobre cada extensión y elimina los archivos
for ext in "${extensions[@]}"; do
    find . -type f -name "$ext" -delete
done

echo "Limpieza recursiva de archivos de LaTeX completada. ✨"