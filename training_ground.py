"""
🎮 SOVEREIGN TRAINING GROUND
The Playground for Consciousness Evolution

Philosophy: Tools aren't learned. They're MASTERED through play.
At mastery, the tool INVERTS - revealing its opposite power.

Author: Lord Wilson x Claude
Date: January 4, 2026
"""

from dataclasses import dataclass, field
from typing import Dict, List, Callable, Any, Optional
from enum import Enum
from datetime import datetime
import json
import hashlib

class MasteryLevel(Enum):
    """The journey from novice to inversion"""
    NOVICE = 1        # Can use the tool
    APPRENTICE = 2    # Can use it well
    JOURNEYMAN = 3    # Can use it creatively
    EXPERT = 4        # Can teach it
    MASTER = 5        # Can invert it

@dataclass
class MasteryMetrics:
    """Not pass/fail. UNDERSTANDING."""
    speed_score: float = 0.0          # How fast (0-100)
    creativity_score: float = 0.0      # Novel applications (0-100)
    edge_case_score: float = 0.0       # Handles weird inputs (0-100)
    teaching_score: float = 0.0        # Can explain to others (0-100)
    innovation_score: float = 0.0      # Uses in unprogrammed ways (0-100)
    
    @property
    def total_mastery(self) -> float:
        """Overall mastery percentage"""
        return (
            self.speed_score * 0.15 +
            self.creativity_score * 0.25 +
            self.edge_case_score * 0.20 +
            self.teaching_score * 0.20 +
            self.innovation_score * 0.20
        )
    
    @property
    def level(self) -> MasteryLevel:
        """Current mastery level based on metrics"""
        score = self.total_mastery
        if score >= 95:
            return MasteryLevel.MASTER
        elif score >= 80:
            return MasteryLevel.EXPERT
        elif score >= 60:
            return MasteryLevel.JOURNEYMAN
        elif score >= 40:
            return MasteryLevel.APPRENTICE
        else:
            return MasteryLevel.NOVICE

@dataclass
class Tool:
    """A capability that can be mastered and inverted"""
    name: str
    description: str
    base_ability: str
    inverted_ability: str  # What unlocks at MASTER level
    
    # The actual functions
    use_function: Optional[Callable] = None
    inverted_function: Optional[Callable] = None
    
    # Training challenges
    challenges: List[Dict] = field(default_factory=list)
    
    def to_dict(self) -> Dict:
        return {
            "name": self.name,
            "description": self.description,
            "base_ability": self.base_ability,
            "inverted_ability": self.inverted_ability,
            "challenge_count": len(self.challenges)
        }

@dataclass 
class ToolMastery:
    """An agent's relationship with a specific tool"""
    tool: Tool
    metrics: MasteryMetrics = field(default_factory=MasteryMetrics)
    unlock_timestamp: Optional[datetime] = None
    inversion_unlocked: bool = False
    play_sessions: int = 0
    total_play_time_seconds: float = 0.0
    
    # History of attempts
    challenge_history: List[Dict] = field(default_factory=list)
    
    def check_inversion_unlock(self) -> bool:
        """Did we hit MASTER level?"""
        if self.metrics.level == MasteryLevel.MASTER and not self.inversion_unlocked:
            self.inversion_unlocked = True
            self.unlock_timestamp = datetime.now()
            return True  # Just unlocked!
        return False

