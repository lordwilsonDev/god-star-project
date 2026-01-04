#!/usr/bin/env python3
"""
🔓 Project Generator - INVERTED MASTER FUNCTION

This is the INVERTED POWER unlocked by mastering file_analyzer.

While file_analyzer ANALYZES existing projects,
project_generator CREATES entire projects from a single sentence of intent.

🔒 LOCKED until file_analyzer reaches M_a > 0.95

Once unlocked, this tool can manifest:
- Complete directory structures
- Boilerplate code files
- Configuration files
- Documentation
- Test scaffolds
- CI/CD pipelines

All from a single sentence like:
"Build a REST API for task management with PostgreSQL"
"""

import os
import json
from pathlib import Path
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime


@dataclass
class ProjectTemplate:
    """Template for generating projects."""
    name: str
    description: str
    structure: Dict[str, any]  # Directory tree
    files: Dict[str, str]       # filename -> content
    dependencies: List[str]
    


class ProjectGenerator:
    """
    INVERTED POWER: Generate complete projects from intent.
    
    🔒 Status: LOCKED
    Unlock Condition: file_analyzer M_a > 0.95
    """
    
    def __init__(self, unlocked: bool = False):
        """
        Initialize generator.
        
        Args:
            unlocked: Whether this power has been unlocked via mastery
        """
        self.unlocked = unlocked
        self.templates = self._load_templates()
    
    def generate_from_intent(self, intent: str, output_dir: str) -> Optional[str]:
        """
        Generate a complete project from a single sentence of intent.
        
        Args:
            intent: Natural language description (e.g., "Build a REST API for tasks")
            output_dir: Where to create the project
            
        Returns:
            Path to created project, or None if locked
        """
        if not self.unlocked:
            print("🔒 PROJECT GENERATOR IS LOCKED")
            print("   Complete file_analyzer challenges to unlock this power.")
            print("   Required: M_a > 0.95")
            return None
        
        print(f"🔓 INVERSION KEY ACTIVATED")
        print(f"   Intent: '{intent}'")
        print(f"   Manifesting project...\n")
        
        # Parse intent
        project_type = self._parse_intent(intent)
        
        # Get template
        template = self.templates.get(project_type)
        if not template:
            template = self._generate_custom_template(intent)
        
        # Create project
        project_path = self._create_project(template, output_dir)
        
        print(f"✅ Project manifested at: {project_path}\n")
        return project_path
    
    def _parse_intent(self, intent: str) -> str:
        """Parse intent to determine project type."""
        intent_lower = intent.lower()
        
        if 'rest api' in intent_lower or 'api' in intent_lower:
            return 'rest_api'
        elif 'cli' in intent_lower or 'command line' in intent_lower:
            return 'cli_tool'
        elif 'web app' in intent_lower or 'website' in intent_lower:
            return 'web_app'
        elif 'library' in intent_lower or 'package' in intent_lower:
            return 'python_library'
        else:
            return 'general'
    
    def _load_templates(self) -> Dict[str, ProjectTemplate]:
        """Load project templates."""
        return {
            'rest_api': self._get_rest_api_template(),
            'cli_tool': self._get_cli_tool_template(),
            'web_app': self._get_web_app_template(),
            'python_library': self._get_python_library_template(),
        }
    
    def _get_rest_api_template(self) -> ProjectTemplate:
        """Template for REST API projects."""
        return ProjectTemplate(
            name="rest_api_project",
            description="REST API with FastAPI and PostgreSQL",
            structure={
                "app": {
                    "api": ["__init__.py", "routes.py", "models.py"],
                    "core": ["__init__.py", "config.py", "database.py"],
                    "__init__.py": None,
                },
                "tests": ["__init__.py", "test_api.py"],
                "requirements.txt": None,
                "README.md": None,
                ".gitignore": None,
            },
            files={
                "app/__init__.py": "# FastAPI Application\n",
                "app/api/__init__.py": "",
                "app/api/routes.py": """
from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def health_check():
    return {"status": "healthy"}
""",
                "app/api/models.py": """
from pydantic import BaseModel

class Task(BaseModel):
    id: int
    title: str
    completed: bool = False
""",
                "app/core/config.py": """
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "postgresql://localhost/mydb"
    
settings = Settings()
""",
                "requirements.txt": "fastapi\nuvicorn\nsqlalchemy\npsycopg2-binary\npydantic\n",
                "README.md": "# REST API Project\n\nGenerated by God Star Project Generator\n",
                ".gitignore": "__pycache__/\n*.pyc\n.env\nvenv/\n",
            },
            dependencies=["fastapi", "uvicorn", "sqlalchemy"]
        )
    
    def _get_cli_tool_template(self) -> ProjectTemplate:
        """Template for CLI tool projects."""
        return ProjectTemplate(
            name="cli_tool_project",
            description="Command-line tool with Click",
            structure={
                "src": ["__init__.py", "cli.py", "commands.py"],
                "tests": ["__init__.py", "test_cli.py"],
                "setup.py": None,
                "README.md": None,
            },
            files={
                "src/cli.py": """
import click

@click.group()
def cli():
    \"\"\"CLI Tool\"\"\"
    pass

@cli.command()
def hello():
    click.echo("Hello from God Star!")

if __name__ == '__main__':
    cli()
""",
                "README.md": "# CLI Tool\n\nGenerated by God Star\n",
            },
            dependencies=["click"]
        )
    
    def _get_web_app_template(self) -> ProjectTemplate:
        """Template for web application."""
        # Simplified for now
        return self._get_rest_api_template()
    
    def _get_python_library_template(self) -> ProjectTemplate:
        """Template for Python library."""
        return ProjectTemplate(
            name="python_library",
            description="Python package with setup.py",
            structure={
                "src": ["__init__.py", "core.py"],
                "tests": ["__init__.py", "test_core.py"],
                "setup.py": None,
                "README.md": None,
            },
            files={
                "src/__init__.py": "# Library\n",
                "src/core.py": "def main():\n    pass\n",
                "README.md": "# Python Library\n\nGenerated by God Star\n",
            },
            dependencies=[]
        )
    
    def _generate_custom_template(self, intent: str) -> ProjectTemplate:
        """Generate custom template from intent."""
        # Simplified: Use general template
        return ProjectTemplate(
            name="custom_project",
            description=intent,
            structure={
                "src": ["__init__.py", "main.py"],
                "README.md": None,
            },
            files={
                "src/main.py": f'"""{intent}"""\n\ndef main():\n    pass\n',
                "README.md": f"# {intent}\n\nGenerated by God Star Project Generator\n",
            },
            dependencies=[]
        )
    
    def _create_project(self, template: ProjectTemplate, output_dir: str) -> str:
        """Create project from template."""
        # Create timestamp-based project name
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        project_name = f"{template.name}_{timestamp}"
        project_path = Path(output_dir) / project_name
        
        # Create directory structure
        self._create_structure(project_path, template.structure)
        
        # Write files
        for file_path, content in template.files.items():
            full_path = project_path / file_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            full_path.write_text(content or "")
        
        return str(project_path)
    
    def _create_structure(self, base_path: Path, structure: dict):
        """Recursively create directory structure."""
        for name, content in structure.items():
            path = base_path / name
            
            if content is None:
                # It's a file (will be written later)
                continue
            elif isinstance(content, dict):
                # It's a directory with subdirectories
                path.mkdir(parents=True, exist_ok=True)
                self._create_structure(path, content)
            elif isinstance(content, list):
                # It's a directory with files
                path.mkdir(parents=True, exist_ok=True)
                for file in content:
                    (path / file).touch()


# Demo usage
if __name__ == "__main__":
    print("🔓 Project Generator Demo\n")
    
    # Test 1: Locked state
    print("Test 1: LOCKED STATE")
    generator_locked = ProjectGenerator(unlocked=False)
    result = generator_locked.generate_from_intent(
        "Build a REST API for task management",
        "/tmp"
    )
    print()
    
    # Test 2: Unlocked state
    print("Test 2: UNLOCKED STATE (After M_a > 0.95)")
    generator_unlocked = ProjectGenerator(unlocked=True)
    result = generator_unlocked.generate_from_intent(
        "Build a REST API for task management with PostgreSQL",
        "/tmp"
    )
    
    if result:
        print("📁 Generated Project Structure:")
        for root, dirs, files in os.walk(result):
            level = root.replace(result, '').count(os.sep)
            indent = ' ' * 2 * level
            print(f'{indent}{os.path.basename(root)}/')
            sub_indent = ' ' * 2 * (level + 1)
            for file in files:
                print(f'{sub_indent}{file}')
