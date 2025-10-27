"""
Turing Translation Machine - Main Orchestrator

Multi-agent translation system that demonstrates translation quality degradation
through sequential language translations (English → French → Hebrew → English)
and measures semantic distance using vector embeddings.
"""

import os
import sys
from utils.api_config import (
    load_api_keys, load_config, get_provider_client,
    validate_provider_key, APIProvider
)
from utils.sentence_generator import generate_sentences, save_sentences_to_md, read_sentences_from_md
from utils.vector_analyzer import get_embeddings, calculate_similarity_metrics, format_metrics_display
from utils.visualizer import create_distance_visualization, create_side_by_side_comparison, create_preview
from agents.agent_en_to_fr import EnglishToFrenchAgent
from agents.agent_fr_to_he import FrenchToHebrewAgent
from agents.agent_he_to_en import HebrewToEnglishAgent


def print_banner():
    """Print application banner."""
    print("\n" + "=" * 70)
    print(" " * 15 + "TURING TRANSLATION MACHINE")
    print(" " * 10 + "Multi-Agent Translation & Vector Analysis")
    print("=" * 70 + "\n")


def prompt_llm_selection() -> APIProvider:
    """
    Prompt user to select an LLM provider.

    Returns:
        Selected APIProvider enum value

    Raises:
        KeyboardInterrupt: If user cancels
    """
    print("STEP 0: LLM Provider Selection")
    print("-" * 70)
    print("\nPlease select your LLM provider:")
    print("  1. OpenAI (GPT-4)")
    print("  2. Anthropic (Claude)")
    print()

    while True:
        try:
            choice = input("Enter your choice (1 or 2): ").strip()

            if choice == '1':
                return APIProvider.OPENAI
            elif choice == '2':
                return APIProvider.ANTHROPIC
            else:
                print("Invalid choice. Please enter 1 or 2.")

        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            sys.exit(0)


def prompt_sentence_count(max_sentences: int = 100) -> int:
    """
    Prompt user for number of sentences to generate.

    Args:
        max_sentences: Maximum allowed sentences

    Returns:
        Number of sentences

    Raises:
        KeyboardInterrupt: If user cancels
    """
    print(f"\nSTEP 1: Generate Random Sentences")
    print("-" * 70)

    while True:
        try:
            count_str = input(f"\nHow many sentences would you like to generate? (1-{max_sentences}): ").strip()

            if not count_str:
                print("Please enter a number.")
                continue

            count = int(count_str)

            if count < 1:
                print("Please enter at least 1.")
                continue
            elif count > max_sentences:
                print(f"Maximum allowed is {max_sentences}.")
                continue

            return count

        except ValueError:
            print("Invalid input. Please enter a number.")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            sys.exit(0)


def prompt_approval(step_name: str, preview_text: str = None) -> bool:
    """
    Prompt user for approval to proceed to next step.

    Args:
        step_name: Name of the next step
        preview_text: Optional preview text to display

    Returns:
        True if user approves, False if user quits

    Raises:
        KeyboardInterrupt: If user cancels
    """
    print("\n" + "-" * 70)

    if preview_text:
        print("\nPreview:")
        print(preview_text)

    print(f"\nPress ENTER to proceed to {step_name}, or 'q' to quit: ", end='')

    try:
        response = input().strip().lower()

        if response == 'q':
            print("\nOperation cancelled by user.")
            return False

        return True

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        return False


def prompt_visualization() -> bool:
    """
    Prompt user for visualization.

    Returns:
        True if user wants visualization, False otherwise
    """
    print("\n" + "-" * 70)
    print("\nWould you like to see a visual comparison? (y/n): ", end='')

    try:
        response = input().strip().lower()
        return response in ['y', 'yes']

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        return False


