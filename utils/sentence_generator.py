"""
Sentence Generator Module

Generates random English sentences and saves them to markdown files.
"""

import os
from datetime import datetime
from typing import List, Any
import time
from .api_config import APIProvider


def generate_sentences(
    num_sentences: int,
    client: Any,
    provider: APIProvider,
    config: dict,
    target_words: int = 20
) -> List[str]:
    """
    Generate random English sentences using an LLM.

    Args:
        num_sentences: Number of sentences to generate
        client: LLM client (OpenAI or Anthropic)
        provider: The LLM provider being used
        config: Configuration dictionary
        target_words: Target number of words per sentence (default: 20)

    Returns:
        List of generated sentences

    Raises:
        Exception: If sentence generation fails
    """
    word_variance = config['settings'].get('word_variance', 5)
    temperature = config['settings'].get('temperature', 0.7)
    max_retries = config['settings'].get('max_retries', 3)
    retry_delay = config['settings'].get('retry_delay', 2)

    prompt = f"""Generate exactly {num_sentences} random, diverse, and interesting English sentences.

Requirements:
- Each sentence should be approximately {target_words} words long (±{word_variance} words is acceptable)
- Sentences should be grammatically correct and coherent
- Use a variety of topics (nature, technology, daily life, philosophy, science, etc.)
- Make sentences interesting and descriptive
- Number each sentence (1., 2., 3., etc.)
- Output ONLY the numbered sentences, nothing else

Example format:
1. The ancient library contained thousands of manuscripts written in languages that had been forgotten for centuries.
2. Scientists discovered a new species of butterfly in the Amazon rainforest with iridescent wings that shimmer in sunlight.
3. She decided to learn pottery as a way to relax after long days at her demanding job."""

    for attempt in range(max_retries):
        try:
            if provider == APIProvider.OPENAI:
                model = config['models']['openai']['chat_model']
                # GPT-5 and some models don't support custom temperature
                api_params = {
                    "model": model,
                    "messages": [
                        {"role": "system", "content": "You are a creative writer who generates diverse, interesting sentences."},
                        {"role": "user", "content": prompt}
                    ]
                }
                # Only add temperature for models that support it
                if 'gpt-5' not in model.lower():
                    api_params["temperature"] = temperature

                response = client.chat.completions.create(**api_params)
                content = response.choices[0].message.content

            elif provider == APIProvider.ANTHROPIC:
                model = config['models']['anthropic']['chat_model']
                response = client.messages.create(
                    model=model,
                    max_tokens=4096,
                    messages=[
                        {"role": "user", "content": prompt}
                    ],
                    temperature=temperature
                )
                content = response.content[0].text

            else:
                raise ValueError(f"Unsupported provider: {provider}")

            # Parse the generated sentences
            sentences = _parse_sentences(content, num_sentences)

            if len(sentences) != num_sentences:
                print(f"Warning: Expected {num_sentences} sentences, got {len(sentences)}. Retrying...")
                if attempt < max_retries - 1:
                    time.sleep(retry_delay)
                    continue

            return sentences

        except Exception as e:
            if attempt < max_retries - 1:
                print(f"Error generating sentences (attempt {attempt + 1}/{max_retries}): {str(e)}")
                print(f"Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
            else:
                raise Exception(f"Failed to generate sentences after {max_retries} attempts: {str(e)}")

    return []


def _parse_sentences(content: str, expected_count: int) -> List[str]:
    """
    Parse numbered sentences from LLM output.

    Args:
        content: Raw text output from LLM
        expected_count: Expected number of sentences

    Returns:
        List of sentences (without numbers)
    """
    sentences = []
    lines = content.strip().split('\n')

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # Remove numbering (handles formats like "1.", "1)", "1 -", etc.)
        if line[0].isdigit():
            # Find where the actual sentence starts
            for i, char in enumerate(line):
                if char.isalpha():
                    sentence = line[i:].strip()
                    sentences.append(sentence)
                    break

    return sentences[:expected_count]  # Ensure we don't return more than expected


def save_sentences_to_md(
    sentences: List[str],
    output_path: str,
    title: str = "Original Sentences",
    metadata: dict = None
) -> None:
    """
    Save sentences to a markdown file with formatting.

    Args:
        sentences: List of sentences to save
        output_path: Path to the output markdown file
        title: Title for the markdown document
        metadata: Optional metadata dictionary

    Raises:
        IOError: If file cannot be written
    """
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            # Write header
            f.write(f"# {title}\n\n")
            f.write(f"**Generated on**: {timestamp}\n")
            f.write(f"**Number of sentences**: {len(sentences)}\n")

            # Write optional metadata
            if metadata:
                for key, value in metadata.items():
                    f.write(f"**{key}**: {value}\n")

            f.write("\n---\n\n")
            f.write("## Sentences\n\n")

            # Write sentences
            for i, sentence in enumerate(sentences, 1):
                f.write(f"{i}. {sentence}\n\n")

        print(f"✓ Sentences saved to: {output_path}")

    except IOError as e:
        raise IOError(f"Failed to write to {output_path}: {str(e)}")


def read_sentences_from_md(file_path: str) -> List[str]:
    """
    Read sentences from a markdown file.

    Args:
        file_path: Path to the markdown file

    Returns:
        List of sentences (without numbers)

    Raises:
        FileNotFoundError: If file doesn't exist
        IOError: If file cannot be read
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    sentences = []

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Find the "## Sentences" section
        if "## Sentences" in content:
            sentences_section = content.split("## Sentences")[1]
        else:
            # Fallback: try to parse the whole content
            sentences_section = content

        # Parse numbered lines
        lines = sentences_section.strip().split('\n')
        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Look for numbered lines (1., 2., etc.)
            if line and line[0].isdigit() and '.' in line:
                # Extract sentence after the number
                parts = line.split('.', 1)
                if len(parts) > 1:
                    sentence = parts[1].strip()
                    if sentence:
                        sentences.append(sentence)

        return sentences

    except IOError as e:
        raise IOError(f"Failed to read from {file_path}: {str(e)}")
