# simple_dependency_viz.py
import subprocess
import re

def get_simple_package_info(package_name):
    """Простая версия получения информации о пакете"""
    try:
        result = subprocess.run(
            ['pip', 'show', package_name],
            capture_output=True, text=True
        )
        return result.stdout
    except:
        return None

def create_simple_graphviz(package_name):
    """Создает простую Graphviz визуализацию"""
    output = get_simple_package_info(package_name)
    if not output:
        return None
    
    # Парсим базовую информацию
    lines = output.split('\n')
    requires = []
    
    for line in lines:
        if line.startswith('Name:'):
            name = line.split(': ')[1].strip()
        elif line.startswith('Version:'):
            version = line.split(': ')[1].strip()
        elif line.startswith('Requires:'):
            reqs = line.split(': ')[1].strip()
            if reqs != 'None':
                requires = [r.strip() for r in reqs.split(',')]
    
    # Создаем Graphviz код
    dot_code = f'''
digraph {name} {{
    rankdir=TB;
    node [shape=box, style=filled, fillcolor=lightblue];
    
    "{name}\\nv{version}" [fillcolor=orange];
    
    // Зависимости
    {{
        rank=same;
'''
    
    for req in requires:
        dot_code += f'    "{req}";\n'
    
    dot_code += '    }\n'
    
    # Связи
    for req in requires:
        dot_code += f'    "{name}\\nv{version}" -> "{req}";\n'
    
    dot_code += '}'
    
    # Сохраняем в файл
    filename = f"{name}_simple.dot"
    with open(filename, 'w') as f:
        f.write(dot_code)
    
    print(f"Простая визуализация сохранена в: {filename}")
    return dot_code

# Быстрый тест
if __name__ == "__main__":
    create_simple_graphviz("matplotlib")