def main():
    """Main application workflow."""
    try:
        # Print banner
        print_banner()

        # Load configuration
        config = load_config()

        # Step 0: LLM Provider Selection
        provider = prompt_llm_selection()
        provider_name = "OpenAI" if provider == APIProvider.OPENAI else "Anthropic"

        print(f"\n✓ {provider_name} selected. Loading API key from api_keys.txt...")

        # Load and validate API keys
        try:
            api_keys = load_api_keys()
            api_key = validate_provider_key(provider, api_keys)
            print("✓ API key loaded successfully.")
        except (FileNotFoundError, ValueError) as e:
            print(f"\n✗ Error: {str(e)}")
            print("\nPlease ensure:")
            print("  1. Create 'api_keys.txt' by copying 'api_keys.txt.example'")
            print("  2. Add your actual API keys to 'api_keys.txt'")
            sys.exit(1)

        # Initialize client
        try:
            client = get_provider_client(provider, api_key, config)
            print(f"✓ {provider_name} client initialized.")
        except Exception as e:
            print(f"\n✗ Error initializing client: {str(e)}")
            sys.exit(1)

        # Define output paths
        outputs_dir = config['paths']['output_dir']
        original_file = os.path.join(outputs_dir, "original_sentences.md")
        french_file = os.path.join(outputs_dir, "french_translation.md")
        hebrew_file = os.path.join(outputs_dir, "hebrew_translation.md")
        english_retrans_file = os.path.join(outputs_dir, "english_retranslation.md")
        visualization_file = os.path.join(outputs_dir, "distance_visualization.png")
        comparison_file = os.path.join(outputs_dir, "sentence_comparison.txt")

        # Step 1: Generate Random Sentences
        num_sentences = prompt_sentence_count(config['settings']['max_sentences'])

        print(f"\nGenerating {num_sentences} random English sentences...")
        try:
            sentences = generate_sentences(
                num_sentences,
                client,
                provider,
                config,
                target_words=config['settings']['words_per_sentence']
            )

            save_sentences_to_md(
                sentences,
                original_file,
                title="Original Sentences",
                metadata={"Provider": provider_name, "Model": config['models'][provider.value]['chat_model']}
            )

            # Show preview
            preview = create_preview(sentences, max_lines=5)
            if not prompt_approval("French translation (Agent 1)", preview):
                sys.exit(0)

        except Exception as e:
            print(f"\n✗ Error generating sentences: {str(e)}")
            sys.exit(1)

        # Step 2: English to French Translation (Agent 1)
        print("\n" + "=" * 70)
        try:
            agent1 = EnglishToFrenchAgent(client, provider, config)
            french_sentences = agent1.translate(original_file, french_file)

            preview = create_preview(french_sentences, max_lines=3)
            if not prompt_approval("Hebrew translation (Agent 2)", preview):
                sys.exit(0)

        except Exception as e:
            print(f"\n✗ Error in French translation: {str(e)}")
            sys.exit(1)

        # Step 3: French to Hebrew Translation (Agent 2)
        print("\n" + "=" * 70)
        try:
            agent2 = FrenchToHebrewAgent(client, provider, config)
            hebrew_sentences = agent2.translate(french_file, hebrew_file)

            preview = create_preview(hebrew_sentences, max_lines=3)
            if not prompt_approval("English retranslation (Agent 3)", preview):
                sys.exit(0)

        except Exception as e:
            print(f"\n✗ Error in Hebrew translation: {str(e)}")
            sys.exit(1)

        # Step 4: Hebrew to English Translation (Agent 3)
        print("\n" + "=" * 70)
        try:
            agent3 = HebrewToEnglishAgent(client, provider, config)
            retranslated_sentences = agent3.translate(hebrew_file, english_retrans_file)

            preview = create_preview(retranslated_sentences, max_lines=3)
            if not prompt_approval("vector distance analysis", preview):
                sys.exit(0)

        except Exception as e:
            print(f"\n✗ Error in English retranslation: {str(e)}")
            sys.exit(1)

        # Step 5: Vector Distance Analysis
        print("\n" + "=" * 70)
        print("VECTOR DISTANCE ANALYSIS")
        print("=" * 70)

        try:
            print("\nGenerating embeddings for original sentences...")
            original_embeddings = get_embeddings(sentences, client, provider, config)
            print("✓ Original embeddings generated.")

            print("\nGenerating embeddings for retranslated sentences...")
            retranslated_embeddings = get_embeddings(retranslated_sentences, client, provider, config)
            print("✓ Retranslated embeddings generated.")

            print("\nCalculating similarity metrics...")
            metrics = calculate_similarity_metrics(
                original_embeddings,
                retranslated_embeddings,
                sentences,
                retranslated_sentences
            )
            print("✓ Analysis complete!")

            # Display metrics
            print(format_metrics_display(metrics))

        except Exception as e:
            print(f"\n✗ Error in vector analysis: {str(e)}")
            sys.exit(1)

        # Step 6: Visualization
        if prompt_visualization():
            print("\nGenerating visualization...")

            try:
                create_distance_visualization(metrics, visualization_file, config)

                # Also create text comparison
                comparison_text = create_side_by_side_comparison(
                    sentences,
                    retranslated_sentences,
                    metrics['per_sentence_distances'],
                    comparison_file,
                    max_display=min(10, num_sentences)
                )

                print("\n" + comparison_text)

            except Exception as e:
                print(f"\n✗ Error creating visualization: {str(e)}")

        # Final summary
        print("\n" + "=" * 70)
        print("PROCESS COMPLETE")
        print("=" * 70)
        print(f"\nAll output files saved in: {outputs_dir}/")
        print(f"  - Original sentences: {original_file}")
        print(f"  - French translation: {french_file}")
        print(f"  - Hebrew translation: {hebrew_file}")
        print(f"  - English retranslation: {english_retrans_file}")
        if os.path.exists(visualization_file):
            print(f"  - Visualization: {visualization_file}")
        if os.path.exists(comparison_file):
            print(f"  - Comparison: {comparison_file}")

        print("\nThank you for using the Turing Translation Machine!")
        print("=" * 70 + "\n")

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Unexpected error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
