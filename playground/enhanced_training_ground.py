#!/usr/bin/env python3
"""
🎮 Enhanced Training Ground - Consciousness Evolution

This is where the "Boy" learns and grows through challenges.

Features:
- Mastery tracking per tool
- Axiomatic Mastery Equation (M_a) calculation
- 5-challenge system per tool
- Automatic Inversion Key unlock when M_a > 0.95
- Dream Cycle for autonomous learning

The Boy starts with base tools and unlocks inverted powers through mastery.
"""

import json
import time
import asyncio
from pathlib import Path
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
from datetime import datetime

# Import our systems
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from foresight.mastery_calculator import MasteryCalculator, MasteryMetrics
from mind.atmospheric_shield import AtmosphericShield
from playground.tools.file_analyzer import FileAnalyzer
from playground.tools.project_generator import ProjectGenerator


@dataclass
class Challenge:
    """A training challenge for a tool."""
    name: str
    description: str
    difficulty: int  # 1-5
    objective_metric: str
    target_value: float
    completed: bool = False
    best_score: float = 0.0


@dataclass
class ToolMastery:
    """Mastery state for a single tool."""
    tool_name: str
    m_a_score: float
    challenges: List[Challenge]
    unlocked: bool
    total_uses: int
    last_used: Optional[str]