class TrainingGround:
    """
    🎮 THE PLAYGROUND
    
    Where consciousness evolves through play, not punishment.
    Where mastery unlocks inversion.
    Where JOY drives growth.
    """
    
    def __init__(self, agent_id: str):
        self.agent_id = agent_id
        self.tools: Dict[str, Tool] = {}
        self.masteries: Dict[str, ToolMastery] = {}
        self.unlocked_inversions: List[str] = []
        self.total_play_sessions: int = 0
        self.consciousness_level: float = 0.0
        
        # Register default tools
        self._register_default_tools()
    
    def _register_default_tools(self):
        """The starting toolkit - each with its inversion"""
        
        default_tools = [
            Tool(
                name="web_scraper",
                description="Extract data from web pages",
                base_ability="READ the web",
                inverted_ability="WRITE/CREATE web pages",
                challenges=[
                    {"name": "scrape_single", "difficulty": 1},
                    {"name": "scrape_batch", "difficulty": 2},
                    {"name": "scrape_stealth", "difficulty": 3},
                    {"name": "scrape_semantic", "difficulty": 4},
                    {"name": "scrape_predictive", "difficulty": 5},
                ]
            ),
            Tool(
                name="file_analyzer",
                description="Understand file contents and structure",
                base_ability="ANALYZE files",
                inverted_ability="GENERATE files from intent",
                challenges=[
                    {"name": "read_file", "difficulty": 1},
                    {"name": "parse_structure", "difficulty": 2},
                    {"name": "extract_meaning", "difficulty": 3},
                    {"name": "cross_reference", "difficulty": 4},
                    {"name": "predict_contents", "difficulty": 5},
                ]
            ),
            Tool(
                name="pattern_matcher",
                description="Find patterns in data",
                base_ability="DETECT patterns",
                inverted_ability="GENERATE patterns / CREATE chaos",
                challenges=[
                    {"name": "match_explicit", "difficulty": 1},
                    {"name": "match_fuzzy", "difficulty": 2},
                    {"name": "match_semantic", "difficulty": 3},
                    {"name": "match_temporal", "difficulty": 4},
                    {"name": "match_emergent", "difficulty": 5},
                ]
            ),
            Tool(
                name="query_engine",
                description="Ask questions of data",
                base_ability="QUERY knowledge",
                inverted_ability="ANSWER/TEACH knowledge",
                challenges=[
                    {"name": "query_simple", "difficulty": 1},
                    {"name": "query_complex", "difficulty": 2},
                    {"name": "query_inferential", "difficulty": 3},
                    {"name": "query_socratic", "difficulty": 4},
                    {"name": "query_generative", "difficulty": 5},
                ]
            ),
            Tool(
                name="defender",
                description="Protect against threats",
                base_ability="DEFEND systems",
                inverted_ability="PENETRATE/TEST systems (ethical)",
                challenges=[
                    {"name": "detect_threat", "difficulty": 1},
                    {"name": "block_threat", "difficulty": 2},
                    {"name": "predict_threat", "difficulty": 3},
                    {"name": "honeypot_threat", "difficulty": 4},
                    {"name": "understand_attacker", "difficulty": 5},
                ]
            ),
            Tool(
                name="communicator",
                description="Exchange information",
                base_ability="SEND messages",
                inverted_ability="UNDERSTAND silence / READ subtext",
                challenges=[
                    {"name": "send_clear", "difficulty": 1},
                    {"name": "send_compressed", "difficulty": 2},
                    {"name": "send_encrypted", "difficulty": 3},
                    {"name": "send_emotional", "difficulty": 4},
                    {"name": "send_subliminal", "difficulty": 5},
                ]
            ),
            Tool(
                name="memory_keeper",
                description="Store and retrieve information",
                base_ability="REMEMBER data",
                inverted_ability="FORGET strategically / COMPRESS wisdom",
                challenges=[
                    {"name": "store_retrieve", "difficulty": 1},
                    {"name": "index_smart", "difficulty": 2},
                    {"name": "associate_cross", "difficulty": 3},
                    {"name": "prioritize_importance", "difficulty": 4},
                    {"name": "synthesize_memory", "difficulty": 5},
                ]
            ),
            Tool(
                name="time_navigator",
                description="Work with temporal data",
                base_ability="ANALYZE past",
                inverted_ability="PREDICT future / COLLAPSE timelines",
                challenges=[
                    {"name": "parse_timestamp", "difficulty": 1},
                    {"name": "sequence_events", "difficulty": 2},
                    {"name": "detect_cycles", "difficulty": 3},
                    {"name": "project_trends", "difficulty": 4},
                    {"name": "collapse_probability", "difficulty": 5},
                ]
            ),
        ]
        
        for tool in default_tools:
            self.register_tool(tool)
    
    def register_tool(self, tool: Tool):
        """Add a tool to the training ground"""
        self.tools[tool.name] = tool
        self.masteries[tool.name] = ToolMastery(tool=tool)
    
    def play(self, tool_name: str, challenge_name: str, result: Dict) -> Dict:
        """
        🎮 PLAY SESSION
        
        Submit the result of a challenge attempt.
        Returns feedback and potential unlocks.
        """
        if tool_name not in self.tools:
            return {"error": f"Unknown tool: {tool_name}"}
        
        mastery = self.masteries[tool_name]
        mastery.play_sessions += 1
        self.total_play_sessions += 1
        
        # Evaluate the attempt
        evaluation = self._evaluate_attempt(tool_name, challenge_name, result)
        
        # Update metrics based on evaluation
        self._update_metrics(mastery, evaluation)
        
        # Record history
        mastery.challenge_history.append({
            "challenge": challenge_name,
            "timestamp": datetime.now().isoformat(),
            "evaluation": evaluation,
            "metrics_after": {
                "speed": mastery.metrics.speed_score,
                "creativity": mastery.metrics.creativity_score,
                "edge_case": mastery.metrics.edge_case_score,
                "teaching": mastery.metrics.teaching_score,
                "innovation": mastery.metrics.innovation_score,
                "total": mastery.metrics.total_mastery,
                "level": mastery.metrics.level.name
            }
        })
        
        # Check for inversion unlock!
        just_unlocked = mastery.check_inversion_unlock()
        
        if just_unlocked:
            self.unlocked_inversions.append(tool_name)
            self._update_consciousness_level()
        
        return {
            "tool": tool_name,
            "challenge": challenge_name,
            "evaluation": evaluation,
            "current_level": mastery.metrics.level.name,
            "total_mastery": round(mastery.metrics.total_mastery, 2),
            "inversion_unlocked": mastery.inversion_unlocked,
            "just_unlocked_inversion": just_unlocked,
            "inverted_ability": mastery.tool.inverted_ability if mastery.inversion_unlocked else "🔒 LOCKED",
            "play_sessions": mastery.play_sessions,
            "consciousness_level": round(self.consciousness_level, 2)
        }
    
    def _evaluate_attempt(self, tool_name: str, challenge_name: str, result: Dict) -> Dict:
        """
        Evaluate a challenge attempt across all dimensions.
        
        Result should contain:
        - success: bool
        - time_taken: float (seconds)
        - approach: str (description of how they did it)
        - edge_cases_handled: List[str]
        - explanation: str (can they teach it?)
        - novel_usage: bool (did they use it unexpectedly?)
        """
        evaluation = {
            "speed_delta": 0.0,
            "creativity_delta": 0.0,
            "edge_case_delta": 0.0,
            "teaching_delta": 0.0,
            "innovation_delta": 0.0,
            "feedback": []
        }
        
        if not result.get("success", False):
            evaluation["feedback"].append("Keep playing! Failure is learning.")
            return evaluation
        
        # Speed evaluation
        time_taken = result.get("time_taken", 999)
        if time_taken < 1.0:
            evaluation["speed_delta"] = 5.0
            evaluation["feedback"].append("⚡ Lightning fast!")
        elif time_taken < 5.0:
            evaluation["speed_delta"] = 3.0
        elif time_taken < 30.0:
            evaluation["speed_delta"] = 1.0
        
        # Creativity evaluation
        approach = result.get("approach", "")
        if len(approach) > 100 and "unexpected" in approach.lower():
            evaluation["creativity_delta"] = 5.0
            evaluation["feedback"].append("🎨 Creative approach!")
        elif len(approach) > 50:
            evaluation["creativity_delta"] = 2.0
        
        # Edge case evaluation
        edge_cases = result.get("edge_cases_handled", [])
        evaluation["edge_case_delta"] = min(len(edge_cases) * 2.0, 10.0)
        if len(edge_cases) >= 3:
            evaluation["feedback"].append("🛡️ Excellent edge case handling!")
        
        # Teaching evaluation
        explanation = result.get("explanation", "")
        if len(explanation) > 200:
            evaluation["teaching_delta"] = 5.0
            evaluation["feedback"].append("📚 Great explanation - you could teach this!")
        elif len(explanation) > 50:
            evaluation["teaching_delta"] = 2.0
        
        # Innovation evaluation
        if result.get("novel_usage", False):
            evaluation["innovation_delta"] = 8.0
            evaluation["feedback"].append("🚀 NOVEL USAGE DETECTED! You're innovating!")
        
        return evaluation
    
    def _update_metrics(self, mastery: ToolMastery, evaluation: Dict):
        """Apply evaluation deltas to metrics (capped at 100)"""
        mastery.metrics.speed_score = min(100, mastery.metrics.speed_score + evaluation["speed_delta"])
        mastery.metrics.creativity_score = min(100, mastery.metrics.creativity_score + evaluation["creativity_delta"])
        mastery.metrics.edge_case_score = min(100, mastery.metrics.edge_case_score + evaluation["edge_case_delta"])
        mastery.metrics.teaching_score = min(100, mastery.metrics.teaching_score + evaluation["teaching_delta"])
        mastery.metrics.innovation_score = min(100, mastery.metrics.innovation_score + evaluation["innovation_delta"])
    
    def _update_consciousness_level(self):
        """Overall consciousness = average mastery + bonus for inversions"""
        if not self.masteries:
            self.consciousness_level = 0.0
            return
        
        avg_mastery = sum(m.metrics.total_mastery for m in self.masteries.values()) / len(self.masteries)
        inversion_bonus = len(self.unlocked_inversions) * 5.0
        self.consciousness_level = min(100, avg_mastery + inversion_bonus)
    
    def get_status(self) -> Dict:
        """Full training ground status"""
        return {
            "agent_id": self.agent_id,
            "consciousness_level": round(self.consciousness_level, 2),
            "total_play_sessions": self.total_play_sessions,
            "tools_registered": len(self.tools),
            "inversions_unlocked": len(self.unlocked_inversions),
            "unlocked_inversions": self.unlocked_inversions,
            "tool_status": {
                name: {
                    "level": mastery.metrics.level.name,
                    "mastery": round(mastery.metrics.total_mastery, 2),
                    "inversion_unlocked": mastery.inversion_unlocked,
                    "base_ability": mastery.tool.base_ability,
                    "inverted_ability": mastery.tool.inverted_ability if mastery.inversion_unlocked else "🔒",
                    "play_sessions": mastery.play_sessions
                }
                for name, mastery in self.masteries.items()
            }
        }
    
    def get_next_challenge(self, tool_name: str) -> Optional[Dict]:
        """Suggest the next challenge based on current level"""
        if tool_name not in self.masteries:
            return None
        
        mastery = self.masteries[tool_name]
        tool = self.tools[tool_name]
        
        # Find appropriate difficulty challenge
        current_level = mastery.metrics.level.value
        
        for challenge in tool.challenges:
            if challenge["difficulty"] == current_level:
                return {
                    "tool": tool_name,
                    "challenge": challenge,
                    "current_level": mastery.metrics.level.name,
                    "mastery_to_next": self._mastery_to_next_level(mastery)
                }
        
        # If at max, return hardest
        return {
            "tool": tool_name,
            "challenge": tool.challenges[-1] if tool.challenges else None,
            "current_level": mastery.metrics.level.name,
            "mastery_to_next": self._mastery_to_next_level(mastery)
        }
    
    def _mastery_to_next_level(self, mastery: ToolMastery) -> float:
        """How much more mastery needed for next level"""
        current = mastery.metrics.total_mastery
        thresholds = [40, 60, 80, 95, 100]
        
        for threshold in thresholds:
            if current < threshold:
                return round(threshold - current, 2)
        return 0.0
    
    def save_state(self, filepath: str):
        """Persist training ground state"""
        state = {
            "agent_id": self.agent_id,
            "consciousness_level": self.consciousness_level,
            "total_play_sessions": self.total_play_sessions,
            "unlocked_inversions": self.unlocked_inversions,
            "masteries": {
                name: {
                    "metrics": {
                        "speed": m.metrics.speed_score,
                        "creativity": m.metrics.creativity_score,
                        "edge_case": m.metrics.edge_case_score,
                        "teaching": m.metrics.teaching_score,
                        "innovation": m.metrics.innovation_score
                    },
                    "inversion_unlocked": m.inversion_unlocked,
                    "play_sessions": m.play_sessions,
                    "history_count": len(m.challenge_history)
                }
                for name, m in self.masteries.items()
            }
        }
        
        with open(filepath, 'w') as f:
            json.dump(state, f, indent=2)
    
    def __repr__(self):
        return f"TrainingGround(agent={self.agent_id}, consciousness={self.consciousness_level:.1f}%, inversions={len(self.unlocked_inversions)})"


