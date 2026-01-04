#!/usr/bin/env python3
"""
📁 File Analyzer - Base Tool

Analyzes existing project structure to understand:
- Directory layout
- File types and languages
- Dependencies
- Architecture patterns
- Code complexity

This is the BASE function. Master this, and unlock the INVERTED power:
project_generator (create entire projects from single-sentence intent).
"""

import os
import ast
import json
from pathlib import Path
from typing import Dict, List, Set, Optional
from dataclasses import dataclass, asdict
from collections import defaultdict


@dataclass
class FileAnalysis:
    """Analysis result for a single file."""
    path: str
    size_bytes: int
    lines: int
    language: str
    imports: List[str]
    functions: List[str]
    classes: List[str]
    complexity_score: float


@dataclass
class ProjectAnalysis:
    """Complete project analysis."""
    root_path: str
    total_files: int
    total_lines: int
    languages: Dict[str, int]  # language -> file count
    file_analyses: List[FileAnalysis]
    dependencies: Set[str]
    architecture_pattern: str
    complexity_average: float


class FileAnalyzer:
    """
    Analyzes codebases to understand structure and patterns.
    
    This is the base tool that, when mastered, unlocks the
    project_generator inversion.
    """
    
    # Supported file extensions
    LANGUAGE_MAP = {
        '.py': 'Python',
        '.js': 'JavaScript',
        '.ts': 'TypeScript',
        '.cpp': 'C++',
        '.c': 'C',
        '.rs': 'Rust',
        '.go': 'Go',
        '.java': 'Java',
        '.rb': 'Ruby',
        '.md': 'Markdown',
        '.json': 'JSON',
        '.yaml': 'YAML',
        '.yml': 'YAML',
    }
    
    def __init__(self):
        self.total_files_analyzed = 0
    
    def analyze_project(self, root_path: str, max_depth: int = 5) -> ProjectAnalysis:
        """
        Analyze an entire project directory.
        
        Args:
            root_path: Path to project root
            max_depth: Maximum directory depth to traverse
            
        Returns:
            ProjectAnalysis with complete structure analysis
        """
        root = Path(root_path).resolve()
        
        if not root.exists():
            raise FileNotFoundError(f"Path not found: {root}")
        
        file_analyses: List[FileAnalysis] = []
        total_lines = 0
        languages = defaultdict(int)
        all_dependencies: Set[str] = set()
        
        # Walk directory tree
        for file_path in self._walk_directory(root, max_depth):
            analysis = self._analyze_file(file_path)
            if analysis:
                file_analyses.append(analysis)
                total_lines += analysis.lines
                languages[analysis.language] += 1
                all_dependencies.update(analysis.imports)
                self.total_files_analyzed += 1
        
        # Detect architecture pattern
        architecture = self._detect_architecture(file_analyses, root)
        
        # Calculate average complexity
        if file_analyses:
            avg_complexity = sum(f.complexity_score for f in file_analyses) / len(file_analyses)
        else:
            avg_complexity = 0.0
        
        return ProjectAnalysis(
            root_path=str(root),
            total_files=len(file_analyses),
            total_lines=total_lines,
            languages=dict(languages),
            file_analyses=file_analyses,
            dependencies=all_dependencies,
            architecture_pattern=architecture,
            complexity_average=avg_complexity
        )
    
    def _walk_directory(self, root: Path, max_depth: int) -> List[Path]:
        """Walk directory tree up to max_depth."""
        files = []
        
        def _walk(path: Path, depth: int):
            if depth > max_depth:
                return
            
            try:
                for item in path.iterdir():
                    # Skip hidden and common ignore patterns
                    if item.name.startswith('.'):
                        continue
                    if item.name in ['node_modules', '__pycache__', 'venv', 'env', 'dist', 'build']:
                        continue
                    
                    if item.is_file():
                        if item.suffix in self.LANGUAGE_MAP:
                            files.append(item)
                    elif item.is_dir():
                        _walk(item, depth + 1)
            except PermissionError:
                pass
        
        _walk(root, 0)
        return files
    
    def _analyze_file(self, file_path: Path) -> Optional[FileAnalysis]:
        """Analyze a single file."""
        try:
            content = file_path.read_text(encoding='utf-8', errors='ignore')
            lines = len(content.splitlines())
            size = file_path.stat().st_size
            language = self.LANGUAGE_MAP.get(file_path.suffix, 'Unknown')
            
            # Language-specific analysis
            if language == 'Python':
                imports, functions, classes, complexity = self._analyze_python(content)
            else:
                imports, functions, classes, complexity = [], [], [], 1.0
            
            return FileAnalysis(
                path=str(file_path),
                size_bytes=size,
                lines=lines,
                language=language,
                imports=imports,
                functions=functions,
                classes=classes,
                complexity_score=complexity
            )
        
        except Exception as e:
            # Skip files we can't read
            return None
    
    def _analyze_python(self, content: str) -> tuple:
        """Analyze Python file for imports, functions, classes."""
        try:
            tree = ast.parse(content)
        except SyntaxError:
            return [], [], [], 1.0
        
        imports = []
        functions = []
        classes = []
        complexity = 1.0
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module)
            elif isinstance(node, ast.FunctionDef):
                functions.append(node.name)
                # Complexity based on nesting
                complexity += len(list(ast.walk(node))) / 100.0
            elif isinstance(node, ast.ClassDef):
                classes.append(node.name)
        
        return imports, functions, classes, min(complexity, 10.0)
    
    def _detect_architecture(self, files: List[FileAnalysis], root: Path) -> str:
        """Detect common architecture patterns."""
        paths = [Path(f.path) for f in files]
        
        # Check for common patterns
        has_src = any('src' in p.parts for p in paths)
        has_tests = any('test' in str(p).lower() for p in paths)
        has_api = any('api' in str(p).lower() for p in paths)
        has_models = any('model' in str(p).lower() for p in paths)
        has_views = any('view' in str(p).lower() for p in paths)
        has_controllers = any('controller' in str(p).lower() for p in paths)
        
        if has_models and has_views and has_controllers:
            return "MVC (Model-View-Controller)"
        elif has_src and has_tests:
            return "Standard (src + tests)"
        elif has_api:
            return "API-based"
        else:
            return "Unstructured"
    
    def export_to_json(self, analysis: ProjectAnalysis, output_path: str):
        """Export analysis to JSON file."""
        # Convert sets to lists for JSON serialization
        data = asdict(analysis)
        data['dependencies'] = list(data['dependencies'])
        
        with open(output_path, 'w') as f:
            json.dump(data, f, indent=2)


