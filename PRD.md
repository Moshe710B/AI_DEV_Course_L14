# Product Requirements Document (PRD)
## Turing Translation Machine - Multi-Agent Translation System with Vector Distance Analysis

### Document Information
- **Project Name**: Turing Translation Machine
- **Version**: 1.0
- **Date**: 2025-10-27
- **Status**: Draft

---

## 1. Executive Summary

The Turing Translation Machine is a multi-agent Python application that demonstrates translation quality degradation through sequential language translations. The system translates text through a chain of three languages (English → French → Hebrew → English) and measures the semantic distance between the original and final output using vector embeddings.

---

## 2. Project Objectives

### Primary Goals
- Create an interactive multi-agent system demonstrating translation chain effects
- Measure semantic drift through vector distance calculations
- Provide visual comparison of input vs output text similarity
- Demonstrate practical application of embeddings and agent orchestration

### Success Metrics
- Successfully complete translation chain for any given number of sentences
- Accurately calculate vector distances between original and translated text
- Present clear visual representation of semantic differences
- User-friendly interactive workflow with approval gates

---

## 3. System Architecture

### 3.1 Agent Structure
The system consists of three autonomous translation agents:

1. **Agent 1: English to French Translator**
   - Input: English sentences
   - Output: French translations
   - Storage: `french_translation.md`

2. **Agent 2: French to Hebrew Translator**
   - Input: French translations
   - Output: Hebrew translations
   - Storage: `hebrew_translation.md`

3. **Agent 3: Hebrew to English Translator**
   - Input: Hebrew translations
   - Output: English translations
   - Storage: `english_retranslation.md`

### 3.2 Data Flow
```
User Selects LLM Provider (OpenAI or Anthropic)
    ↓
System Loads API Key from api_keys.txt
    ↓
User Input (sentence count)
    ↓
Generate Random English Sentences → original_sentences.md
    ↓
[User Approval Gate]
    ↓
Agent 1: EN → FR → french_translation.md
    ↓
[User Approval Gate]
    ↓
Agent 2: FR → HE → hebrew_translation.md
    ↓
[User Approval Gate]
    ↓
Agent 3: HE → EN → english_retranslation.md
    ↓
[User Approval Gate for Visualization]
    ↓
Vector Distance Analysis & Visualization
```

---

## 4. Functional Requirements

### 4.1 LLM Provider Selection
**FR-1.1**: At startup, the system SHALL prompt the user to select an LLM provider (OpenAI or Anthropic)

**FR-1.2**: The system SHALL read API keys from a file named `api_keys.txt` located in the project root directory

**FR-1.3**: The `api_keys.txt` file SHALL contain API keys in the following format:
```
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
```

**FR-1.4**: The system SHALL validate that the selected provider's API key exists in the file

**FR-1.5**: The system SHALL display a helpful error message if the API key file is missing or the key is not found

**FR-1.6**: The system SHALL use the selected LLM provider for all translation and embedding operations

### 4.2 Sentence Generation Module
**FR-2.1**: The system SHALL prompt the user to enter the number of sentences to generate

**FR-2.2**: The system SHALL generate random English sentences containing approximately 20 words each

**FR-2.3**: The system SHALL store generated sentences in `original_sentences.md`

**FR-2.4**: Generated sentences SHOULD be grammatically correct and coherent

**FR-2.5**: The system SHALL support generation of 1 to 100 sentences

### 4.3 Translation Agents
**FR-3.1**: Each agent SHALL operate independently and be stored in separate Python files

**FR-3.2**: Each agent SHALL read input from the previous stage's output file

**FR-3.3**: Each agent SHALL write output to its designated .md file

**FR-3.4**: Agents SHALL preserve sentence boundaries and numbering

**FR-3.5**: Agents SHALL use the LLM provider selected by the user at startup

**FR-3.6**: Agents SHALL handle errors gracefully (API failures, rate limits, etc.)

