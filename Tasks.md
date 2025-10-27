# Tasks - Turing Translation Machine

## Project Overview
Multi-agent translation system that translates text through English → French → Hebrew → English and measures semantic drift using vector embeddings.

---

## Phase 1: Project Setup & Configuration

### Task 1.1: Initialize Project Structure
- [ ] Create main project directory structure:
  - [ ] `agents/` directory with `__init__.py`
  - [ ] `utils/` directory with `__init__.py`
  - [ ] `config/` directory
  - [ ] `outputs/` directory
- [ ] Create placeholder files for all modules
- [ ] Verify directory structure matches PRD specification

**Estimated Time**: 30 minutes

---

### Task 1.2: Create Configuration Files
- [ ] Create `.gitignore` file with:
  - [ ] `api_keys.txt`
  - [ ] `outputs/*.md`
  - [ ] `outputs/*.png`
  - [ ] `__pycache__/`
  - [ ] `*.pyc`
  - [ ] `.env`
- [ ] Create `api_keys.txt.example` template file
- [ ] Create `config/config.yaml` with model configurations
- [ ] Add comments and documentation to config files

**Estimated Time**: 30 minutes

---

### Task 1.3: Setup Requirements and Dependencies
- [ ] Create `requirements.txt` with all necessary dependencies:
  - [ ] `openai>=1.0.0`
  - [ ] `anthropic>=0.7.0`
  - [ ] `numpy>=1.24.0`
  - [ ] `scipy>=1.10.0`
  - [ ] `matplotlib>=3.7.0`
  - [ ] `seaborn>=0.12.0`
  - [ ] `pyyaml>=6.0`
  - [ ] `sentence-transformers>=2.2.0` (optional)
- [ ] Create virtual environment setup instructions
- [ ] Test dependency installation

**Estimated Time**: 30 minutes

---

## Phase 2: Core Utilities Development

### Task 2.1: Create API Configuration Module
**File**: `utils/api_config.py`

- [ ] Implement `load_api_keys()` function to read from `api_keys.txt`
  - [ ] Parse file format (KEY=value)
  - [ ] Handle comments and empty lines
  - [ ] Return dictionary of API keys
- [ ] Implement `APIProvider` class or enum (OpenAI, Anthropic)
- [ ] Implement `get_provider_client()` function
  - [ ] Takes provider selection and API key
  - [ ] Returns initialized client (OpenAI or Anthropic)
- [ ] Add error handling:
  - [ ] File not found
  - [ ] Missing key for selected provider
  - [ ] Invalid key format
- [ ] Add comprehensive docstrings
- [ ] Write unit tests

**Estimated Time**: 2 hours

---

### Task 2.2: Create Configuration Loader
**File**: `utils/api_config.py` (extend)

- [ ] Implement `load_config()` function to read `config/config.yaml`
- [ ] Parse model configurations for both providers
- [ ] Load settings (max_sentences, temperature, etc.)
- [ ] Add validation for configuration values
- [ ] Handle missing config file gracefully
- [ ] Add docstrings

**Estimated Time**: 1 hour

---

### Task 2.3: Create Sentence Generator Module
**File**: `utils/sentence_generator.py`

- [ ] Implement `generate_sentences()` function:
  - [ ] Takes: number of sentences, LLM client, provider type
  - [ ] Uses LLM to generate coherent sentences (~20 words each)
  - [ ] Returns list of generated sentences
- [ ] Implement prompt engineering for sentence generation:
  - [ ] Request variety in topics
  - [ ] Ensure grammatical correctness
  - [ ] Control sentence length
- [ ] Add retry logic for API failures
- [ ] Implement `save_sentences_to_md()` function:
  - [ ] Format according to PRD specification
  - [ ] Include timestamp and metadata
  - [ ] Save to `outputs/original_sentences.md`
- [ ] Add comprehensive docstrings
- [ ] Handle encoding (UTF-8)

**Estimated Time**: 2.5 hours

---

### Task 2.4: Create Vector Analyzer Module
**File**: `utils/vector_analyzer.py`

- [ ] Implement `get_embeddings()` function:
  - [ ] Takes: list of sentences, provider, API client
  - [ ] Returns: numpy array of embeddings
  - [ ] Support OpenAI embeddings API
  - [ ] Support sentence-transformers for Anthropic (or OpenAI embeddings)
- [ ] Implement `calculate_cosine_distance()` function:
  - [ ] Takes: two embedding vectors
  - [ ] Returns: cosine distance (1 - cosine_similarity)
