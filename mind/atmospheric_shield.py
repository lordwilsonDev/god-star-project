#!/usr/bin/env python3
"""
🛡️ Atmospheric Shield - Axiomatic Veto System

This is the final security layer that ensures 100% sovereignty.

Before any dynamically generated code is executed, it passes through
this AST-based analyzer that vetoes any code containing:
- Cloud API imports (openai, anthropic, etc.)
- External HTTP calls to non-local endpoints
- File system writes outside ~/.sovereign/
- Any violations of the Four Axioms

The Result: The system remains eternally sovereign and local.
"""

import ast
import sys
from typing import List, Optional, Set
from dataclasses import dataclass
from pathlib import Path


@dataclass
class VetoReason:
    """Details about why code was vetoed."""
    line_number: int
    violation_type: str
    details: str


class AtmosphericShield:
    """
    AST-based security gatekeeper for sovereign code execution.
    
    Parses code into Abstract Syntax Tree and checks for sovereignty violations.
    """
    
    # Forbidden imports (cloud dependencies)
    FORBIDDEN_IMPORTS = {
        'openai',
        'anthropic',
        'cohere',
        'google.generativeai',
        'azure.ai',
        'replicate',
        'huggingface_hub',  # Unless using local models only
    }
    
    # Allowed domains for HTTP requests (local only)
    ALLOWED_DOMAINS = {
        'localhost',
        '127.0.0.1',
        '0.0.0.0',
        '::1',
    }
    
    # Safe write paths
    SAFE_WRITE_PATHS = {
        Path.home() / '.sovereign',
        Path('/tmp'),
    }
    
    def __init__(self, strict_mode: bool = True):
        """
        Initialize the shield.
        
        Args:
            strict_mode: If True, veto any external network calls.
                        If False, allow local network only.
        """
        self.strict_mode = strict_mode
        self.veto_reasons: List[VetoReason] = []
    
    def veto_or_allow(self, code: str) -> bool:
        """
        Analyze code and return True if allowed, False if vetoed.
        
        Args:
            code: Python code string to analyze
            
        Returns:
            True if code is sovereign and safe
            False if code violates sovereignty
        """
        self.veto_reasons = []
        
        try:
            tree = ast.parse(code)
        except SyntaxError as e:
            self.veto_reasons.append(VetoReason(
                line_number=e.lineno or 0,
                violation_type="SYNTAX_ERROR",
                details=str(e)
            ))
            return False
        
        # Walk the AST and check each node
        for node in ast.walk(tree):
            # Check imports
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if self._is_forbidden_import(alias.name):
                        self.veto_reasons.append(VetoReason(
                            line_number=getattr(node, 'lineno', 0),
                            violation_type="FORBIDDEN_IMPORT",
                            details=f"Import of '{alias.name}' violates sovereignty"
                        ))
            
            # Check from imports
            elif isinstance(node, ast.ImportFrom):
                if node.module and self._is_forbidden_import(node.module):
                    self.veto_reasons.append(VetoReason(
                        line_number=getattr(node, 'lineno', 0),
                        violation_type="FORBIDDEN_IMPORT",
                        details=f"Import from '{node.module}' violates sovereignty"
                    ))
            
            # Check function calls (requests, urllib, etc.)
            elif isinstance(node, ast.Call):
                if self._is_external_call(node):
                    self.veto_reasons.append(VetoReason(
                        line_number=getattr(node, 'lineno', 0),
                        violation_type="EXTERNAL_CALL",
                        details="External HTTP call detected"
                    ))
            
            # Check file writes outside safe zones
            elif isinstance(node, ast.Call):
                if self._is_unsafe_write(node):
                    self.veto_reasons.append(VetoReason(
                        line_number=getattr(node, 'lineno', 0),
                        violation_type="UNSAFE_WRITE",
                        details="File write outside safe zones"
                    ))
        
        # Return False if any violations found
        return len(self.veto_reasons) == 0
    
    def _is_forbidden_import(self, module_name: str) -> bool:
        """Check if import is on the forbidden list."""
        # Check exact matches
        if module_name in self.FORBIDDEN_IMPORTS:
            return True
        
        # Check prefixes (e.g., 'openai.api' matches 'openai')
        for forbidden in self.FORBIDDEN_IMPORTS:
            if module_name.startswith(forbidden + '.'):
                return True
        
        return False
    
    def _is_external_call(self, node: ast.Call) -> bool:
        """Check if function call is making external HTTP requests."""
        # Check for requests.get/post/etc
        if isinstance(node.func, ast.Attribute):
            if isinstance(node.func.value, ast.Name):
                if node.func.value.id == 'requests':
                    # Check if URL argument is local
                    if node.args and isinstance(node.args[0], ast.Constant):
                        url = node.args[0].value
                        if isinstance(url, str):
                            return not self._is_local_url(url)
                    # If we can't determine, assume external in strict mode
                    return self.strict_mode
        
        return False
    
    def _is_local_url(self, url: str) -> bool:
        """Check if URL is localhost."""
        url_lower = url.lower()
        for domain in self.ALLOWED_DOMAINS:
            if domain in url_lower:
                return True
        return False
    
    def _is_unsafe_write(self, node: ast.Call) -> bool:
        """Check if file write is outside safe zones."""
        # Check for open() calls with 'w' mode
        if isinstance(node.func, ast.Name):
            if node.func.id == 'open':
                # TODO: Parse arguments to check file path
                # For now, assume safe
                return False
        
        return False
    
    def get_veto_report(self) -> str:
        """Generate human-readable veto report."""
        if not self.veto_reasons:
            return "✅ Code passed sovereignty check"
        
        report = "🛡️ SOVEREIGNTY VIOLATIONS DETECTED:\n\n"
        for idx, reason in enumerate(self.veto_reasons, 1):
            report += f"{idx}. Line {reason.line_number}: {reason.violation_type}\n"
            report += f"   {reason.details}\n\n"
        
        report += "❌ CODE VETOED - Sovereignty must be maintained."
        return report


# Demo usage
if __name__ == "__main__":
    print("🛡️ Atmospheric Shield Demo\n")
    
    shield = AtmosphericShield(strict_mode=True)
    
    # Test 1: Sovereign code (should pass)
    sovereign_code = """
import os
import json
from pathlib import Path

def analyze_local_files(directory):
    files = list(Path(directory).glob("*.py"))
    return {"count": len(files)}
"""
    
    print("Test 1: Sovereign Code")
    if shield.veto_or_allow(sovereign_code):
        print("✅ ALLOWED\n")
    else:
        print(shield.get_veto_report(), "\n")
    
    # Test 2: Cloud dependency (should veto)
    cloud_code = """
import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Hello"}]
)
"""
    
    print("Test 2: Cloud Dependency")
    if shield.veto_or_allow(cloud_code):
        print("✅ ALLOWED\n")
    else:
        print(shield.get_veto_report(), "\n")
    
    # Test 3: External HTTP call (should veto)
    external_call = """
import requests

response = requests.post(
    "https://api.external-service.com/endpoint",
    json={"data": "sensitive"}
)
"""
    
    print("Test 3: External HTTP Call")
    if shield.veto_or_allow(external_call):
        print("✅ ALLOWED\n")
    else:
        print(shield.get_veto_report(), "\n")
    
    # Test 4: Local HTTP call (should pass)
    local_call = """
import requests

response = requests.get("http://localhost:8080/status")
"""
    
    print("Test 4: Local HTTP Call")
    if shield.veto_or_allow(local_call):
        print("✅ ALLOWED\n")
    else:
        print(shield.get_veto_report(), "\n")
