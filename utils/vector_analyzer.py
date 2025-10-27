"""
Vector Analyzer Module

Generates embeddings and calculates vector distances between text samples.
"""

import numpy as np
from typing import List, Dict, Any, Tuple
from scipy.spatial.distance import cosine
import time
from .api_config import APIProvider


def get_embeddings(
    texts: List[str],
    client: Any,
    provider: APIProvider,
    config: dict
) -> np.ndarray:
    """
    Generate embeddings for a list of texts.

    Args:
        texts: List of text strings to embed
        client: LLM client (OpenAI or Anthropic)
        provider: The LLM provider being used
        config: Configuration dictionary

    Returns:
        NumPy array of embeddings (shape: [num_texts, embedding_dim])

    Raises:
        Exception: If embedding generation fails
    """
    max_retries = config['settings'].get('max_retries', 3)
    retry_delay = config['settings'].get('retry_delay', 2)

    if provider == APIProvider.OPENAI:
        return _get_openai_embeddings(texts, client, config, max_retries, retry_delay)
    elif provider == APIProvider.ANTHROPIC:
        # Anthropic doesn't provide embeddings, use sentence-transformers
        print("Note: Using sentence-transformers for embeddings (Anthropic doesn't provide embeddings)")
        return _get_sentence_transformer_embeddings(texts)
    else:
        raise ValueError(f"Unsupported provider: {provider}")


def _get_openai_embeddings(
    texts: List[str],
    client: Any,
    config: dict,
    max_retries: int,
    retry_delay: int
) -> np.ndarray:
    """
    Get embeddings using OpenAI API.

    Args:
        texts: List of texts to embed
        client: OpenAI client
        config: Configuration dictionary
        max_retries: Maximum number of retry attempts
        retry_delay: Delay between retries in seconds

    Returns:
        NumPy array of embeddings
    """
    model = config['models']['openai']['embedding_model']
    embeddings = []

    # Process in batches to handle rate limits
    batch_size = 100
    for i in range(0, len(texts), batch_size):
        batch = texts[i:i + batch_size]

        for attempt in range(max_retries):
            try:
                response = client.embeddings.create(
                    model=model,
                    input=batch
                )

                batch_embeddings = [item.embedding for item in response.data]
                embeddings.extend(batch_embeddings)
                break

            except Exception as e:
                if attempt < max_retries - 1:
                    print(f"Error getting embeddings (attempt {attempt + 1}/{max_retries}): {str(e)}")
                    print(f"Retrying in {retry_delay} seconds...")
                    time.sleep(retry_delay)
                else:
                    raise Exception(f"Failed to get embeddings after {max_retries} attempts: {str(e)}")

        # Small delay between batches to avoid rate limits
        if i + batch_size < len(texts):
            time.sleep(0.5)

    return np.array(embeddings)


def _get_sentence_transformer_embeddings(texts: List[str]) -> np.ndarray:
    """
    Get embeddings using sentence-transformers (local model).

    Args:
        texts: List of texts to embed

    Returns:
        NumPy array of embeddings

    Raises:
        ImportError: If sentence-transformers is not installed
    """
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError:
        raise ImportError(
            "sentence-transformers library not installed. "
            "Install it with: pip install sentence-transformers"
        )

    # Use a good general-purpose model
    print("Loading sentence-transformers model (this may take a moment)...")
    model = SentenceTransformer('all-MiniLM-L6-v2')

    print("Generating embeddings...")
    embeddings = model.encode(texts, show_progress_bar=True)

    return np.array(embeddings)


def calculate_cosine_distance(embedding1: np.ndarray, embedding2: np.ndarray) -> float:
    """
    Calculate cosine distance between two embeddings.

    Cosine distance = 1 - cosine similarity
    Range: [0, 2] where 0 = identical, 2 = opposite

    Args:
        embedding1: First embedding vector
        embedding2: Second embedding vector

    Returns:
        Cosine distance as a float
    """
    return float(cosine(embedding1, embedding2))


def calculate_cosine_similarity(embedding1: np.ndarray, embedding2: np.ndarray) -> float:
    """
    Calculate cosine similarity between two embeddings.

    Range: [-1, 1] where 1 = identical, -1 = opposite

    Args:
        embedding1: First embedding vector
        embedding2: Second embedding vector

    Returns:
        Cosine similarity as a float
    """
    return 1 - calculate_cosine_distance(embedding1, embedding2)