- [ ] Implement `calculate_similarity_metrics()` function:
  - [ ] Takes: original embeddings, retranslated embeddings
  - [ ] Returns: dict with metrics (per-sentence distances, average, overall score)
- [ ] Add batching support for large datasets
- [ ] Add comprehensive docstrings
- [ ] Handle API rate limits

**Estimated Time**: 3 hours

---

### Task 2.5: Create Visualizer Module
**File**: `utils/visualizer.py`

- [ ] Implement `create_distance_visualization()` function:
  - [ ] Takes: original sentences, retranslated sentences, distance metrics
  - [ ] Creates bar chart of sentence-by-sentence distances
  - [ ] Color-codes bars (green/yellow/red based on similarity)
  - [ ] Adds overall similarity score annotation
- [ ] Implement `create_side_by_side_comparison()` function:
  - [ ] Display original vs retranslated sentences
  - [ ] Show distance for each pair
- [ ] Optional: Implement `create_embedding_projection()` for t-SNE/PCA
- [ ] Configure matplotlib/seaborn styling
- [ ] Save visualization to `outputs/distance_visualization.png`
- [ ] Add high-resolution export (300 DPI)
- [ ] Add comprehensive docstrings

**Estimated Time**: 3 hours

---

## Phase 3: Translation Agents Development

### Task 3.1: Create Agent Base Structure
**File**: `agents/__init__.py`

- [ ] Define `BaseTranslationAgent` class (optional, for code reuse):
  - [ ] `__init__(client, provider)`
  - [ ] `translate(text, source_lang, target_lang)`
  - [ ] `save_translation(sentences, output_file)`
  - [ ] Error handling and retry logic
- [ ] Add common utilities for all agents
- [ ] Add docstrings

**Estimated Time**: 1.5 hours

---

### Task 3.2: Create English to French Agent
**File**: `agents/agent_en_to_fr.py`

- [ ] Implement `EnglishToFrenchAgent` class:
  - [ ] Read from `outputs/original_sentences.md`
  - [ ] Parse sentences (handle numbering)
  - [ ] Translate each sentence using LLM
  - [ ] Preserve sentence numbering
  - [ ] Write to `outputs/french_translation.md`
- [ ] Create prompt for high-quality translation
- [ ] Add progress indicators (e.g., "Translating 3/10...")
- [ ] Handle API errors gracefully
- [ ] Add retry logic with exponential backoff
- [ ] Add comprehensive docstrings
- [ ] Ensure UTF-8 encoding

**Estimated Time**: 2 hours

---

### Task 3.3: Create French to Hebrew Agent
**File**: `agents/agent_fr_to_he.py`

- [ ] Implement `FrenchToHebrewAgent` class:
  - [ ] Read from `outputs/french_translation.md`
  - [ ] Parse French sentences
  - [ ] Translate to Hebrew using LLM
  - [ ] Preserve sentence numbering
  - [ ] Write to `outputs/hebrew_translation.md`
- [ ] Create prompt for high-quality translation
- [ ] Handle Hebrew right-to-left text properly
- [ ] Add progress indicators
- [ ] Handle API errors gracefully
- [ ] Add retry logic
- [ ] Add comprehensive docstrings
- [ ] Ensure UTF-8 encoding (critical for Hebrew)

**Estimated Time**: 2 hours

---

### Task 3.4: Create Hebrew to English Agent
**File**: `agents/agent_he_to_en.py`

- [ ] Implement `HebrewToEnglishAgent` class:
  - [ ] Read from `outputs/hebrew_translation.md`
  - [ ] Parse Hebrew sentences
  - [ ] Translate to English using LLM
  - [ ] Preserve sentence numbering
  - [ ] Write to `outputs/english_retranslation.md`
- [ ] Create prompt for high-quality translation
- [ ] Handle Hebrew right-to-left text properly
- [ ] Add progress indicators
- [ ] Handle API errors gracefully
- [ ] Add retry logic
- [ ] Add comprehensive docstrings
- [ ] Ensure UTF-8 encoding

**Estimated Time**: 2 hours

---

## Phase 4: Main Orchestrator Development

### Task 4.1: Create User Input Functions
**File**: `main.py`

- [ ] Implement `prompt_llm_selection()` function:
  - [ ] Display provider options (1. OpenAI, 2. Anthropic)
  - [ ] Validate user input (1 or 2)
  - [ ] Return selected provider
- [ ] Implement `prompt_sentence_count()` function:
  - [ ] Prompt for number of sentences (1-100)
  - [ ] Validate numeric input
  - [ ] Handle invalid input gracefully
