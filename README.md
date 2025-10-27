# Turing Translation Machine

A multi-agent Python application that demonstrates translation quality degradation through sequential language translations and measures semantic drift using vector embeddings.

## Screenshots

### Starting the Application
![Starting Up and Choosing Model](1%20-%20Starting%20Up%20the%20app%20and%20choosing%20the%20model.jpg)

### Translation in Progress
![Agent 3 Finished and Vectorizing](2%20-%20Agent%203%20finished%20and%20starting%20to%20Vectorize%20the%20data.jpg)

### Final Results
![Translation Results](3%20-%20The%20results%20of%20the%2010%20sentences%20translation.jpg)

### Vector Distance Visualization
![Distance Visualization](outputs/distance_visualization.png)

## Overview

The Turing Translation Machine translates text through a chain of three languages:
- **English → French** (Agent 1)
- **French → Hebrew** (Agent 2)
- **Hebrew → English** (Agent 3)

After completing the translation chain, the system calculates vector distances between the original and retranslated English text to measure how much meaning was lost in the process.

## Features

- **Multi-Agent Architecture**: Three independent translation agents working sequentially
- **LLM Provider Choice**: Support for both OpenAI (GPT-4) and Anthropic (Claude)
- **Interactive Workflow**: User approval gates between each translation stage
- **Vector Analysis**: Cosine distance calculation between original and retranslated text
- **Rich Visualization**: Comprehensive charts showing semantic similarity metrics
- **Side-by-Side Comparison**: Detailed text comparison with similarity scores

## Requirements

- Python 3.9 or higher
- API key for OpenAI and/or Anthropic
- ~50-500 MB disk space (depending on sentence count)

## Installation

### 1. Clone or Download

Download this project to your local machine.

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

1. Copy the example file:
   ```bash
   # Windows
   copy api_keys.txt.example api_keys.txt

   # macOS/Linux
   cp api_keys.txt.example api_keys.txt
   ```

2. Edit `api_keys.txt` and add your actual API keys:
   ```
   OPENAI_API_KEY=sk-proj-your_actual_key_here
   ANTHROPIC_API_KEY=sk-ant-your_actual_key_here
   ```

   **Important**: You only need the API key for the provider you plan to use.

### Getting API Keys

- **OpenAI**: Get your API key at https://platform.openai.com/api-keys
- **Anthropic**: Get your API key at https://console.anthropic.com/settings/keys

## Usage

### Basic Usage

1. Run the application:
   ```bash
   python main.py
   ```

2. Follow the interactive prompts:
   - Select your LLM provider (OpenAI or Anthropic)
   - Enter the number of sentences to generate (1-100)
   - Review and approve each translation stage
   - View the vector distance analysis results
   - Optionally generate visualizations

### Example Session

```
=== TURING TRANSLATION MACHINE ===

STEP 0: LLM Provider Selection
Please select your LLM provider:
  1. OpenAI (GPT-4)
  2. Anthropic (Claude)

Enter your choice (1 or 2): 1

✓ OpenAI selected. Loading API key from api_keys.txt...
✓ API key loaded successfully.
✓ OpenAI client initialized.

STEP 1: Generate Random Sentences
How many sentences would you like to generate? (1-100): 5

Generating 5 random English sentences...
✓ Sentences saved to: outputs/original_sentences.md

Preview:
1. The ancient library contained thousands of manuscripts...
2. Scientists discovered a new species of butterfly...
[...]

Press ENTER to proceed to French translation, or 'q' to quit:

[... continues through all translation stages ...]

Overall Similarity Score: 0.78 (Good)
Average Distance: 0.22

Would you like to see a visual comparison? (y/n): y

✓ Visualization saved to: outputs/distance_visualization.png
```

## Output Files

All output files are saved in the `outputs/` directory:

- `original_sentences.md` - Original English sentences
- `french_translation.md` - French translations
- `hebrew_translation.md` - Hebrew translations
- `english_retranslation.md` - Retranslated English sentences
- `distance_visualization.png` - Visual analysis chart
- `sentence_comparison.txt` - Side-by-side text comparison

## Project Structure