def calculate_similarity_metrics(
    original_embeddings: np.ndarray,
    retranslated_embeddings: np.ndarray,
    original_sentences: List[str] = None,
    retranslated_sentences: List[str] = None
) -> Dict[str, Any]:
    """
    Calculate comprehensive similarity metrics between original and retranslated texts.

    Args:
        original_embeddings: Embeddings of original sentences
        retranslated_embeddings: Embeddings of retranslated sentences
        original_sentences: Optional list of original sentences (for detailed output)
        retranslated_sentences: Optional list of retranslated sentences (for detailed output)

    Returns:
        Dictionary containing:
        - per_sentence_distances: List of distances for each sentence pair
        - per_sentence_similarities: List of similarities for each sentence pair
        - average_distance: Mean distance across all sentences
        - average_similarity: Mean similarity across all sentences
        - overall_score: Overall similarity score (0-1, where 1 is perfect)
        - min_distance: Minimum distance (best match)
        - max_distance: Maximum distance (worst match)
        - std_distance: Standard deviation of distances
    """
    if original_embeddings.shape[0] != retranslated_embeddings.shape[0]:
        raise ValueError("Number of original and retranslated embeddings must match")

    num_sentences = original_embeddings.shape[0]

    # Calculate per-sentence metrics
    distances = []
    similarities = []

    for i in range(num_sentences):
        distance = calculate_cosine_distance(
            original_embeddings[i],
            retranslated_embeddings[i]
        )
        similarity = 1 - distance

        distances.append(distance)
        similarities.append(similarity)

    # Calculate aggregate metrics
    distances_array = np.array(distances)
    average_distance = float(np.mean(distances_array))
    average_similarity = float(np.mean(similarities))
    min_distance = float(np.min(distances_array))
    max_distance = float(np.max(distances_array))
    std_distance = float(np.std(distances_array))

    # Overall score (normalized similarity)
    overall_score = average_similarity

    # Categorize similarity level
    if overall_score >= 0.8:
        similarity_level = "Excellent"
    elif overall_score >= 0.6:
        similarity_level = "Good"
    elif overall_score >= 0.4:
        similarity_level = "Moderate"
    else:
        similarity_level = "Poor"

    metrics = {
        'per_sentence_distances': distances,
        'per_sentence_similarities': similarities,
        'average_distance': average_distance,
        'average_similarity': average_similarity,
        'overall_score': overall_score,
        'similarity_level': similarity_level,
        'min_distance': min_distance,
        'max_distance': max_distance,
        'std_distance': std_distance,
        'num_sentences': num_sentences
    }

    # Add detailed sentence comparisons if provided
    if original_sentences and retranslated_sentences:
        comparisons = []
        for i in range(num_sentences):
            comparisons.append({
                'index': i + 1,
                'original': original_sentences[i],
                'retranslated': retranslated_sentences[i],
                'distance': distances[i],
                'similarity': similarities[i]
            })
        metrics['detailed_comparisons'] = comparisons

    return metrics


def format_metrics_display(metrics: Dict[str, Any]) -> str:
    """
    Format metrics for console display.

    Args:
        metrics: Metrics dictionary from calculate_similarity_metrics

    Returns:
        Formatted string for display
    """
    output = []
    output.append("\n" + "=" * 60)
    output.append("VECTOR DISTANCE ANALYSIS RESULTS")
    output.append("=" * 60)
    output.append(f"\nNumber of Sentences: {metrics['num_sentences']}")
    output.append(f"\nOverall Similarity Score: {metrics['overall_score']:.3f} ({metrics['similarity_level']})")
    output.append(f"Average Distance: {metrics['average_distance']:.3f}")
    output.append(f"Average Similarity: {metrics['average_similarity']:.3f}")
    output.append(f"\nBest Match Distance: {metrics['min_distance']:.3f}")
    output.append(f"Worst Match Distance: {metrics['max_distance']:.3f}")
    output.append(f"Standard Deviation: {metrics['std_distance']:.3f}")

    # Show distribution
    output.append("\nSimilarity Distribution:")
    high = sum(1 for s in metrics['per_sentence_similarities'] if s >= 0.8)
    medium = sum(1 for s in metrics['per_sentence_similarities'] if 0.5 <= s < 0.8)
    low = sum(1 for s in metrics['per_sentence_similarities'] if s < 0.5)

    output.append(f"  High similarity (≥0.8): {high} sentences")
    output.append(f"  Medium similarity (0.5-0.8): {medium} sentences")
    output.append(f"  Low similarity (<0.5): {low} sentences")

    output.append("=" * 60 + "\n")

    return "\n".join(output)
