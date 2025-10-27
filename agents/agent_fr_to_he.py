"""
French to Hebrew Translation Agent

Agent 2: Translates French sentences to Hebrew.
"""

import time
from typing import List, Any
from datetime import datetime
from utils.api_config import APIProvider
from utils.sentence_generator import read_sentences_from_md


class FrenchToHebrewAgent:
    """
    Agent that translates French sentences to Hebrew.
    """

    def __init__(self, client: Any, provider: APIProvider, config: dict):
        """
        Initialize the French to Hebrew translation agent.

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
        Translate sentences from French to Hebrew.

        Args:
            input_file: Path to input markdown file with French sentences
            output_file: Path to output markdown file for Hebrew translations

        Returns:
            List of translated Hebrew sentences

        Raises:
            Exception: If translation fails
        """
        print("\n" + "=" * 60)
        print("AGENT 2: French → Hebrew Translation")
        print("=" * 60)

        # Read French sentences
        print(f"Reading sentences from: {input_file}")
        french_sentences = read_sentences_from_md(input_file)
        print(f"✓ Loaded {len(french_sentences)} sentences")

        # Translate each sentence
        hebrew_sentences = []
        total = len(french_sentences)

        print(f"\nTranslating {total} sentences to Hebrew...")

        for i, sentence in enumerate(french_sentences, 1):
            print(f"  [{i}/{total}] Translating...", end='\r')

            hebrew = self._translate_sentence(sentence)
            hebrew_sentences.append(hebrew)

            # Small delay to avoid rate limits
            if i < total:
                time.sleep(0.5)

        print(f"  [{total}/{total}] Translation complete!     ")

        # Save to markdown
        self._save_translation(hebrew_sentences, output_file)

        return hebrew_sentences

    def _translate_sentence(self, sentence: str) -> str:
        """
        Translate a single sentence from French to Hebrew.

        Args:
            sentence: French sentence to translate

        Returns:
            Translated Hebrew sentence

        Raises:
            Exception: If translation fails after retries
        """
        prompt = f"""Translate the following French sentence to Hebrew.

Requirements:
- Provide an accurate, natural-sounding translation
- Maintain the meaning and tone of the original
- Use proper Hebrew grammar and spelling
- Output ONLY the translated sentence in Hebrew, nothing else

French sentence: {sentence}

Hebrew translation:"""

        for attempt in range(self.max_retries):
            try:
                if self.provider == APIProvider.OPENAI:
                    model = self.config['models']['openai']['chat_model']
                    # GPT-5 and some models don't support custom temperature
                    api_params = {
                        "model": model,
                        "messages": [
                            {"role": "system", "content": "You are a professional translator specializing in French to Hebrew translation."},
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
                f.write("# Hebrew Translation (from French)\n\n")
                f.write(f"**Translated on**: {timestamp}\n")
                f.write(f"**Number of sentences**: {len(sentences)}\n")
                f.write(f"**Translation Agent**: French → Hebrew\n\n")
                f.write("---\n\n")
                f.write("## Sentences\n\n")

                for i, sentence in enumerate(sentences, 1):
                    f.write(f"{i}. {sentence}\n\n")

            print(f"\n✓ Translation saved to: {output_path}")

        except IOError as e:
            raise IOError(f"Failed to write to {output_path}: {str(e)}")