### 4.4 User Approval Gates
**FR-4.1**: The system SHALL pause and request user approval before each translation stage

**FR-4.2**: The system SHALL display a clear prompt indicating the next action

**FR-4.3**: The system SHALL accept user input to proceed or cancel

**FR-4.4**: User SHALL be able to review intermediate translation files before proceeding

### 4.5 Vector Distance Analysis
**FR-5.1**: The system SHALL generate embeddings for original English sentences

**FR-5.2**: The system SHALL generate embeddings for retranslated English sentences

**FR-5.3**: The system SHALL calculate cosine distance/similarity between sentence pairs

**FR-5.4**: The system SHALL calculate overall corpus-level distance metrics

**FR-5.5**: The system SHALL use the embedding model matching the selected LLM provider

### 4.6 Visualization Module
**FR-6.1**: The system SHALL prompt user for visualization approval after translation completion

**FR-6.2**: The system SHALL display side-by-side comparison of original vs retranslated sentences

**FR-6.3**: The system SHALL visualize vector distances using appropriate charts:
   - Sentence-by-sentence distance bar chart
   - Overall similarity score
   - Optional: 2D projection of embeddings (t-SNE or PCA)

**FR-6.4**: Visualization SHALL use color coding to indicate similarity levels:
   - Green: High similarity (distance < 0.2)
   - Yellow: Medium similarity (0.2 ≤ distance < 0.5)
   - Red: Low similarity (distance ≥ 0.5)

**FR-6.5**: The system SHALL save visualization as an image file (PNG/PDF)

---

## 5. Technical Requirements

### 5.1 Technology Stack
- **Language**: Python 3.9+
- **LLM API**: OpenAI API, Anthropic Claude API, or similar
- **Embedding Model**: OpenAI embeddings or sentence-transformers
- **Visualization**: matplotlib, seaborn, or plotly
- **Vector Operations**: numpy, scipy
- **File I/O**: Standard Python libraries

### 5.2 Project Structure
```
L14 - Agents 3 - Turing Translation Machine/
├── PRD.md
├── Tasks.md
├── README.md
├── requirements.txt
├── api_keys.txt                     # API keys file (user-created, gitignored)
├── api_keys.txt.example             # Example template for API keys
├── .gitignore                       # Ignore api_keys.txt
├── main.py                          # Main orchestrator
├── agents/
│   ├── __init__.py
│   ├── agent_en_to_fr.py           # Agent 1
│   ├── agent_fr_to_he.py           # Agent 2
│   └── agent_he_to_en.py           # Agent 3
├── utils/
│   ├── __init__.py
│   ├── api_config.py               # API key loader and provider manager
│   ├── sentence_generator.py       # Random sentence generation
│   ├── vector_analyzer.py          # Embedding & distance calculation
│   └── visualizer.py               # Visualization module
├── outputs/
│   ├── original_sentences.md
│   ├── french_translation.md
│   ├── hebrew_translation.md
│   ├── english_retranslation.md
│   └── distance_visualization.png
└── config/
    └── config.yaml                  # Model configs (no API keys)
```

### 5.3 Dependencies
- `openai` - OpenAI API client
- `anthropic` - Anthropic API client
- `numpy` - Numerical operations
- `scipy` - Distance calculations
- `matplotlib` / `seaborn` - Visualization
- `sentence-transformers` - Optional local embeddings
- `pyyaml` - Configuration management

### 5.4 Performance Requirements
**TR-4.1**: Each translation SHALL complete within 30 seconds per sentence (average)

**TR-4.2**: Vector distance calculation SHALL complete within 10 seconds for 100 sentences

**TR-4.3**: The system SHALL handle up to 100 sentences without performance degradation

---

## 6. Non-Functional Requirements

### 6.1 Usability
- Clear console output with progress indicators
- Intuitive prompts for user interaction
- Helpful error messages with recovery suggestions
- Documentation for setup and usage

