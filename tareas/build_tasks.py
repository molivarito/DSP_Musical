import os
import subprocess
import glob

# Template Header
PREAMBLE = r"""
\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[spanish]{babel}
\usepackage{geometry}
\geometry{top=2cm, bottom=2cm, left=2cm, right=2cm}
\usepackage{xcolor}
\usepackage{hyperref}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{parskip}
\usepackage{graphicx}
\usepackage{amsmath, amssymb}
\usepackage{tcolorbox}

% Styling
\titleformat{\section}{\Large\bfseries\sffamily\color{blue!70!black}}{}{0em}{}
\titleformat{\subsection}{\large\bfseries\sffamily\color{black}}{}{0em}{}

\begin{document}
"""

POSTAMBLE = r"""
\end{document}
"""

def compile_task(tex_file):
    base_name = os.path.splitext(tex_file)[0]
    build_name = f"build_{base_name}"
    
    print(f"--- Compiling {tex_file} -> {base_name}.pdf ---")
    
    # Read content
    with open(tex_file, 'r') as f:
        content = f.read()
        
    # Write wrapper
    with open(f"{build_name}.tex", 'w') as f:
        f.write(PREAMBLE)
        # Hack: Adjust section levels if needed, or just insert content
        f.write(content)
        f.write(POSTAMBLE)
        
    # Compile
    try:
        result = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", f"{build_name}.tex"],
            capture_output=True,
            text=True,
            check=False # Don't raise exception on non-zero exit
        )
        if result.returncode != 0:
            print(f"Latex compiler returned code {result.returncode} for {build_name}.tex (might be harmless if PDF generated)")
            # Optional: print(result.stdout[-200:])
            
    except Exception as e:
        print(f"Execution Error: {e}")
        return

    # Rename PDF
    if os.path.exists(f"{build_name}.pdf"):
        os.rename(f"{build_name}.pdf", f"{base_name}.pdf")
        print(f"Success: {base_name}.pdf created.")
    
    # Cleanup
    for ext in ['.aux', '.log', '.out', '.tex']:
        f_rem = f"{build_name}{ext}"
        if os.path.exists(f_rem):
            os.remove(f_rem)

def main():
    tasks = glob.glob("fun_task_*.tex") + glob.glob("proyecto_*.tex")
    tasks.sort()
    
    if not tasks:
        print("No fun_task_*.tex files found.")
        return

    for t in tasks:
        compile_task(t)

if __name__ == "__main__":
    main()