- [ ] Implement `prompt_approval()` function:
  - [ ] Display next step information
  - [ ] Show preview of results
  - [ ] Accept ENTER to continue, 'q' to quit
  - [ ] Handle user cancellation
- [ ] Implement `prompt_visualization()` function:
  - [ ] Ask for visualization confirmation (y/n)
  - [ ] Validate input
- [ ] Add clear console output formatting

**Estimated Time**: 1.5 hours

---

### Task 4.2: Create Main Workflow
**File**: `main.py`

- [ ] Implement `main()` function with complete workflow:
  - [ ] **Step 0**: LLM Provider Selection
    - [ ] Call `prompt_llm_selection()`
    - [ ] Load API keys from file
    - [ ] Initialize API client
    - [ ] Display success or error message
  - [ ] **Step 1**: Sentence Generation
    - [ ] Call `prompt_sentence_count()`
    - [ ] Generate sentences using selected LLM
    - [ ] Save to markdown file
    - [ ] Display preview
    - [ ] Request user approval
  - [ ] **Step 2**: English to French Translation
    - [ ] Initialize Agent 1
    - [ ] Execute translation
    - [ ] Display preview
    - [ ] Request user approval
  - [ ] **Step 3**: French to Hebrew Translation
    - [ ] Initialize Agent 2
    - [ ] Execute translation
    - [ ] Display preview
    - [ ] Request user approval
  - [ ] **Step 4**: Hebrew to English Translation
    - [ ] Initialize Agent 3
    - [ ] Execute translation
    - [ ] Display preview
    - [ ] Request user approval
  - [ ] **Step 5**: Vector Distance Analysis
    - [ ] Load original and retranslated sentences
    - [ ] Generate embeddings
    - [ ] Calculate distances
    - [ ] Display metrics
  - [ ] **Step 6**: Visualization
    - [ ] Prompt user for visualization
    - [ ] Generate and save visualization
    - [ ] Display completion message
- [ ] Add error handling at each step
- [ ] Add logging for debugging
- [ ] Handle user cancellation gracefully

**Estimated Time**: 3 hours

---

### Task 4.3: Add CLI Formatting and User Experience
**File**: `main.py`

- [ ] Add banner/header for application
- [ ] Add section separators (---) between steps
- [ ] Add checkmarks (✓) for completed steps
- [ ] Add progress indicators during long operations
- [ ] Add color coding (optional, using colorama)
- [ ] Add clear error messages
- [ ] Add helpful hints (e.g., "Press ENTER to continue...")
- [ ] Test complete user flow

**Estimated Time**: 1.5 hours

---

## Phase 5: Testing and Quality Assurance

### Task 5.1: Unit Testing
- [ ] Write unit tests for `utils/api_config.py`:
  - [ ] Test API key loading (valid, missing file, missing key)
  - [ ] Test provider initialization
  - [ ] Test config loading
- [ ] Write unit tests for `utils/sentence_generator.py`:
  - [ ] Test sentence generation
  - [ ] Test markdown file creation
- [ ] Write unit tests for `utils/vector_analyzer.py`:
  - [ ] Test embedding generation
  - [ ] Test distance calculations
  - [ ] Test with mock data
- [ ] Write unit tests for translation agents:
  - [ ] Test file reading
  - [ ] Test sentence parsing
  - [ ] Test markdown output format
- [ ] Aim for >80% code coverage

**Estimated Time**: 4 hours

---

### Task 5.2: Integration Testing
- [ ] Test complete workflow with OpenAI:
  - [ ] 1 sentence
  - [ ] 10 sentences
  - [ ] 50 sentences
- [ ] Test complete workflow with Anthropic:
  - [ ] 1 sentence
  - [ ] 10 sentences
  - [ ] 50 sentences
- [ ] Test user cancellation at each approval gate
- [ ] Test missing API key file error handling
- [ ] Test invalid API key error handling
- [ ] Test API rate limit handling
- [ ] Test with invalid user inputs
- [ ] Verify all output files are created correctly
- [ ] Verify Hebrew text encoding

**Estimated Time**: 3 hours

---

### Task 5.3: Edge Case Testing
- [ ] Test with 1 sentence (minimum)
- [ ] Test with 100 sentences (maximum)
- [ ] Test with very long sentences (>50 words)
- [ ] Test with sentences containing special characters
- [ ] Test with sentences containing numbers and symbols
- [ ] Test network interruption scenarios
- [ ] Test disk space issues
- [ ] Test file permission errors

**Estimated Time**: 2 hours

---

## Phase 6: Documentation