```
L14 - Agents 3 - Turing Translation Machine/
├── main.py                      # Main orchestrator
├── requirements.txt             # Python dependencies
├── api_keys.txt                 # Your API keys (gitignored)
├── api_keys.txt.example         # API keys template
├── .gitignore                   # Git ignore file
├── README.md                    # This file
├── PRD.md                       # Product Requirements Document
├── Tasks.md                     # Implementation task list
├── agents/
│   ├── agent_en_to_fr.py       # English → French agent
│   ├── agent_fr_to_he.py       # French → Hebrew agent
│   └── agent_he_to_en.py       # Hebrew → English agent
├── utils/
│   ├── api_config.py           # API configuration
│   ├── sentence_generator.py   # Sentence generation
│   ├── vector_analyzer.py      # Vector distance analysis
│   └── visualizer.py           # Visualization creation
├── config/
│   └── config.yaml             # Application configuration
└── outputs/                    # Generated output files
```

## Configuration

You can customize settings in `config/config.yaml`:

```yaml
models:
  openai:
    chat_model: "gpt-4"
    embedding_model: "text-embedding-3-small"
  anthropic:
    chat_model: "claude-3-5-sonnet-20241022"

settings:
  max_sentences: 100
  words_per_sentence: 20
  temperature: 0.7
  max_retries: 3

visualization:
  dpi: 300
  colors:
    high_similarity: "#4CAF50"    # Green
    medium_similarity: "#FFC107"   # Yellow
    low_similarity: "#F44336"      # Red
```

## Understanding the Results

### Similarity Metrics

- **Overall Score**: Average similarity (0-1, where 1 is perfect)
- **Average Distance**: Mean cosine distance across all sentences
- **Similarity Categories**:
  - **High (≥0.8)**: Meaning well preserved
  - **Medium (0.5-0.8)**: Some semantic drift
  - **Low (<0.5)**: Significant meaning change

### Interpretation

- Scores above 0.8: Excellent translation chain preservation
- Scores 0.6-0.8: Good overall quality with minor drift
- Scores 0.4-0.6: Moderate semantic changes
- Scores below 0.4: Significant translation degradation

## Troubleshooting

### "API keys file not found"

**Solution**: Create `api_keys.txt` by copying `api_keys.txt.example` and adding your keys.

### "Invalid API key"

**Solution**: Ensure you've replaced the placeholder text with your actual API key.

### "Module not found" errors

**Solution**: Install dependencies with `pip install -r requirements.txt`

### Hebrew text not displaying correctly

**Solution**: Ensure your terminal/console supports UTF-8 encoding. The markdown files will display correctly when opened in a text editor.

### Rate limit errors

**Solution**: The system includes retry logic. If you hit rate limits frequently:
- Reduce the number of sentences
- Increase `retry_delay` in `config.yaml`
- Use a lower-tier model temporarily

### High API costs

**Approximate costs per run** (varies by provider and model):
- 10 sentences: $0.10-0.30
- 50 sentences: $0.50-1.50
- 100 sentences: $1.00-3.00

**Tip**: Start with a small number of sentences (5-10) to test the system.

## Embeddings for Anthropic

Anthropic doesn't provide embedding APIs. When using Anthropic:
- The system automatically uses `sentence-transformers` for embeddings
- This runs locally and doesn't incur additional API costs
- First run will download the model (~80MB)

## Technical Details

### Vector Distance Calculation

The system uses **cosine distance** to measure semantic similarity:

```
distance = 1 - (A · B) / (||A|| × ||B||)
```

Where A and B are embedding vectors of the original and retranslated sentences.

- Distance of 0 = Identical meaning
- Distance of 2 = Completely opposite meaning

### Translation Chain

Each agent operates independently:
1. Reads input from previous stage's markdown file
2. Translates each sentence using the selected LLM
3. Saves output to its own markdown file
4. Uses temperature 0.3 for consistent translations

## Contributing

Contributions are welcome! Areas for improvement:
- Additional language chains
- More visualization options
- Batch processing optimization
- Cost estimation feature
- Web interface

## License

This project is provided as-is for educational purposes.

## Acknowledgments

Built as part of AI Development Course - Lesson 14: Multi-Agent Systems

---

**Need help?** Check the [PRD.md](PRD.md) for detailed requirements or [Tasks.md](Tasks.md) for implementation details.
