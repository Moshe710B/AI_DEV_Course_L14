# Quick Start Guide

Get up and running with the Turing Translation Machine in 5 minutes!

## Prerequisites

- Python 3.9+ installed
- API key from OpenAI OR Anthropic

## Setup (5 steps)

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Your API Key

Choose one provider (you don't need both):

**Option A: OpenAI**
- Visit: https://platform.openai.com/api-keys
- Click "Create new secret key"
- Copy the key (starts with `sk-proj-`)

**Option B: Anthropic**
- Visit: https://console.anthropic.com/settings/keys
- Click "Create Key"
- Copy the key (starts with `sk-ant-`)

### 3. Create API Keys File

**Windows:**
```bash
copy api_keys.txt.example api_keys.txt
```

**Mac/Linux:**
```bash
cp api_keys.txt.example api_keys.txt
```

### 4. Add Your API Key

Open `api_keys.txt` in any text editor and replace the placeholder:

```
# If using OpenAI:
OPENAI_API_KEY=sk-proj-YOUR_ACTUAL_KEY_HERE

# If using Anthropic:
ANTHROPIC_API_KEY=sk-ant-YOUR_ACTUAL_KEY_HERE
```

**Save the file!**

### 5. Run the Application

```bash
python main.py
```

## First Run

Follow the interactive prompts:

1. **Select Provider**: Choose `1` for OpenAI or `2` for Anthropic
2. **Enter Sentence Count**: Start with `5` for a quick test
3. **Review Previews**: Press ENTER at each stage to continue
4. **View Results**: Type `y` when asked about visualization

## Example Output

```
Overall Similarity Score: 0.78 (Good)
Average Distance: 0.22

✓ Visualization saved to: outputs/distance_visualization.png
```

## Where Are My Files?

All output files are in the `outputs/` folder:
- `original_sentences.md` - Your starting sentences
- `french_translation.md` - French version
- `hebrew_translation.md` - Hebrew version
- `english_retranslation.md` - Back to English
- `distance_visualization.png` - Pretty charts!

## Troubleshooting

### "API keys file not found"
➜ Did you create `api_keys.txt`? Go back to step 3.

### "Invalid API key"
➜ Check that you copied the full key correctly (no spaces).

### "Module not found"
➜ Run: `pip install -r requirements.txt`

### Still stuck?
➜ Check the full [README.md](README.md) for detailed help.

## Tips

- **Start small**: Use 5-10 sentences for your first run
- **Check costs**: Each run costs approximately $0.10-0.30 for 10 sentences
- **Review outputs**: Check the markdown files in `outputs/` folder
- **Experiment**: Try different sentence counts and compare results!

## What's Next?

1. Try a larger sentence count (20-50 sentences)
2. Compare results between OpenAI and Anthropic
3. Examine which types of sentences preserve meaning better
4. Read the [PRD.md](PRD.md) to understand the system architecture

---

**Ready to run?** Just type: `python main.py`
