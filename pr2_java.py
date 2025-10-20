import subprocess
import re
import json
import shutil
import subprocess
from typing import Optional
from typing import Dict, List, Optional
import os

class PackageInfo:
    """Класс для работы с информацией о пакете"""
    
    def __init__(self):
        self.name = ""
        self.version = ""
        self.description = ""
        self.homepage = ""
        self.author = ""
        self.license = ""
        self.dependencies = []
        self.dependents = []

    def parse_npm_output(self, output: str):
        """Парсит вывод команды npm show в формате JSON"""
        try:
            data = json.loads(output)
            self.name = data.get('name', '')
            self.version = data.get('version', '')
            self.description = data.get('description', '')
            self.homepage = data.get('homepage', '')
            self.author = data.get('author', {}).get('name', '') if isinstance(data.get('author'), dict) else data.get('author', '')
            self.license = data.get('license', '')
            self.dependencies = list(data.get('dependencies', {}).keys())
            # Для dependents (пакеты, зависящие от этого) npm show не предоставляет данные
            # Оставляем пустым или нужно использовать npm registry API
            self.dependents = []
        except json.JSONDecodeError as e:
            print(f"Ошибка парсинга JSON: {e}")
            return

    def __str__(self):
        return f"Package: {self.name} v{self.version}\nDependencies: {self.dependencies}\nDependents: {self.dependents}"

def get_package_info(package_name: str) -> Optional['PackageInfo']:
    """Получает информацию о пакете через npm show"""
    # Попробуем найти npm автоматически
    npm_path = shutil.which('npm')
    if not npm_path:
        # Явный путь к npm.cmd (если существует)
        npm_path = r'C:\Program Files\nodejs\npm.cmd'
        # Если npm.cmd не существует, используем npm.ps1 через PowerShell
        if not os.path.exists(npm_path):
            npm_path = r'powershell.exe -ExecutionPolicy Bypass -File "C:\Program Files\nodejs\npm.ps1"'
    
    try:
        # Если npm_path уже содержит PowerShell-команду, используем shell=True
        if 'powershell.exe' in npm_path:
            cmd = f'{npm_path} show {package_name} --json'
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                shell=True,  # Необходимо для PowerShell-команды
                check=True
            )
        else:
            # Стандартный вызов npm
            result = subprocess.run(
                [npm_path, 'show', package_name, '--json'],
                capture_output=True,
                text=True,
                check=True
            )
        
        if result.returncode == 0:
            package_info = PackageInfo()
            package_info.parse_npm_output(result.stdout)
            return package_info
        else:
            print(f"Ошибка при выполнении npm show: {result.stderr}")
            return None
            
    except subprocess.CalledProcessError as e:
        print(f"Ошибка выполнения команды: {e}")
        return None
    except FileNotFoundError:
        print(f"Команда 'npm' не найдена по пути: {npm_path}. Проверьте установку Node.js и npm.")
        return None

def sanitize_id(name):
    """Создает безопасный идентификатор для Graphviz"""
    return re.sub(r'[^a-zA-Z0-9_]', '_', name)

def generate_dependency_nodes(dependencies: List[str], package_id: str, prefix: str) -> str:
    """Генерирует узлы для зависимостей"""
    nodes = []
    for i, dep in enumerate(dependencies):
        dep_id = sanitize_id(f"{prefix}_{dep}")
        nodes.append(f'{dep_id} [label="{dep}"];')
    
    return '\n        '.join(nodes)

def generate_dependency_edges(dependencies: List[str], package_id: str, prefix: str, reverse: bool = False) -> str:
    """Генерирует связи для зависимостей"""
    edges = []
    for dep in dependencies:
        dep_id = sanitize_id(f"{prefix}_{dep}")
        if reverse:
            edges.append(f'{dep_id} -> {package_id} [label="requires", color="#F57C00"];')
        else:
            edges.append(f'{package_id} -> {dep_id} [label="depends on", color="#388E3C"];')
    
    return '\n    '.join(edges)

