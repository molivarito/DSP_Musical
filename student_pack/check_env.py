# check_env.py - Verificador de Entorno
# Ejecuta est script para saber si estás listo para la clase.

import sys
import importlib

print("--- Audio SigProc Course: Environment Check ---")
print(f"Python Version: {sys.version.split()[0]}")

packages = ['numpy', 'scipy', 'matplotlib', 'soundfile']
all_ok = True

for pkg in packages:
    try:
        importlib.import_module(pkg)
        print(f"[OK] {pkg} instalado.")
    except ImportError:
        print(f"[ERROR] Falta instalar: {pkg}")
        all_ok = False

if all_ok:
    print("\n✅ Todo listo. ¡A programar!")
    print("Prueba generando tu primer script basado en 'templates/task_template.py'")
else:
    print("\n❌ Faltan dependencias. Ejecuta:")
    print("pip install -r requirements.txt")
