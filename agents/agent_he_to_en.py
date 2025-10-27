"""
Hebrew to English Translation Agent

Agent 3: Translates Hebrew sentences to English.
"""

import time
from typing import List, Any
from datetime import datetime
from utils.api_config import APIProvider
from utils.sentence_generator import read_sentences_from_md


class HebrewToEnglishAgent:
    """
    Agent that translates Hebrew sentences to English.
    """

    def __init__(self, client: Any, provider: APIProvider, config: dict):
        """
        Initialize the Hebrew to English translation agent.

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
        Translate sentences from Hebrew to English.

        Args:
            input_file: Path to input markdown file with Hebrew sentences
            output_file: Path to output markdown file for English translations

        Returns:
            List of translated English sentences

        Raises:
            Exception: If translation fails
        """
        print("\n" + "=" * 60)
        print("AGENT 3: Hebrew → English Translation")
        print("=" * 60)

        # Read Hebrew sentences
        print(f"Reading sentences from: {input_file}")
        hebrew_sentences = read_sentences_from_md(input_file)
        print(f"✓ Loaded {len(hebrew_sentences)} sentences")

        # Translate each sentence
        english_sentences = []
        total = len(hebrew_sentences)

        print(f"\nTranslating {total} sentences to English...")

        for i, sentence in enumerate(hebrew_sentences, 1):
            print(f"  [{i}/{total}] Translating...", end='\r')

            english = self._translate_sentence(sentence)
            english_sentences.append(english)

            # Small delay to avoid rate limits
            if i < total:
                time.sleep(0.5)

        print(f"  [{total}/{total}] Translation complete!     ")

        # Save to markdown
        self._save_translation(english_sentences, output_file)

        return english_sentences

    def _translate_sentence(self, sentence: str) -> str:
        """
        Translate a single sentence from Hebrew to English.

        Args:
            sentence: Hebrew sentence to translate

        Returns:
            Translated English sentence

        Raises:
            Exception: If translation fails after retries
        """
        prompt = f"""Translate the following Hebrew sentence to English.

Requirements:
- Provide an accurate, natural-sounding translation
- Maintain the meaning and tone of the original
- Use proper English grammar and spelling
- Output ONLY the translated sentence, nothing else

Hebrew sentence: {sentence}

English translation:"""

        for attempt in range(self.max_retries):
            try:
                if self.provider == APIProvider.OPENAI:
                    model = self.config['models']['openai']['chat_model']
                    # GPT-5 and some models don't support custom temperature
                    api_params = {
                        "model": model,
                        "messages": [
                            {"role": "system", "content": "You are a professional translator specializing in Hebrew to English translation."},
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
                f.write("# English Retranslation (from Hebrew)\n\n")
                f.write(f"**Translated on**: {timestamp}\n")
                f.write(f"**Number of sentences**: {len(sentences)}\n")
                f.write(f"**Translation Agent**: Hebrew → English\n\n")
                f.write("---\n\n")
                f.write("## Sentences\n\n")

                for i, sentence in enumerate(sentences, 1):
                    f.write(f"{i}. {sentence}\n\n")

            print(f"\n✓ Translation saved to: {output_path}")

        except IOError as e:
            raise IOError(f"Failed to write to {output_path}: {str(e)}")
