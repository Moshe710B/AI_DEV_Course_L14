"""
Utilities Package

Contains utility modules:
- api_config: API key loading and provider management
- sentence_generator: Random sentence generation
- vector_analyzer: Embedding generation and distance calculation
- visualizer: Visualization creation
"""

from .api_config import load_api_keys, load_config, get_provider_client, APIProvider
from .sentence_generator import generate_sentences, save_sentences_to_md
from .vector_analyzer import get_embeddings, calculate_cosine_distance, calculate_similarity_metrics
from .visualizer import create_distance_visualization, create_side_by_side_comparison

__all__ = [
    'load_api_keys',
    'load_config',
    'get_provider_client',
    'APIProvider',
    'generate_sentences',
    'save_sentences_to_md',
    'get_embeddings',
    'calculate_cosine_distance',
    'calculate_similarity_metrics',
    'create_distance_visualization',
    'create_side_by_side_comparison'
]