### 6.2 Reliability
- Graceful handling of API failures with retry logic
- Validation of input/output at each stage
- Preservation of intermediate results (files not overwritten on error)

### 6.3 Maintainability
- Modular code structure with clear separation of concerns
- Well-documented code with docstrings
- Configuration externalized from code
- Logging for debugging and audit trails

### 6.4 Security
- API keys stored in `api_keys.txt` file (gitignored, never committed to repository)
- No hardcoded credentials in source code
- Input validation to prevent injection attacks
- Clear documentation for users to create their own `api_keys.txt` file

---

## 7. User Interface/Experience

### 7.1 Console Interaction Flow
```
=== Turing Translation Machine ===

Step 0: LLM Provider Selection
Please select your LLM provider:
1. OpenAI
2. Anthropic

Enter your choice (1 or 2): 1

✓ OpenAI selected. Loading API key from api_keys.txt...
✓ API key loaded successfully.

---

Step 1: Generate Random Sentences
How many sentences would you like to generate? (1-100): 5

Generating 5 random English sentences...
✓ Sentences generated and saved to outputs/original_sentences.md

Preview:
1. The quick brown fox jumps over the lazy dog...
2. In the heart of the city, people gather...
[...]

Press ENTER to proceed to French translation, or 'q' to quit:

---

Step 2: Translate English to French
Agent 1 is translating to French...
✓ Translation complete: outputs/french_translation.md

Preview:
1. Le renard brun rapide saute par-dessus...
[...]

Press ENTER to proceed to Hebrew translation, or 'q' to quit:

---

Step 3: Translate French to Hebrew
Agent 2 is translating to Hebrew...
✓ Translation complete: outputs/hebrew_translation.md

Preview:
1. השועל החום המהיר קופץ מעל...
[...]

Press ENTER to proceed to English retranslation, or 'q' to quit:

---

Step 4: Translate Hebrew to English
Agent 3 is translating back to English...
✓ Translation complete: outputs/english_retranslation.md

Preview:
1. The fast brown fox leaps above the sleepy canine...
[...]

---

Analysis: Calculating vector distances...
✓ Analysis complete!

Overall Similarity Score: 0.78 (Good)
Average Distance: 0.22

Would you like to see a visual comparison? (y/n): y

Generating visualization...
✓ Visualization saved to outputs/distance_visualization.png

=== Process Complete ===
```

---

## 8. File Format Specifications

### 8.1 Sentence Files (.md)
All translation files SHALL follow this format:

```markdown
# [Stage Name]
**Generated/Translated on**: [Timestamp]
**Number of sentences**: [Count]

---

## Sentences

1. [Sentence 1]

2. [Sentence 2]

3. [Sentence 3]

[...]
```

### 8.2 API Keys File (api_keys.txt)
This file SHALL be created by the user and SHALL NOT be committed to version control.

```
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxx
```

Format requirements:
- One key per line
- Format: `PROVIDER_API_KEY=value`
- No quotes around values
- No spaces around the `=` sign
- Empty lines and lines starting with `#` are ignored

### 8.3 API Keys Example File (api_keys.txt.example)
Template file provided in repository:

```
# Turing Translation Machine - API Keys Configuration
# Copy this file to 'api_keys.txt' and add your actual API keys
# IMPORTANT: Never commit api_keys.txt to version control!

OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

### 8.4 Configuration File (config.yaml)
```yaml
models:
  openai:
    chat_model: "gpt-4"
    embedding_model: "text-embedding-3-small"
  anthropic:
    chat_model: "claude-3-5-sonnet-20241022"
    # Note: Anthropic doesn't provide embeddings, use sentence-transformers or OpenAI

settings:
  max_sentences: 100
  words_per_sentence: 20
  word_variance: 5  # +/- variance
  temperature: 0.7

paths:
  output_dir: "outputs"
  api_keys_file: "api_keys.txt"

visualization:
  format: "png"
  dpi: 300
  figure_size: [12, 8]