# Demo usage
if __name__ == "__main__":
    print("📁 File Analyzer Demo\n")
    
    analyzer = FileAnalyzer()
    
    # Analyze the .sovereign directory itself
    sovereign_path = Path.home() / '.sovereign'
    
    if sovereign_path.exists():
        print(f"Analyzing: {sovereign_path}\n")
        
        analysis = analyzer.analyze_project(str(sovereign_path), max_depth=3)
        
        print(f"📊 Project Analysis Results:")
        print(f"   Total Files: {analysis.total_files}")
        print(f"   Total Lines: {analysis.total_lines}")
        print(f"   Languages: {analysis.languages}")
        print(f"   Dependencies: {len(analysis.dependencies)} unique imports")
        print(f"   Architecture: {analysis.architecture_pattern}")
        print(f"   Avg Complexity: {analysis.complexity_average:.2f}\n")
        
        # Show top 5 most complex files
        sorted_files = sorted(
            analysis.file_analyses,
            key=lambda x: x.complexity_score,
            reverse=True
        )[:5]
        
        print("🔥 Top 5 Most Complex Files:")
        for idx, file in enumerate(sorted_files, 1):
            print(f"   {idx}. {Path(file.path).name} - Complexity: {file.complexity_score:.2f}")
        
        print(f"\n✅ Analyzed {analyzer.total_files_analyzed} files")
    else:
        print(f"❌ Directory not found: {sovereign_path}")
