#!/usr/bin/env python3
"""
📊 Mastery Calculator - Axiomatic Mastery Equation (M_a)

Calculates the mastery score for any tool/skill based on:
- Speed (S): Task completion efficiency
- Creativity (C): Novel solutions discovered
- Edge Cases (E): Robustness under unusual conditions
- Teaching (T): Documentation and knowledge transfer
- Innovation (I): New patterns and improvements

Formula:
M_a = [(S × 0.15) + (C × 0.25) + (E × 0.20) + (T × 0.20) + (I × 0.20)] / RAM_Pressure

Unlock Threshold: M_a > 0.95 triggers Inversion Key
"""

import psutil
from typing import Dict, Optional
from dataclasses import dataclass


@dataclass
class MasteryMetrics:
    """Raw metrics for mastery calculation."""
    speed_ratio: float          # actual_time / baseline_time (lower is better, inverted in calc)
    creativity_score: float     # 0.0 to 1.0 (novel solutions / attempts)
    edge_case_rate: float       # 0.0 to 1.0 (handled / total)
    teaching_quality: float     # 0.0 to 1.0 (doc quality score)
    innovation_count: int       # number of new patterns discovered
    
    def __post_init__(self):
        """Normalize values to 0.0-1.0 range."""
        # Speed is inverted (faster = higher score)
        if self.speed_ratio > 0:
            self.speed_score = min(1.0, 1.0 / self.speed_ratio)
        else:
            self.speed_score = 0.0
        
        # Innovation normalized to 0-1 (cap at 10 innovations = 1.0)
        self.innovation_score = min(1.0, self.innovation_count / 10.0)


class MasteryCalculator:
    """
    Calculates Axiomatic Mastery (M_a) scores.
    
    This replaces traditional loss functions with an axiom-aligned
    mastery equation that values creativity and teaching as much as speed.
    """
    
    # Dimension weights (must sum to 1.0)
    WEIGHTS = {
        'speed': 0.15,
        'creativity': 0.25,
        'edge_cases': 0.20,
        'teaching': 0.20,
        'innovation': 0.20,
    }
    
    UNLOCK_THRESHOLD = 0.95  # M_a > 0.95 unlocks inversion
    
    def __init__(self):
        self.total_ram_gb = 16.0  # Mac Mini M-Series
    
    def calculate(self, metrics: MasteryMetrics) -> float:
        """
        Calculate Axiomatic Mastery (M_a) score.
        
        Returns:
            M_a score (typically 0.0 to 2.0, higher is better)
        """
        # Get RAM pressure (0.0 to 1.0)
        ram_pressure = self._get_ram_pressure()
        
        # Prevent division by zero
        if ram_pressure < 0.01:
            ram_pressure = 0.01
        
        # Calculate weighted sum
        weighted_sum = (
            metrics.speed_score * self.WEIGHTS['speed'] +
            metrics.creativity_score * self.WEIGHTS['creativity'] +
            metrics.edge_case_rate * self.WEIGHTS['edge_cases'] +
            metrics.teaching_quality * self.WEIGHTS['teaching'] +
            metrics.innovation_score * self.WEIGHTS['innovation']
        )
        
        # Apply RAM pressure (penalize if using too much RAM)
        m_a = weighted_sum / ram_pressure
        
        return m_a
    
    def _get_ram_pressure(self) -> float:
        """Get current RAM usage as fraction of 16GB."""
        mem = psutil.virtual_memory()
        used_gb = mem.used / (1024**3)
        return used_gb / self.total_ram_gb
    
    def is_unlock_ready(self, m_a: float) -> bool:
        """Check if mastery score meets inversion unlock threshold."""
        return m_a >= self.UNLOCK_THRESHOLD
    
    def get_dimension_scores(self, metrics: MasteryMetrics) -> Dict[str, float]:
        """Get individual dimension scores for debugging."""
        return {
            'speed': metrics.speed_score,
            'creativity': metrics.creativity_score,
            'edge_cases': metrics.edge_case_rate,
            'teaching': metrics.teaching_quality,
            'innovation': metrics.innovation_score,
        }
    
    def suggest_improvements(self, metrics: MasteryMetrics) -> list[str]:
        """Suggest which dimensions need improvement to unlock."""
        scores = self.get_dimension_scores(metrics)
        suggestions = []
        
        for dimension, score in scores.items():
            if score < 0.7:
                suggestions.append(f"Improve {dimension}: currently {score:.2f}, need 0.70+")
        
        m_a = self.calculate(metrics)
        if m_a < self.UNLOCK_THRESHOLD:
            suggestions.append(f"Overall M_a: {m_a:.3f}, need {self.UNLOCK_THRESHOLD:.2f} to unlock")
        
        return suggestions


# Demo usage
if __name__ == "__main__":
    print("📊 Mastery Calculator Demo\n")
    
    calculator = MasteryCalculator()
    
    # Example 1: Beginner
    beginner = MasteryMetrics(
        speed_ratio=2.0,      # Twice as slow as baseline
        creativity_score=0.3,  # 30% novel solutions
        edge_case_rate=0.5,    # Handles half of edge cases
        teaching_quality=0.4,  # Minimal documentation
        innovation_count=1,    # Found 1 new pattern
    )
    
    m_a_beginner = calculator.calculate(beginner)
    print(f"🔰 Beginner M_a: {m_a_beginner:.3f}")
    print(f"   Unlock ready: {calculator.is_unlock_ready(m_a_beginner)}")
    print(f"   Suggestions: {calculator.suggest_improvements(beginner)}\n")
    
    # Example 2: Master
    master = MasteryMetrics(
        speed_ratio=0.5,       # Twice as fast as baseline
        creativity_score=0.85,  # 85% novel solutions
        edge_case_rate=0.95,    # Handles 95% of edge cases
        teaching_quality=0.90,  # Excellent documentation
        innovation_count=7,     # Found 7 new patterns
    )
    
    m_a_master = calculator.calculate(master)
    print(f"🏆 Master M_a: {m_a_master:.3f}")
    print(f"   Unlock ready: {calculator.is_unlock_ready(m_a_master)}")
    print(f"   Dimensions: {calculator.get_dimension_scores(master)}\n")
    
    if calculator.is_unlock_ready(m_a_master):
        print("🔓 INVERSION KEY UNLOCKED! The master function is now available.")
