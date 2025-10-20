import subprocess
import json
import re
import os
import subprocess
import re
import json
import shutil
import subprocess
from typing import Optional
from typing import Dict, List, Optional
import os

def get_simple_package_info(package_name):
    """Простая версия получения информации о пакете через npm"""
    try:
        # Попробуем найти npm автоматически
        npm_path = shutil.which('npm') or r'C:\Program Files\nodejs\npm.cmd'
        # Если npm.cmd не существует, используем npm.ps1 через PowerShell
        if not os.path.exists(npm_path):
            npm_path = r'powershell.exe -ExecutionPolicy Bypass -File "C:\Program Files\nodejs\npm.ps1"'
        
        # Выполняем npm show
        cmd = [npm_path, 'show', package_name, '--json'] if 'powershell.exe' not in npm_path else f'{npm_path} show {package_name} --json'
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            shell=('powershell.exe' in npm_path),
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Ошибка выполнения npm show: {e.stderr}")
        return None
    except FileNotFoundError:
        print(f"Команда 'npm' не найдена по пути: {npm_path}. Проверьте установку Node.js и npm.")
        return None

def create_simple_graphviz(package_name):
    """Создает простую Graphviz визуализацию для npm пакета"""
    output = get_simple_package_info(package_name)
    if not output:
        return None
    
    # Парсим JSON-вывод npm show
    try:
        data = json.loads(output)
        name = data.get('name', package_name)
        version = data.get('version', 'unknown')
        dependencies = list(data.get('dependencies', {}).keys())
    except json.JSONDecodeError:
        print("Ошибка парсинга JSON-ответа npm show")
        return None
    
    # Создаем Graphviz код
    sanitized_name = re.sub(r'[^a-zA-Z0-9_]', '_', name)
    dot_code = f'''
digraph {sanitized_name} {{
    rankdir=TB;
    node [shape=box, style=filled, fillcolor=lightblue];
    
    "{name}\\nv{version}" [fillcolor=orange];
    
    // Зависимости
    {{
        rank=same;
'''
    
    for dep in dependencies:
        dot_code += f'    "{dep}";\n'
    
    dot_code += '    }\n'
    
    # Связи
    for dep in dependencies:
        dot_code += f'    "{name}\\nv{version}" -> "{dep}";\n'
    
    dot_code += '}'
    
    # Сохраняем в файл
    filename = f"{sanitized_name}_simple.dot"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(dot_code)
    
    print(f"Простая визуализация сохранена в: {filename}")
    return dot_code

# Быстрый тест
if __name__ == "__main__":
    create_simple_graphviz("express")