def generate_graphviz_code(package_info: PackageInfo) -> str:
    """Генерирует Graphviz код для визуализации зависимостей"""
    
    package_id = sanitize_id(package_info.name)
    
    # Экранируем специальные символы для Graphviz
    def escape_text(text):
        return text.replace('"', '\\"').replace('\n', '\\n')
    
    graphviz_code = f'''
digraph {package_id}_Dependencies {{
    rankdir=TB;
    bgcolor="transparent";
    node [fontname="Arial", fontsize=12, shape=box, style="rounded,filled"];
    edge [fontname="Arial", fontsize=10];
    
    // Стили для различных типов узлов
    node [fillcolor="#E3F2FD", color="#1976D2", penwidth=2];
    edge [color="#424242", penwidth=1.5];
    
    // Основной пакет
    {package_id} [label=<<B>{package_info.name}</B><BR/><FONT POINT-SIZE="10">v{package_info.version}</FONT>>,
                  fillcolor="#FFEBEE", color="#C62828", penwidth=3,
                  shape=ellipse, style="filled"];
    
    // Заголовок и метаданные
    subgraph cluster_info {{
        style="filled,rounded";
        color="#E3F2FD";
        fillcolor="#F5F5F5";
        penwidth=2;
        label=<<B>Package Information</B>>;
        fontcolor="#1976D2";
        fontsize=14;
        
        node [fillcolor="#FFFFFF", color="#757575", shape=note, style="filled"];
        
        info_description [label="{escape_text(package_info.description or 'No description available')}"];
        info_author [label="Author: {escape_text(package_info.author or 'N/A')}"];
        info_license [label="License: {escape_text(package_info.license or 'N/A')}"];
        info_homepage [label="Homepage: {escape_text(package_info.homepage or 'N/A')}"];
        
        {package_id} -> info_description [style=invis];
        info_description -> info_author [style=invis];
        info_author -> info_license [style=invis];
        info_license -> info_homepage [style=invis];
    }}
    
    // Зависимости (требуемые пакеты)
    subgraph cluster_dependencies {{
        style="filled,rounded";
        color="#E8F5E8";
        fillcolor="#F1F8E9";
        penwidth=2;
        label=<<B>Dependencies ({len(package_info.dependencies)})</B>>;
        fontcolor="#388E3C";
        fontsize=14;
        
        node [fillcolor="#C8E6C9", color="#388E3C"];
        
        {generate_dependency_nodes(package_info.dependencies, package_id, 'dependencies')}
    }}
    
    // Пакеты, которые зависят от этого (dependents)
    subgraph cluster_dependents {{
        style="filled,rounded";
        color="#FFF3E0";
        fillcolor="#FFF8E1";
        penwidth=2;
        label=<<B>Dependent Packages ({len(package_info.dependents)})</B>>;
        fontcolor="#F57C00";
        fontsize=14;
        
        node [fillcolor="#FFE0B2", color="#F57C00"];
        
        {generate_dependency_nodes(package_info.dependents, package_id, 'dependents')}
    }}
    
    // Связи
    {generate_dependency_edges(package_info.dependencies, package_id, 'dependencies')}
    {generate_dependency_edges(package_info.dependents, package_id, 'dependents', reverse=True)}
    
    // Легенда
    subgraph cluster_legend {{
        style="filled,rounded";
        color="#E1BEE7";
        fillcolor="#F3E5F5";
        penwidth=2;
        label=<<B>Legend</B>>;
        fontcolor="#7B1FA2";
        fontsize=12;
        
        node [fillcolor="#FFFFFF", color="#7B1FA2", shape=plaintext, style="filled"];
        
        legend_main [label=<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="5">
            <TR><TD BGCOLOR="#FFEBEE">●</TD><TD>Main Package</TD></TR>
            <TR><TD BGCOLOR="#C8E6C9">●</TD><TD>Dependencies</TD></TR>
            <TR><TD BGCOLOR="#FFE0B2">●</TD><TD>Dependent Packages</TD></TR>
            <TR><TD>→</TD><TD>Depends on</TD></TR>
            <TR><TD>←</TD><TD>Required by</TD></TR>
        </TABLE>>];
    }}
}}
'''
    return graphviz_code

def save_graphviz_to_file(graphviz_code: str, package_info: PackageInfo):
    """Сохраняет Graphviz код в файл"""
    filename = f"{sanitize_id(package_info.name)}_dependencies.dot"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(graphviz_code)
    
    print(f"Graphviz код сохранен в файл: {filename}")
    return filename

def visualize_package_dependencies(package_name: str, save_to_file: bool = True):
    """Основная функция для визуализации зависимостей пакета"""
    
    print(f"Получение информации о пакете {package_name}...")
    package_info = get_package_info(package_name)
    
    if not package_info:
        print(f"Не удалось получить информацию о пакете {package_name}")
        return None
    
    print(f"Пакет найден: {package_info.name} v{package_info.version}")
    print(f"Зависимости: {len(package_info.dependencies)} пакетов")
    print(f"Зависящие пакеты: {len(package_info.dependents)} пакетов")
    
    print("Генерация Graphviz кода...")
    graphviz_code = generate_graphviz_code(package_info)
    
    if save_to_file:
        filename = save_graphviz_to_file(graphviz_code, package_info)
        print(f"\nФайл сохранен: {filename}")
    
    print("\n" + "="*60)
    print("Graphviz код сгенерирован успешно!")
    print("="*60)
    
    return graphviz_code, package_info

if __name__ == "__main__":
    # Пример использования
    package_name = "express"  # Пакет для Node.js
    
    try:
        result = visualize_package_dependencies(package_name)
        
        if result:
            graphviz_code, package_info = result
            
            # Показываем сокращенную версию кода в консоли
            print("\nСокращенный Graphviz код:")
            print("-" * 40)
            lines = graphviz_code.split('\n')
            for i, line in enumerate(lines[:15]):
                print(line)
            print("...\n[полный код сохранен в файл]")
            
    except KeyboardInterrupt:
        print("\nПрограмма прервана пользователем")
    except Exception as e:
        print(f"Произошла ошибка: {e}")
        import traceback
        traceback.print_exc()