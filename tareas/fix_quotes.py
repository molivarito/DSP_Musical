import glob
import re

def fix_quotes(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # Naive state machine for balanced quotes
    # Does not account for escaped quotes, but simple tasks shouldn't have them
    output = []
    in_quote = False
    
    # Process character by character to handle balance correctly across lines
    i = 0
    while i < len(content):
        char = content[i]
        
        if char == '"':
            if not in_quote:
                output.append("``")
                in_quote = True
            else:
                output.append("''")
                in_quote = False
        else:
            output.append(char)
            
        i += 1
        
    new_content = "".join(output)
    
    # Only write if changed
    if new_content != content:
        print(f"Fixing quotes in: {filepath}")
        with open(filepath, 'w') as f:
            f.write(new_content)
    else:
        print(f"No changes needed: {filepath}")

def main():
    files = glob.glob("fun_task_*.tex") + glob.glob("proyecto_*.tex")
    files.sort()
    for f in files:
        fix_quotes(f)

if __name__ == "__main__":
    main()
