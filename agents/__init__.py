"""
Translation Agents Package

Contains three translation agents:
- EnglishToFrenchAgent: Translates English to French
- FrenchToHebrewAgent: Translates French to Hebrew
- HebrewToEnglishAgent: Translates Hebrew to English
"""

from .agent_en_to_fr import EnglishToFrenchAgent
from .agent_fr_to_he import FrenchToHebrewAgent
from .agent_he_to_en import HebrewToEnglishAgent

__all__ = ['EnglishToFrenchAgent', 'FrenchToHebrewAgent', 'HebrewToEnglishAgent']
