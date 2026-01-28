#!/bin/bash

# setup_local_env.sh - Script para configurar el entorno de señales musicales
# Uso: source scripts/setup_local_env.sh

ENV_NAME="ejercicios-sys"

echo "🛠️ Configurando entorno local en '$ENV_NAME'..."

# 1. Verificar si Conda existe
if ! command -v conda &> /dev/null; then
    echo "❌ Error: Conda no detectado. Este script requiere Miniforge/Conda."
    return 1 2>/dev/null || exit 1
fi

# 2. Verificar si el entorno existe
if ! conda env list | grep -q "$ENV_NAME"; then
    echo "❌ Error: El entorno '$ENV_NAME' no fue encontrado."
    echo "Por favor, asegúrate de que el nombre sea correcto."
    return 1 2>/dev/null || exit 1
fi

# 3. Instalar dependencias usando conda run para asegurar el contexto correcto
echo "📥 Instalando librerías científicas y Jupyter en '$ENV_NAME'..."
conda run -n $ENV_NAME pip install numpy scipy matplotlib ipython notebook nbconvert nbformat ipywidgets ipykernel

# 4. Registrar kernel para Jupyter
echo "🔗 Registrando Kernel en Jupyter..."
conda run -n $ENV_NAME python -m ipykernel install --user --name $ENV_NAME --display-name "Python (ejercicios-sys)"

echo "✨ Configuración completada con éxito."
echo "Para activar el entorno manualmente: conda activate $ENV_NAME"