### Task 6.1: Create README.md
- [ ] Add project overview and description
- [ ] Add features list
- [ ] Add requirements (Python version, API keys)
- [ ] Add installation instructions:
  - [ ] Clone repository
  - [ ] Create virtual environment
  - [ ] Install dependencies
  - [ ] Configure API keys
- [ ] Add usage instructions with examples
- [ ] Add screenshots of console output (optional)
- [ ] Add troubleshooting section
- [ ] Add FAQ section
- [ ] Add license information
- [ ] Add contributing guidelines

**Estimated Time**: 2 hours

---

### Task 6.2: Code Documentation
- [ ] Review all docstrings for completeness
- [ ] Add inline comments for complex logic
- [ ] Add type hints to all functions
- [ ] Generate API documentation (optional, using Sphinx)
- [ ] Add examples to docstrings

**Estimated Time**: 2 hours

---

### Task 6.3: Create Setup Guide
- [ ] Document how to obtain OpenAI API key
- [ ] Document how to obtain Anthropic API key
- [ ] Create step-by-step setup guide with screenshots
- [ ] Document common errors and solutions
- [ ] Create quick start guide

**Estimated Time**: 1 hour

---

## Phase 7: Final Polish and Deployment

### Task 7.1: Performance Optimization
- [ ] Profile code for bottlenecks
- [ ] Optimize embedding generation (batching)
- [ ] Optimize API calls (parallel requests if possible)
- [ ] Add caching for repeated operations
- [ ] Test performance with 100 sentences

**Estimated Time**: 2 hours

---

### Task 7.2: Security Review
- [ ] Ensure no API keys in code
- [ ] Verify `.gitignore` is working correctly
- [ ] Review input validation
- [ ] Check for injection vulnerabilities
- [ ] Verify file permissions
- [ ] Add security notes to documentation

**Estimated Time**: 1 hour

---

### Task 7.3: Final Testing and Bug Fixes
- [ ] Run complete test suite
- [ ] Test on fresh environment (clean install)
- [ ] Test on different operating systems (Windows, macOS, Linux)
- [ ] Fix any discovered bugs
- [ ] Create release checklist
- [ ] Tag version 1.0

**Estimated Time**: 2 hours

---

## Project Timeline Summary

| Phase | Estimated Duration | Tasks |
|-------|-------------------|-------|
| **Phase 1**: Project Setup | 1.5 hours | 3 tasks |
| **Phase 2**: Core Utilities | 11.5 hours | 5 tasks |
| **Phase 3**: Translation Agents | 7.5 hours | 4 tasks |
| **Phase 4**: Main Orchestrator | 6 hours | 3 tasks |
| **Phase 5**: Testing & QA | 9 hours | 3 tasks |
| **Phase 6**: Documentation | 5 hours | 3 tasks |
| **Phase 7**: Final Polish | 5 hours | 3 tasks |
| **Total** | **45.5 hours** | **24 tasks** |

**Estimated Project Duration**: 6-7 working days (assuming 7-8 hours per day)

---

## Dependencies Between Tasks

### Critical Path
1. Phase 1 (Setup) → Phase 2 (Utilities) → Phase 3 (Agents) → Phase 4 (Orchestrator) → Phase 5 (Testing) → Phase 7 (Polish)

### Parallel Opportunities
- Documentation (Phase 6) can be done in parallel with Phase 5 (Testing)
- Individual agent development (Phase 3) can be done in parallel
- Individual utility modules (Phase 2) can be developed in parallel

---

## Risk Mitigation

### High-Risk Items
1. **API Rate Limits**: Implement exponential backoff and retry logic early
2. **Hebrew Encoding**: Test UTF-8 encoding thoroughly in Phase 3
3. **API Costs**: Add cost estimation before execution (future enhancement)
4. **Large Datasets**: Test with 100 sentences early in Phase 5

### Contingency Plans
- If OpenAI embeddings are too expensive: Fall back to sentence-transformers
- If API failures are frequent: Add more robust caching
- If Hebrew translation quality is poor: Adjust prompts or try different models

---

## Notes for Developers

1. **Test Incrementally**: Don't wait until Phase 5 to test. Test each module as you build it.
2. **Use Mock Data**: Create mock API responses for faster testing during development.
3. **Version Control**: Commit after each completed task with clear commit messages.
4. **Code Reviews**: Have each phase reviewed before moving to the next.
5. **User Feedback**: Test with real users after Phase 4 to gather UX feedback.

---

**Last Updated**: 2025-10-27
**Document Status**: Ready for Development
