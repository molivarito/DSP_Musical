import os
import json
import requests

# Configuration path
CONFIG_PATH = os.path.join(os.path.dirname(__file__), 'secret_config.json')

def load_config():
    if not os.path.exists(CONFIG_PATH):
        print(f"Error: {CONFIG_PATH} not found.")
        return None
    with open(CONFIG_PATH, 'r') as f:
        return json.load(f)

import re
import hashlib
import time
from concurrent.futures import ThreadPoolExecutor
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Global session with retries for robustness
session = requests.Session()
retries = Retry(total=5, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
session.mount('https://', HTTPAdapter(max_retries=retries))

# Cache for hashing
CACHE_PATH = os.path.join(os.path.dirname(__file__), '.sync_cache.json')

def load_cache():
    if os.path.exists(CACHE_PATH):
        try:
            with open(CACHE_PATH, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_cache(cache):
    with open(CACHE_PATH, 'w') as f:
        json.dump(cache, f, indent=4)

def get_file_hash(filepath):
    if not os.path.exists(filepath):
        return None
    with open(filepath, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

def parse_rich_text(text):
    """
    Parses a string into a list of Notion rich_text objects.
    Handles inline equations: $ ... $
    """
    if not text:
        return []
        
    # Pattern to find inline LaTeX $...$
    pattern = r'(\$.*?\$)'
    parts = re.split(pattern, text)
    
    rich_text = []
    for part in parts:
        if not part:
            continue
            
        if part.startswith('$') and part.endswith('$'):
            # It's an equation
            rich_text.append({
                "type": "equation",
                "equation": {"expression": part[1:-1].strip()}
            })
        else:
            # It's plain text (we could add bold/italic here later)
            rich_text.append({
                "type": "text",
                "text": {"content": part}
            })
    return rich_text

def md_to_notion_blocks(markdown_text):
    blocks = []
    lines = markdown_text.split('\n')
    for line in lines:
        original_line = line
        line = line.strip()
        if not line:
            continue
        
        # Heading 1
        if line.startswith('# '):
            blocks.append({
                "object": "block",
                "type": "heading_1",
                "heading_1": {"rich_text": parse_rich_text(line[2:].strip())}
            })
        # Heading 2
        elif line.startswith('## '):
            blocks.append({
                "object": "block",
                "type": "heading_2",
                "heading_2": {"rich_text": parse_rich_text(line[3:].strip())}
            })
        # Heading 3
        elif line.startswith('### '):
            blocks.append({
                "object": "block",
                "type": "heading_3",
                "heading_3": {"rich_text": parse_rich_text(line[4:].strip())}
            })
        # Bulleted List
        elif line.startswith('- ') or line.startswith('* '):
            blocks.append({
                "object": "block",
                "type": "bulleted_list_item",
                "bulleted_list_item": {"rich_text": parse_rich_text(line[2:].strip())}
            })
        # Blockquote
        elif line.startswith('> '):
            blocks.append({
                "object": "block",
                "type": "quote",
                "quote": {"rich_text": parse_rich_text(line[2:].strip())}
            })
        # Equation (block)
        elif line.startswith('$$') and line.endswith('$$'):
            blocks.append({
                "object": "block",
                "type": "equation",
                "equation": {"expression": line[2:-2].strip()}
            })
        # Paragraph (default)
        else:
            blocks.append({
                "object": "block",
                "type": "paragraph",
                "paragraph": {"rich_text": parse_rich_text(line)}
            })
    
    return blocks

def find_page_by_title(token, parent_id, title):
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    payload = {
        "query": title,
        "filter": {
            "value": "page",
            "property": "object"
        }
    }
    response = session.post("https://api.notion.com/v1/search", headers=headers, json=payload)
    if response.status_code == 200:
        results = response.json().get("results", [])
        for page in results:
            # Verify it's actually under our parent page to avoid accidental overwrites
            parent = page.get("parent", {})
            if parent.get("page_id") == parent_id.replace('-', '') or parent.get("page_id") == parent_id:
                if page["properties"]["title"]["title"][0]["text"]["content"] == title:
                    return page["id"]
    return None

def clear_page_content(token, page_id):
    headers = {
        "Authorization": f"Bearer {token}",
        "Notion-Version": "2022-06-28"
    }
    # Get children
    response = session.get(f"https://api.notion.com/v1/blocks/{page_id}/children", headers=headers)
    if response.status_code == 200:
        blocks = response.json().get("results", [])
        for block in blocks:
            try:
                session.delete(f"https://api.notion.com/v1/blocks/{block['id']}", headers=headers)
                time.sleep(0.12) # Small delay to avoid overwhelming the connection
            except Exception as e:
                print(f"Warning: Failed to delete block {block['id']}: {e}")

def sync_page(token, parent_id, title=None, content_path=None):
    with open(content_path, 'r') as f:
        lines = f.readlines()
    
    md_text = "".join(lines)
    
    # Try to extract title from first # header if not provided
    if not title:
        for line in lines:
            if line.startswith('# '):
                title = line[2:].strip()
                break
    
    if not title:
        title = os.path.basename(content_path)
    
    blocks = md_to_notion_blocks(md_text)
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    
    existing_page_id = find_page_by_title(token, parent_id, title)
    
    if existing_page_id:
        print(f"Updating existing page: {title} ({existing_page_id})")
        # 1. Clear old content
        clear_page_content(token, existing_page_id)
        # 2. Append new blocks
        payload = {"children": blocks}
        response = session.patch(f"https://api.notion.com/v1/blocks/{existing_page_id}/children", headers=headers, json=payload)
        if response.status_code == 200:
            print(f"Page updated successfully.")
            return response.json()
    else:
        print(f"Creating new page: {title}")
        payload = {
            "parent": {"page_id": parent_id},
            "properties": {
                "title": {"title": [{"text": {"content": title}}]}
            },
            "children": blocks
        }
        response = session.post("https://api.notion.com/v1/pages", headers=headers, json=payload)
        if response.status_code == 200:
            data = response.json()
            print(f"Page created successfully: {data['url']}")
            return data
    
    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        print(response.text)
    return None

def upsert_database_item(token, database_id, title_property_name, title_value, properties=None):
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    
    # 1. Search for existing item
    query_payload = {
        "filter": {
            "property": title_property_name,
            "title": {"equals": title_value}
        }
    }
    response = session.post(f"https://api.notion.com/v1/databases/{database_id}/query", headers=headers, json=query_payload)
    
    page_id = None
    if response.status_code == 200:
        results = response.json().get("results", [])
        if results:
            page_id = results[0]["id"]
    
    # 2. Build common properties
    all_properties = properties or {}
    all_properties[title_property_name] = {"title": [{"text": {"content": title_value}}]}
    
    if page_id:
        # Update
        print(f"Updating item in DB {database_id}: {title_value}")
        # Note: Clearing content for database pages is usually done via blocks API if they have a body
        session.patch(f"https://api.notion.com/v1/pages/{page_id}", headers=headers, json={"properties": all_properties})
        return page_id
    else:
        # Create
        print(f"Creating item in DB {database_id}: {title_value}")
        payload = {
            "parent": {"database_id": database_id},
            "properties": all_properties
        }
        response = session.post("https://api.notion.com/v1/pages", headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()["id"]
    return None

def push_blocks_to_page(token, page_id, blocks):
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    clear_page_content(token, page_id)
    # Notion allows 100 blocks per request
    for i in range(0, len(blocks), 100):
        chunk = blocks[i:i+100]
        r = session.patch(f"https://api.notion.com/v1/blocks/{page_id}/children", headers=headers, json={"children": chunk})
        if r.status_code != 200:
            print(f"Error pushing blocks to {page_id}: {r.status_code}")
            print(r.text)

def sync_chapter_bundle(token, config, chapter_title, module, objectives, manual_md_path, tasks=None, sessions=None, cache=None, force=False):
    """
    Syncs a full bundle: Chapter, Manual Page, multiple Fun Tasks, and Class Sessions.
    """
    # Check hashes for all files in bundle to see if we can skip
    all_files = [manual_md_path]
    if tasks: all_files.extend([t["md_path"] for t in tasks if t.get("md_path")])
    if sessions: all_files.extend([s["md_path"] for s in sessions if s.get("md_path")])
    
    bundle_changed = False
    if force or not cache:
        bundle_changed = True
    else:
        for fpath in all_files:
            if not fpath: continue
            current_hash = get_file_hash(fpath)
            if cache.get(fpath) != current_hash:
                bundle_changed = True
                break
    
    if not bundle_changed:
        print(f"Skipping bundle: {chapter_title} (No changes detected)")
        return

    dbs = config.get("DATABASES", {})
    protected = config.get("PROTECTED_CHAPTERS", [])
    
    if chapter_title in protected:
        print(f"!!! Chapter '{chapter_title}' is PROTECTED. Skipping sync to avoid overwriting Notion edits.")
        return
    master_db = dbs.get("MASTER_CHAPTERS")
    manual_db = dbs.get("MANUAL")
    tasks_db = dbs.get("TASKS")
    
    if not all([master_db, manual_db, tasks_db]):
        print("Error: Missing database IDs in config.")
        return

    # 1. Upsert Master Chapter
    chapter_id = upsert_database_item(token, master_db, "Capítulo", chapter_title, {
        "Módulo": {"select": {"name": module}},
        "Objetivos": {"rich_text": [{"text": {"content": objectives}}]}
    })
    
    if not chapter_id: return

    # 2. Upsert Manual Page and Sync Content
    manual_page_id = upsert_database_item(token, manual_db, "Título", f"Manual - {chapter_title}", {
        "Capítulo Relacionado": {"relation": [{"id": chapter_id}]}
    })
    if manual_page_id and os.path.exists(manual_md_path):
        print(f"Syncing content for Manual page: {manual_page_id}")
        with open(manual_md_path, 'r') as f:
            blocks = md_to_notion_blocks(f.read())
        push_blocks_to_page(token, manual_page_id, blocks)

    # 3. Upsert Fun Tasks and Sync Content
    if tasks:
        for task in tasks:
            task_title = task["title"]
            task_md_path = task["md_path"]
            task_page_id = upsert_database_item(token, tasks_db, "Tarea", task_title, {
                "Capítulo Relacionado": {"relation": [{"id": chapter_id}]}
            })
            if task_page_id and task_md_path and os.path.exists(task_md_path):
                print(f"Syncing content for Task page: {task_page_id}: {task_title}")
                with open(task_md_path, 'r') as f:
                    blocks = md_to_notion_blocks(f.read())
                push_blocks_to_page(token, task_page_id, blocks)

    # 4. Upsert Sessions (Slides)
    if sessions:
        for session in sessions:
            sync_session(token, config, session["title"], chapter_id, session.get("pdf_url"), session.get("md_path"))

    # Update cache after successful sync
    if cache:
        for fpath in all_files:
            if fpath: cache[fpath] = get_file_hash(fpath)

    print(f"\n--- BUNDLE SYNC COMPLETE: {chapter_title} ---")

def sync_session(token, config, session_title, chapter_id, pdf_url=None, md_path=None):
    """Syncs a class session, links it to a chapter, and pushes content."""
    sessions_db = config.get("DATABASES", {}).get("SESSIONS")
    if not sessions_db:
        return
    
    properties = {
        "Capítulo Relacionado": {"relation": [{"id": chapter_id}]}
    }
    if pdf_url:
        properties["Slides PDF"] = {"url": pdf_url}
        
    session_id = upsert_database_item(token, sessions_db, "Sesión", session_title, properties)
    if session_id:
        print(f"Synced session: {session_title}")
        if md_path and os.path.exists(md_path):
            print(f"Syncing content for Session page: {session_id}")
            with open(md_path, 'r') as f:
                blocks = md_to_notion_blocks(f.read())
            push_blocks_to_page(token, session_id, blocks)
    return session_id

def verify_page_content(token, page_id):
    """Verifies if a page has more than minimal blocks to ensure it's not empty."""
    url = f"https://api.notion.com/v1/blocks/{page_id}/children"
    headers = {
        "Authorization": f"Bearer {token}",
        "Notion-Version": "2022-06-28"
    }
    r = session.get(url, headers=headers)
    if r.status_code == 200:
        data = r.json()
        count = len(data.get("results", []))
        return count > 2 # title + separator + content
    return False

def setup_hub(token, parent_id):
    """Creates the coordinated database structure."""
    print("Setting up Coordinated Hub...")
    
    # 1. Master Chapters
    chapters_props = {
        "Capítulo": {"title": {}},
        "Módulo": {"select": {"options": [
            {"name": "M1: Fundamentos", "color": "blue"},
            {"name": "M2: Espectro", "color": "purple"},
            {"name": "M3: Creación e IA", "color": "red"}
        ]}},
        "Objetivos": {"rich_text": {}},
        "Semanas": {"multi_select": {"options": [{"name": f"Semana {i}"} for i in range(1, 16)]}}
    }
    chapters_id = create_database(token, parent_id, "📚 Master Capítulos", chapters_props)
    
    if not chapters_id: return
    
    # 2. Manual
    manual_props = {
        "Título": {"title": {}},
        "Estado": {"status": {}},
        "Capítulo Relacionado": {"relation": {"database_id": chapters_id, "single_property": {}}}
    }
    manual_id = create_database(token, parent_id, "📖 Manual (Teoría)", manual_props)
    
    # 3. Sesiones
    sessions_props = {
        "Sesión": {"title": {}},
        "Fecha": {"date": {}},
        "Slides PDF": {"url": {}},
        "Capítulo Relacionado": {"relation": {"database_id": chapters_id, "single_property": {}}}
    }
    sessions_id = create_database(token, parent_id, "📽️ Sesiones de Clase", sessions_props)
    
    # 4. Fun Tasks
    tasks_props = {
        "Tarea": {"title": {}},
        "Deadline": {"date": {}},
        "Estado": {"status": {}},
        "Capítulo Relacionado": {"relation": {"database_id": chapters_id, "single_property": {}}}
    }
    tasks_id = create_database(token, parent_id, "🛠️ Fun Tasks", tasks_props)

    print("\n--- HUB SETUP COMPLETE ---")
    print(f"Update your secret_config.json with these IDs:")
    print(f"MASTER_CHAPTERS: {chapters_id}")
    print(f"MANUAL: {manual_id}")
    print(f"SESSIONS: {sessions_id}")
    print(f"TASKS: {tasks_id}")

def sync_page(token, parent_id, title=None, content_path=None):
    with open(content_path, 'r') as f:
        lines = f.readlines()
    
    md_text = "".join(lines)
    
    if not title:
        for line in lines:
            if line.startswith('# '):
                title = line[2:].strip()
                break
    
    if not title:
        title = os.path.basename(content_path)
    
    blocks = md_to_notion_blocks(md_text)
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    
    existing_page_id = find_page_by_title(token, parent_id, title)
    
    if existing_page_id:
        print(f"Updating existing page: {title} ({existing_page_id})")
        push_blocks_to_page(token, existing_page_id, blocks)
        return existing_page_id
    else:
        print(f"Creating new page: {title}")
        payload = {
            "parent": {"page_id": parent_id},
            "properties": {"title": {"title": [{"text": {"content": title}}]}},
            "children": blocks[:100]
        }
        response = session.post("https://api.notion.com/v1/pages", headers=headers, json=payload)
        if response.status_code == 200:
            new_id = response.json()["id"]
            if len(blocks) > 100:
                # push_blocks_to_page clears first, but we just created it.
                # Let's adjust push_blocks_to_page or just append here.
                for i in range(100, len(blocks), 100):
                    chunk = blocks[i:i+100]
                    session.patch(f"https://api.notion.com/v1/blocks/{new_id}/children", headers=headers, json={"children": chunk})
            print(f"Page created successfully: {response.json()['url']}")
            return new_id
    return None

def create_course_dashboard(token, parent_id, config):
    """Creates a central dashboard with linked database views."""
    dbs = config.get("DATABASES", {})
    master_db = dbs.get("MASTER_CHAPTERS")
    manual_db = dbs.get("MANUAL")
    sessions_db = dbs.get("SESSIONS")
    tasks_db = dbs.get("TASKS")

    title = "🚀 HUB: Análisis y Síntesis 2025"
    existing_id = find_page_by_title(token, parent_id, title)
    
    blocks = [
        {
            "object": "block",
            "type": "heading_1",
            "heading_1": {"rich_text": [{"type": "text", "text": {"content": "Bienvenido al Panel de Control del Curso"}}]}
        },
        {
            "object": "block",
            "type": "callout",
            "callout": {
                "rich_text": [{"type": "text", "text": {"content": "Desde aquí puedes navegar por todos los contenidos, sesiones y tareas del semestre."}}],
                "icon": {"emoji": "🎓"}
            }
        },
        {
            "object": "block",
            "type": "heading_2",
            "heading_2": {"rich_text": [{"type": "text", "text": {"content": "🔗 Accesos Rápidos"}}, {"type": "text", "text": {"content": " (Haz clic para abrir)"}, "annotations": {"italic": True, "color": "gray"}}]}
        },
        {
            "object": "block",
            "type": "paragraph",
            "paragraph": {"rich_text": [{"type": "text", "text": {"content": "📚 "}, "annotations": {"bold": True}}, {"type": "text", "text": {"content": "Explorar Capítulos"}, "text": {"link": {"url": f"https://www.notion.so/{master_db.replace('-', '')}"}}}]}
        },
        {
            "object": "block",
            "type": "paragraph",
            "paragraph": {"rich_text": [{"type": "text", "text": {"content": "📖 "}, "annotations": {"bold": True}}, {"type": "text", "text": {"content": "Ver Manual Técnico"}, "text": {"link": {"url": f"https://www.notion.so/{manual_db.replace('-', '')}"}}}]}
        },
        {
            "object": "block",
            "type": "paragraph",
            "paragraph": {"rich_text": [{"type": "text", "text": {"content": "📽️ "}, "annotations": {"bold": True}}, {"type": "text", "text": {"content": "Sesiones de Clase"}, "text": {"link": {"url": f"https://www.notion.so/{sessions_db.replace('-', '')}"}}}]}
        },
        {
            "object": "block",
            "type": "paragraph",
            "paragraph": {"rich_text": [{"type": "text", "text": {"content": "🛠️ "}, "annotations": {"bold": True}}, {"type": "text", "text": {"content": "Desafíos (Fun Tasks)"}, "text": {"link": {"url": f"https://www.notion.so/{tasks_db.replace('-', '')}"}}}]}
        },
        {
            "object": "block",
            "type": "divider",
            "divider": {}
        },
        {
            "object": "block",
            "type": "heading_2",
            "heading_2": {"rich_text": [{"type": "text", "text": {"content": "🧭 Instrucciones de Diseño"}}, {"type": "text", "text": {"content": " (Para el Profe)"}, "annotations": {"italic": True, "color": "blue"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"type": "text", "text": {"content": "Escribe '/linked' en una línea vacía para insertar una vista real de cualquiera de las bases de datos de arriba."}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"type": "text", "text": {"content": "Usa el comando '/col2' para dividir el hub en dos columnas si quieres poner el Manual a la izquierda y las Tareas a la derecha."}}]}
        }
    ]

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }

    if existing_id:
        print(f"Updating Dashboard: {title}")
        push_blocks_to_page(token, existing_id, blocks)
    else:
        print(f"Creating Dashboard: {title}")
        payload = {
            "parent": {"page_id": parent_id},
            "properties": {"title": {"title": [{"text": {"content": title}}]}},
            "children": blocks
        }
        session.post("https://api.notion.com/v1/pages", headers=headers, json=payload)

def delete_pages_by_title(token, parent_id, title):
    headers = {
        "Authorization": f"Bearer {token}",
        "Notion-Version": "2022-06-28"
    }
    # Search for ALL pages with this title
    # (Notion search can be fuzzy, so we'll check exact match)
    payload = {"query": title, "filter": {"value": "page", "property": "object"}}
    response = session.post("https://api.notion.com/v1/search", headers=headers, json=payload)
    if response.status_code == 200:
        results = response.json().get("results", [])
        for page in results:
            # Match title exactly
            try:
                page_title = page["properties"]["title"]["title"][0]["text"]["content"]
                if page_title == title:
                    print(f"Deleting duplicate page: {title} ({page['id']})")
                    session.delete(f"https://api.notion.com/v1/blocks/{page['id']}", headers=headers)
            except (KeyError, IndexError):
                continue

if __name__ == "__main__":
    config = load_config()
    if config:
        token = config['NOTION_TOKEN']
        parent_id = config['PARENT_PAGE_ID']
        cache = load_cache()
        force = config.get('FORCE_SYNC', False)
        
        if config.get('SETUP_MODE'):
            setup_hub(token, parent_id)
        else:
            if config.get('CLEANUP_MODE'):
                print("--- RUNNING CLEANUP ---")
                delete_pages_by_title(token, parent_id, "Silabus del Curso")
                delete_pages_by_title(token, parent_id, "Bienvenidos al Curso")
                print("Cleanup complete.\n")

            # Definitions of tasks to be run
            tasks_queue = []

            # CHAPTER 0
            tasks_queue.append(lambda: sync_chapter_bundle(
                token, config,
                chapter_title="Capítulo 0: Introducción",
                module="M1: Fundamentos",
                objectives="- Motivación del curso\n- Filosofía del aprendizaje activo",
                manual_md_path=os.path.join(os.path.dirname(__file__), '../notion_source/manual/cap_00_introduccion.md'),
                cache=cache, force=force
            ))

            # CHAPTER 1
            tasks_queue.append(lambda: sync_chapter_bundle(
                token, config,
                chapter_title="Capítulo 1: Fundamentos",
                module="M1: Fundamentos",
                objectives="- Física del sonido\n- Psicoacústica\n- Digitalización\n- Sistemas LTI",
                manual_md_path=os.path.join(os.path.dirname(__file__), '../notion_source/manual/cap_01_fundamentos.md'),
                tasks=[{
                    "title": "Fun Task 01: The Glitch Art",
                    "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/tasks/task_01_glitch.md')
                }],
                sessions=[
                    {
                        "title": "Clase 01: Introducción y Fundamentos",
                        "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/sessions/clase_01_intro.md')
                    }
                ],
                cache=cache, force=force
            ))

            # CHAPTER 2
            tasks_queue.append(lambda: sync_chapter_bundle(
                token, config,
                chapter_title="Capítulo 2: Tiempo",
                module="M1: Fundamentos",
                objectives="- Filtros FIR/IIR\n- Ecualización Paramétrica\n- Retardos (Chorus, Flanger)\n- Procesamiento Dinámico",
                manual_md_path=os.path.join(os.path.dirname(__file__), '../notion_source/manual/cap_02_tiempo.md'),
                tasks=[
                    {
                        "title": "Fun Task 02: Espacios Imposibles",
                        "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/tasks/task_02_imposibles.md')
                    },
                    {
                        "title": "Fun Task 03: Auto-Wah Funk",
                        "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/tasks/task_03_autowah.md')
                    },
                    {
                        "title": "Fun Task 04: Dub Echo Machine",
                        "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/tasks/task_04_dubecho.md')
                    }
                ],
                sessions=[
                    {"title": "Clase 02: Convolución", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/sessions/clase_02_convolucion.md')},
                    {"title": "Clase 03: Filtros", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/sessions/clase_03_filtros.md')},
                    {"title": "Clase 04: Delays", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/sessions/clase_04_delays.md')}
                ],
                cache=cache, force=force
            ))

            # CHAPTER 3
            tasks_queue.append(lambda: sync_chapter_bundle(
                token, config,
                chapter_title="Capítulo 3: Espectro",
                module="M2: Espectro",
                objectives="- STFT y Espectrogramas\n- Phase Vocoder\n- Time-stretching\n- Efectos Espectrales",
                manual_md_path=os.path.join(os.path.dirname(__file__), '../notion_source/manual/cap_03_stft_vocoder.md'),
                tasks=[
                    {"title": "Fun Task 05: Robot Voice", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/tasks/task_05_robot.md')},
                    {"title": "Fun Task 06: Slow-Motion Speech", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/tasks/task_06_slowmo.md')},
                    {"title": "Fun Task 07: The Morph", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/tasks/task_07_morph.md')}
                ],
                sessions=[
                    {"title": "Clase 05: STFT", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/sessions/clase_05_stft.md')},
                    {"title": "Clase 06: Phase Vocoder", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/sessions/clase_06_phase_vocoder.md')},
                    {"title": "Clase 07: Modelado Sinusoidal (SASP)", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/sessions/clase_07_sinusoidal.md')}
                ],
                cache=cache, force=force
            ))

            # CHAPTER 3a
            tasks_queue.append(lambda: sync_chapter_bundle(
                token, config,
                chapter_title="Capítulo 3a: Modelado Sinusoidal",
                module="M2: Espectro",
                objectives="- Peak Detection e Interpolación\n- Peak Tracking (MQ)\n- Descomposición SMS (Sines+Noise)",
                manual_md_path=os.path.join(os.path.dirname(__file__), '../notion_source/manual/cap_03a_sinusoidal.md'),
                cache=cache, force=force
            ))

            # CHAPTER 4
            tasks_queue.append(lambda: sync_chapter_bundle(
                token, config,
                chapter_title="Capítulo 4: Síntesis",
                module="M2: Espectro",
                objectives="- Síntesis FM e Inarmonicidad\n- Síntesis Sustractiva y Aditiva\n- Algoritmo Karplus-Strong\n- Waveguides y Modelado Físico",
                manual_md_path=os.path.join(os.path.dirname(__file__), '../notion_source/manual/cap_04_sintesis_modelado.md'),
                tasks=[
                    {"title": "Fun Task 08: Chiptune Hero", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/tasks/task_08_chiptune.md')},
                    {"title": "Fun Task 09: Metallic Textures", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/tasks/task_09_fm.md')},
                    {"title": "Fun Task 10: Cuerda Mágica", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/tasks/task_10_ks.md')}
                ],
                sessions=[
                    {"title": "Clase 08: Síntesis", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/sessions/clase_08_sintesis.md')},
                    {"title": "Clase 09: FM", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/sessions/clase_09_fm.md')},
                    {"title": "Clase 10: Karplus-Strong", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/sessions/clase_10_ks.md')}
                ],
                cache=cache, force=force
            ))

            # CHAPTER 5
            tasks_queue.append(lambda: sync_chapter_bundle(
                token, config,
                chapter_title="Capítulo 5: MIR e IA",
                module="M3: Creación e IA",
                objectives="- Representaciones (Mel, MFCC, Chromas)\n- Audio Fingerprinting (Shazam)\n- Embeddings y Clasificación\n- Redes Neuronales (RAVE, DDSP)",
                manual_md_path=os.path.join(os.path.dirname(__file__), '../notion_source/manual/cap_05_mir_ia.md'),
                tasks=[
                    {"title": "Fun Task 11: Dumb Shazaam", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/tasks/task_11_mir.md')},
                    {"title": "Fun Task 12: Neural Style Transfer", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/tasks/task_12_ia.md')}
                ],
                sessions=[
                    {"title": "Clase 11: MIR", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/sessions/clase_11_mir.md')},
                    {"title": "Clase 12: Inteligencia Artificial", "md_path": os.path.join(os.path.dirname(__file__), '../notion_source/sessions/clase_12_ai.md')}
                ],
                cache=cache, force=force
            ))

            # Run bundles in parallel (Reducing to 2 workers to avoid SSL/Rate errors)
            print(f"Starting parallel sync with 2 workers...")
            with ThreadPoolExecutor(max_workers=2) as executor:
                futures = [executor.submit(t) for t in tasks_queue]
                for f in futures: f.result()

            # Global pages are usually just two, sync them sequentially
            syllabus_path = os.path.join(os.path.dirname(__file__), '../notion_source/extras/syllabus.md')
            if os.path.exists(syllabus_path):
                sync_page(token, parent_id, title="Silabus del Curso", content_path=syllabus_path)
            
            welcome_path = os.path.join(os.path.dirname(__file__), '../notion_source/extras/bienvenida.md')
            if os.path.exists(welcome_path):
                sync_page(token, parent_id, title="Bienvenidos al Curso", content_path=welcome_path)
            
            plan_path = os.path.join(os.path.dirname(__file__), '../notion_source/extras/planificacion.md')
            if os.path.exists(plan_path):
                sync_page(token, parent_id, title="Planificación del Curso", content_path=plan_path)

            guide_path = os.path.join(os.path.dirname(__file__), '../notion_source/extras/teacher_guide.md')
            if os.path.exists(guide_path):
                sync_page(token, parent_id, title="Teacher's Guide (Bitácora)", content_path=guide_path)

            # --- DASHBOARD HUB ---
            create_course_dashboard(token, parent_id, config)
            
            save_cache(cache)
            print("\n--- ALL SYNC OPERATIONS COMPLETE ---")