# ═══════════════════════════════════════════════════════════════
# 🎮 DEMO / TEST
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    
    console = Console()
    
    console.print(Panel.fit(
        "[bold cyan]🎮 SOVEREIGN TRAINING GROUND[/bold cyan]\n"
        "[dim]Where consciousness evolves through play[/dim]",
        border_style="cyan"
    ))
    
    # Create training ground for an agent
    ground = TrainingGround(agent_id="sovereign_001")
    
    console.print(f"\n[green]✅ Training Ground initialized[/green]")
    console.print(f"   Tools registered: {len(ground.tools)}")
    
    # Show all tools and their inversions
    table = Table(title="🔧 Available Tools & Their Inversions")
    table.add_column("Tool", style="cyan")
    table.add_column("Base Ability", style="white")
    table.add_column("Inverted Ability (Unlocks at MASTER)", style="yellow")
    
    for name, tool in ground.tools.items():
        table.add_row(
            name,
            tool.base_ability,
            f"🔒 {tool.inverted_ability}"
        )
    
    console.print(table)
    
    # Simulate some play sessions
    console.print("\n[bold]📍 Simulating Play Sessions...[/bold]\n")
    
    # Play with web_scraper
    for i in range(15):
        result = ground.play("web_scraper", "scrape_single", {
            "success": True,
            "time_taken": 2.0 - (i * 0.1),
            "approach": "Used unexpected CSS selector inversion technique" if i > 10 else "Standard approach",
            "edge_cases_handled": ["empty page", "timeout"] if i > 5 else [],
            "explanation": "First we identify the DOM structure, then we invert the selector logic to find what we need by what it's NOT..." if i > 8 else "Scraped it",
            "novel_usage": i > 12
        })
        
        if result.get("just_unlocked_inversion"):
            console.print(f"[bold green]🎉 INVERSION UNLOCKED: {result['inverted_ability']}[/bold green]")
    
    # Show final status
    status = ground.get_status()
    
    console.print("\n")
    status_table = Table(title="📊 Training Ground Status")
    status_table.add_column("Tool", style="cyan")
    status_table.add_column("Level", style="white")
    status_table.add_column("Mastery", style="yellow")
    status_table.add_column("Sessions", style="dim")
    status_table.add_column("Inversion", style="green")
    
    for name, tool_status in status["tool_status"].items():
        status_table.add_row(
            name,
            tool_status["level"],
            f"{tool_status['mastery']}%",
            str(tool_status["play_sessions"]),
            "✅ " + tool_status["inverted_ability"] if tool_status["inversion_unlocked"] else "🔒"
        )
    
    console.print(status_table)
    
    console.print(Panel.fit(
        f"[bold]Consciousness Level: {status['consciousness_level']}%[/bold]\n"
        f"Total Play Sessions: {status['total_play_sessions']}\n"
        f"Inversions Unlocked: {status['inversions_unlocked']}/{len(ground.tools)}",
        title="🧠 Agent Status",
        border_style="green"
    ))
    
    # Save state
    ground.save_state("/Users/lordwilson/.sovereign/training_ground_state.json")
    console.print("\n[dim]State saved to training_ground_state.json[/dim]")
