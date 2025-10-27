"""
English to French Translation Agent

Agent 1: Translates English sentences to French.
"""

import time
from typing import List, Any
from datetime import datetime
from utils.api_config import APIProvider
from utils.sentence_generator import read_sentences_from_md


class EnglishToFrenchAgent:
    """
    Agent that translates English sentences to French.
    """

    def __init__(self, client: Any, provider: APIProvider, config: dict):
        """
        Initialize the English to French translation agent.

        Args:
            client: LLM client (OpenAI or Anthropic)
            provider: The LLM provider being used
            config: Configuration dictionary
        """
        self.client = client
        self.provider = provider
        self.config = config
        self.max_retries = config['settings'].get('max_retries', 3)
        self.retry_delay = config['settings'].get('retry_delay', 2)

    def translate(self, input_file: str, output_file: str) -> List[str]:
        """
        Translate sentences from English to French.

        Args:
            input_file: Path to input markdown file with English sentences
            output_file: Path to output markdown file for French translations

        Returns:
            List of translated French sentences

        Raises:
            Exception: If translation fails
        """
        print("\n" + "=" * 60)
        print("AGENT 1: English → French Translation")
        print("=" * 60)

        # Read English sentences
        print(f"Reading sentences from: {input_file}")
        english_sentences = read_sentences_from_md(input_file)
        print(f"✓ Loaded {len(english_sentences)} sentences")

        # Translate each sentence
        french_sentences = []
        total = len(english_sentences)

        print(f"\nTranslating {total} sentences to French...")

        for i, sentence in enumerate(english_sentences, 1):
            print(f"  [{i}/{total}] Translating...", end='\r')

            french = self._translate_sentence(sentence)
            french_sentences.append(french)

            # Small delay to avoid rate limits
            if i < total:
                time.sleep(0.5)

        print(f"  [{total}/{total}] Translation complete!     ")

        # Save to markdown
        self._save_translation(french_sentences, output_file)

        return french_sentences

    def _translate_sentence(self, sentence: str) -> str:
        """
        Translate a single sentence from English to French.

        Args:
            sentence: English sentence to translate

        Returns:
            Translated French sentence

        Raises:
            Exception: If translation fails after retries
        """
        prompt = f"""Translate the following English sentence to French.

Requirements:
- Provide an accurate, natural-sounding translation
- Maintain the meaning and tone of the original
- Use proper French grammar and spelling
- Output ONLY the translated sentence, nothing else

English sentence: {sentence}

French translation:"""

        for attempt in range(self.max_retries):
            try:
                if self.provider == APIProvider.OPENAI:
                    model = self.config['models']['openai']['chat_model']
                    # GPT-5 and some models don't support custom temperature
                    api_params = {
                        "model": model,
                        "messages": [
                            {"role": "system", "content": "You are a professional translator specializing in English to French translation."},
                            {"role": "user", "content": prompt}
                        ]
                    }
                    # Only add temperature for models that support it
                    if 'gpt-5' not in model.lower():
                        api_params["temperature"] = 0.3

                    response = self.client.chat.completions.create(**api_params)
                    translation = response.choices[0].message.content.strip()

                elif self.provider == APIProvider.ANTHROPIC:
                    model = self.config['models']['anthropic']['chat_model']
                    response = self.client.messages.create(
                        model=model,
                        max_tokens=1024,
                        messages=[
                            {"role": "user", "content": prompt}
                        ],
                        temperature=0.3
                    )
                    translation = response.content[0].text.strip()

                else:
                    raise ValueError(f"Unsupported provider: {self.provider}")

                return translation

            except Exception as e:
                if attempt < self.max_retries - 1:
                    print(f"\n  Error (attempt {attempt + 1}/{self.max_retries}): {str(e)}")
                    print(f"  Retrying in {self.retry_delay} seconds...")
                    time.sleep(self.retry_delay)
                else:
                    raise Exception(f"Failed to translate sentence after {self.max_retries} attempts: {str(e)}")

        return ""

    def _save_translation(self, sentences: List[str], output_path: str) -> None:
        """
        Save translated sentences to markdown file.

        Args:
            sentences: List of translated sentences
            output_path: Path to output markdown file
        """
        import os

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write("# French Translation (from English)\n\n")
                f.write(f"**Translated on**: {timestamp}\n")
                f.write(f"**Number of sentences**: {len(sentences)}\n")
                f.write(f"**Translation Agent**: English → French\n\n")
                f.write("---\n\n")
                f.write("## Sentences\n\n")

                for i, sentence in enumerate(sentences, 1):
                    f.write(f"{i}. {sentence}\n\n")

            print(f"\n✓ Translation saved to: {output_path}")

        except IOError as e:
            raise IOError(f"Failed to write to {output_path}: {str(e)}")
