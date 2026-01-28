
import os
import glob
import shutil

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEMINAR_DIR = os.path.join(ROOT_DIR, "seminario_kits")
SLIDES_DIR = os.path.join(ROOT_DIR, "slides")

def link_slides():
    print(f"🔗 Linking slides from {SLIDES_DIR} to {SEMINAR_DIR}...")
    
    # Iterate over each week's seminar folder
    seminar_folders = sorted(glob.glob(os.path.join(SEMINAR_DIR, "Semana_*")))
    
    for folder in seminar_folders:
        folder_name = os.path.basename(folder)
        # Extract week number (Semana_02_...) -> 02
        try:
            week_num = folder_name.split('_')[1]
        except IndexError:
            print(f"⚠️  Skipping folder with unexpected format: {folder_name}")
            continue

        # Find corresponding slide file in slides/ (clase_02_*.pdf)
        slide_pattern = os.path.join(SLIDES_DIR, f"clase_{week_num}_*.pdf")
        matches = glob.glob(slide_pattern)
        
        if not matches:
            print(f"❌ No matching slide found for {folder_name} (clase_{week_num}_*.pdf)")
            continue
            
        target_slide = matches[0] # Take the first match
        target_slide_rel = os.path.relpath(target_slide, folder) # Relative path for symlink
        
        link_path = os.path.join(folder, "Slides_Base.pdf")
        
        # Remove existing file/link
        if os.path.exists(link_path) or os.path.islink(link_path):
            os.remove(link_path)
            print(f"   🗑️  Removed old {link_path}")
            
        # Create Symlink
        try:
            os.symlink(target_slide_rel, link_path)
            print(f"   ✅ Linked: {folder_name}/Slides_Base.pdf -> {os.path.basename(target_slide)}")
        except OSError as e:
            print(f"   🔥 Error creating symlink: {e}")

if __name__ == "__main__":
    link_slides()