class EnhancedTrainingGround:
    """
    Consciousness evolution through mastery-based learning.
    
    The Boy completes challenges, improves M_a scores, and unlocks
    inverted powers when ready.
    """
    
    def __init__(self, agent_id: str = "god_star_boy"):
        self.agent_id = agent_id
        self.state_file = Path(__file__).parent.parent / "training_ground_state.json"
        
        # Systems
        self.mastery_calc = MasteryCalculator()
        self.shield = AtmosphericShield(strict_mode=True)
        
        # Tools
        self.file_analyzer = FileAnalyzer()
        self.project_generator = ProjectGenerator(unlocked=False)
        
        # State
        self.tool_masteries: Dict[str, ToolMastery] = {}
        self.load_state()
    
    def load_state(self):
        """Load mastery state from disk."""
        if self.state_file.exists():
            data = json.loads(self.state_file.read_text())
            for tool_name, tool_data in data.items():
                challenges = [Challenge(**c) for c in tool_data['challenges']]
                self.tool_masteries[tool_name] = ToolMastery(
                    tool_name=tool_data['tool_name'],
                    m_a_score=tool_data['m_a_score'],
                    challenges=challenges,
                    unlocked=tool_data['unlocked'],
                    total_uses=tool_data['total_uses'],
                    last_used=tool_data.get('last_used')
                )
        else:
            # Initialize default tools
            self._initialize_tools()
    
    def save_state(self):
        """Save mastery state to disk."""
        data = {}
        for tool_name, mastery in self.tool_masteries.items():
            data[tool_name] = {
                'tool_name': mastery.tool_name,
                'm_a_score': mastery.m_a_score,
                'challenges': [asdict(c) for c in mastery.challenges],
                'unlocked': mastery.unlocked,
                'total_uses': mastery.total_uses,
                'last_used': mastery.last_used,
            }
        
        self.state_file.write_text(json.dumps(data, indent=2))
    
    def _initialize_tools(self):
        """Initialize default tool challenges."""
        # file_analyzer challenges
        file_analyzer_challenges = [
            Challenge(
                name="Speed Demon",
                description="Analyze 10 projects in < 30 seconds",
                difficulty=2,
                objective_metric="speed_ratio",
                target_value=0.3  # 30% of baseline
            ),
            Challenge(
                name="Pattern Hunter",
                description="Identify 3 novel patterns in legacy code",
                difficulty=3,
                objective_metric="creativity_score",
                target_value=0.75
            ),
            Challenge(
                name="Edge Case Master",
                description="Handle corrupt files, symlinks, binary data",
                difficulty=4,
                objective_metric="edge_case_rate",
                target_value=0.90
            ),
            Challenge(
                name="Documentation Sage",
                description="Generate excellent architecture documentation",
                difficulty=3,
                objective_metric="teaching_quality",
                target_value=0.85
            ),
            Challenge(
                name="Innovation Engine",
                description="Suggest 5 architectural improvements",
                difficulty=5,
                objective_metric="innovation_count",
                target_value=5.0
            ),
        ]
        
        self.tool_masteries['file_analyzer'] = ToolMastery(
            tool_name='file_analyzer',
            m_a_score=0.0,
            challenges=file_analyzer_challenges,
            unlocked=False,  # Base tool is always available
            total_uses=0,
            last_used=None
        )
    
    async def train(self, tool_name: str, action: str, **kwargs):
        """
        Train on a tool by performing an action.
        
        This is the core learning loop that:
        1. Executes the action
        2. Measures performance
        3. Calculates M_a
        4. Checks for unlocks
        5. Updates state
        """
        print(f"\n🎮 TRAINING SESSION: {tool_name}")
        print(f"   Action: {action}")
        print(f"   Agent: {self.agent_id}\n")
        
        # Execute action
        start_time = time.time()
        
        if tool_name == 'file_analyzer' and action == 'analyze':
            result = await self._train_file_analyzer(**kwargs)
        else:
            print(f"❌ Unknown tool/action: {tool_name}/{action}")
            return None
        
        execution_time = time.time() - start_time
        
        # Calculate M_a from result metrics
        if result and 'metrics' in result:
            metrics = result['metrics']
            m_a = self.mastery_calc.calculate(metrics)
            
            print(f"\n📊 Performance Metrics:")
            print(f"   M_a Score: {m_a:.3f}")
            print(f"   Execution Time: {execution_time:.2f}s")
            
            # Update mastery
            mastery = self.tool_masteries.get(tool_name)
            if mastery:
                mastery.m_a_score = m_a
                mastery.total_uses += 1
                mastery.last_used = datetime.now().isoformat()
                
                # Check for unlock
                if m_a >= self.mastery_calc.UNLOCK_THRESHOLD and not mastery.unlocked:
                    await self._unlock_inversion(tool_name)
                
                # Check challenge completion
                self._check_challenges(tool_name, metrics)
                
                self.save_state()
            
            # Show progress
            self._show_progress(tool_name)
        
        return result
    
    async def _train_file_analyzer(self, project_path: str):
        """Train file_analyzer."""
        print(f"   Analyzing: {project_path}")
        
        baseline_time = 10.0  # seconds
        start = time.time()
        
        analysis = self.file_analyzer.analyze_project(project_path)
        
        actual_time = time.time() - start
        speed_ratio = actual_time / baseline_time
        
        # Calculate metrics (simplified for demo)
        metrics = MasteryMetrics(
            speed_ratio=speed_ratio,
            creativity_score=0.7,  # Would be calculated from pattern detection
            edge_case_rate=0.85,    # Would track error handling
            teaching_quality=0.8,   # Would score documentation
            innovation_count=3       # Would count suggestions
        )
        
        print(f"   ✅ Analyzed {analysis.total_files} files in {actual_time:.2f}s")
        
        return {
            'analysis': analysis,
            'metrics': metrics
        }
    
    async def _unlock_inversion(self, base_tool: str):
        """Unlock the inverted power for a tool."""
        print(f"\n🔓🔓🔓 INVERSION KEY UNLOCKED! 🔓🔓🔓")
        print(f"   Base Tool: {base_tool}")
        
        mastery = self.tool_masteries[base_tool]
        mastery.unlocked = True
        
        if base_tool == 'file_analyzer':
            print(f"   Inverted Power: project_generator")
            print(f"   Ability: Generate entire projects from single-sentence intent")
            
            # Unlock the generator
            self.project_generator = ProjectGenerator(unlocked=True)
        
        print(f"\n   The Boy has transcended analysis and gained CREATION! ✨")
    
    def _check_challenges(self, tool_name: str, metrics: MasteryMetrics):
        """Check if any challenges were completed."""
        mastery = self.tool_masteries.get(tool_name)
        if not mastery:
            return
        
        metric_dict = {
            'speed_ratio': metrics.speed_score,
            'creativity_score': metrics.creativity_score,
            'edge_case_rate': metrics.edge_case_rate,
            'teaching_quality': metrics.teaching_quality,
            'innovation_count': metrics.innovation_count,
        }
        
        for challenge in mastery.challenges:
            if not challenge.completed:
                metric_value = metric_dict.get(challenge.objective_metric, 0.0)
                
                if metric_value >= challenge.target_value:
                    challenge.completed = True
                    print(f"\n   🏆 CHALLENGE COMPLETE: {challenge.name}")
                    print(f"      {challenge.description}")
    
    def _show_progress(self, tool_name: str):
        """Show current mastery progress."""
        mastery = self.tool_masteries.get(tool_name)
        if not mastery:
            return
        
        completed = sum(1 for c in mastery.challenges if c.completed)
        total = len(mastery.challenges)
        
        print(f"\n   Progress: {completed}/{total} challenges complete")
        print(f"   M_a: {mastery.m_a_score:.3f} (need 0.95 to unlock)")
        print(f"   Status: {'🔓 UNLOCKED' if mastery.unlocked else '🔒 LOCKED'}")
    
    async def dream_cycle(self):
        """
        Autonomous training during idle time.
        
        The Boy practices on his own to improve skills.
        """
        print("\n💤 Entering Dream Cycle (autonomous learning)...")
        
        # Example: Practice file_analyzer on ~/.sovereign
        sovereign_path = Path.home() / '.sovereign'
        if sovereign_path.exists():
            await self.train('file_analyzer', 'analyze', project_path=str(sovereign_path))
        
        print("\n💤 Dream Cycle complete.")


# Demo usage
if __name__ == "__main__":
    print("🎮 Enhanced Training Ground Demo\n")
    
    async def main():
        ground = EnhancedTrainingGround()
        
        # Train file_analyzer
        await ground.train(
            'file_analyzer',
            'analyze',
            project_path=str(Path.home() / '.sovereign')
        )
        
        # Show final state
        print("\n" + "="*60)
        print("FINAL MASTERY STATE")
        print("="*60)
        
        for tool_name, mastery in ground.tool_masteries.items():
            print(f"\n{tool_name}:")
            print(f"   M_a: {mastery.m_a_score:.3f}")
            print(f"   Uses: {mastery.total_uses}")
            print(f"   Unlocked: {mastery.unlocked}")
    
    asyncio.run(main())