```

---

## 9. Success Criteria

### 9.1 Acceptance Criteria
- [ ] System prompts user to select LLM provider (OpenAI or Anthropic)
- [ ] System successfully loads API key from api_keys.txt
- [ ] System displays helpful error if api_keys.txt is missing or key not found
- [ ] System successfully generates random English sentences
- [ ] All three agents complete translations using selected LLM provider
- [ ] User approval gates function correctly
- [ ] All output files are created with correct formatting
- [ ] Vector distance calculation produces meaningful metrics
- [ ] Visualization clearly shows semantic differences
- [ ] System handles edge cases (1 sentence, 100 sentences)
- [ ] Error handling prevents data loss

### 9.2 Test Scenarios
1. **Happy Path - OpenAI**: Select OpenAI, generate 10 sentences, complete full translation chain, view visualization
2. **Happy Path - Anthropic**: Select Anthropic, generate 10 sentences, complete full translation chain, view visualization
3. **Edge Case - Minimum**: Single sentence translation
4. **Edge Case - Maximum**: 100 sentences translation
5. **User Cancellation**: Cancel at each approval gate
6. **API Failure**: Simulate API timeout/error and verify recovery
7. **Invalid Input**: Non-numeric input, negative numbers, zero
8. **Missing API Key File**: Run without api_keys.txt and verify error message
9. **Invalid API Key**: Use invalid key and verify error handling
10. **Provider Switch**: Test switching between OpenAI and Anthropic providers

---

## 10. Future Enhancements (Out of Scope for V1)

- Support for additional language chains
- Parallel translation comparison (multiple paths)
- Export results to JSON/CSV
- Web interface
- Real-time translation streaming
- Support for custom sentence input
- Detailed linguistic analysis (grammar, semantic categories)
- Interactive visualization (hover details, zooming)
- Historical comparison across multiple runs
- Support for other embedding models

---

## 11. Risks and Mitigations

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| API rate limits | High | Medium | Implement retry logic with exponential backoff |
| Translation quality varies | Medium | High | Use high-quality models (GPT-4, Claude 3) |
| High API costs | Medium | Medium | Add cost estimation before execution |
| Hebrew encoding issues | High | Low | Ensure UTF-8 encoding throughout |
| Large dataset performance | Low | Low | Implement batch processing for >50 sentences |

---

## 12. Timeline Estimate

| Phase | Duration | Tasks |
|-------|----------|-------|
| Setup & Configuration | 1 day | Project structure, dependencies, config |
| Core Agent Development | 2 days | Implement 3 translation agents |
| Sentence Generation | 0.5 day | Random sentence generator |
| Orchestration & Flow Control | 1 day | Main loop, user approval gates |
| Vector Analysis | 1 day | Embeddings, distance calculations |
| Visualization | 1 day | Charts, visual comparison |
| Testing & Debugging | 1.5 days | Edge cases, error handling |
| Documentation | 0.5 day | README, code comments |
| **Total** | **8.5 days** | |

---

## 13. Glossary

- **Vector Distance**: Mathematical measure of similarity between two text embeddings (typically cosine distance)
- **Embedding**: Numerical vector representation of text that captures semantic meaning
- **Agent**: Autonomous software component that performs a specific translation task
- **Semantic Drift**: Gradual change in meaning through successive translations
- **Approval Gate**: User interaction point requiring explicit confirmation to proceed

---

## 14. Appendix

### A. Sample Output Files
See Section 8.1 for file format specifications

### B. API References
- OpenAI API: https://platform.openai.com/docs
- Sentence-Transformers: https://www.sbert.net/
- Anthropic API: https://docs.anthropic.com/

### C. Mathematical Formulas

**Cosine Similarity**:
```
similarity = (A · B) / (||A|| × ||B||)
```

**Cosine Distance**:
```
distance = 1 - similarity
```

Where A and B are embedding vectors.

---

**Document End**
