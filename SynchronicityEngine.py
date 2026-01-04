
import re
from pathlib import Path
from datetime import datetime, timedelta

class SynchronicityEngine:
    """
    Detects "Meaningful Coincidences" between:
    - Physical Events (sensor data, system events)
    - Digital Notes (Wilson Journal entries)
    """
    
    def __init__(self, semantic_threshold=0.6):
        self.semantic_threshold = semantic_threshold
        self.journal_path = Path.home() / "wilson_journal.md"
        
    def extract_keywords(self, text):
        """Simple keyword extraction (in production, use embeddings)."""
        # Remove common words
        stopwords = {'the', 'a', 'an', 'is', 'are', 'was', 'were', 'to', 'of', 'in', 'for'}
        words = re.findall(r'\b\w+\b', text.lower())
        return [w for w in words if w not in stopwords and len(w) > 3]
    
    def calculate_overlap(self, event_keywords, note_keywords):
        """Calculate semantic overlap (Jaccard similarity)."""
        if not event_keywords or not note_keywords:
            return 0.0
        
        set_event = set(event_keywords)
        set_note = set(note_keywords)
        
        intersection = set_event & set_note
        union = set_event | set_note
        
        return len(intersection) / len(union) if union else 0.0
    
    def scan_journal(self, days_back=7):
        """Scan recent journal entries."""
        if not self.journal_path.exists():
            return []
        
        content = self.journal_path.read_text()
        keywords = self.extract_keywords(content)
        return keywords
    
    def detect_pattern(self, physical_event_description):
        """Main detection logic."""
        print("🌌 [Sync] Scanning for meaningful patterns...\n")
        
        # Get event keywords
        event_keywords = self.extract_keywords(physical_event_description)
        
        # Get journal keywords
        journal_keywords = self.scan_journal()
        
        # Calculate resonance
        resonance = self.calculate_overlap(event_keywords, journal_keywords)
        
        print(f"   Physical Event: '{physical_event_description}'")
        print(f"   Event Keywords: {event_keywords[:5]}")
        print(f"   Journal Keywords: {journal_keywords[:5]}")
        print(f"   Semantic Resonance: {resonance:.2f}\n")
        
        if resonance > self.semantic_threshold:
            print(f"   🎯 SYNCHRONICITY DETECTED!")
            print(f"      Resonance between Physics and Intent.\n")
            self.trigger_axiomatic_nudge(event_keywords, journal_keywords)
        else:
            print(f"   ℹ️  No significant pattern (threshold: {self.semantic_threshold})\n")
        
        return resonance
    
    def trigger_axiomatic_nudge(self, event_kw, journal_kw):
        """Suggest action based on synchronicity."""
        overlap = set(event_kw) & set(journal_kw)
        if overlap:
            print(f"   💡 Axiomatic Nudge:")
            print(f"      Common themes: {', '.join(list(overlap)[:3])}")
            print(f"      → Consider building a sovereign integration.\n")


if __name__ == "__main__":
    engine = SynchronicityEngine(semantic_threshold=0.15)
    
    # Simulate a physical event
    physical_event = "Warehouse humidity sensor detected spike. Moss growth observed in northwest corner."
    
    engine.detect_pattern(physical_event)
