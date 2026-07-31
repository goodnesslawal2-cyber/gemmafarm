# 🚀 Deployment Guide - GemmaFarm

## Option 1: Streamlit Cloud (Recommended for Live Demo)

1. Push code to a public GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Set main file path to `app.py`
5. Deploy!

**Note:** The demo uses simulated responses. For real Gemma 4 inference, add secrets in Streamlit Cloud settings.

## Option 2: Local with Ollama (Best for Edge Track)

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull Gemma 4
ollama pull gemma4:4b

# Run Ollama server
ollama serve

# In another terminal, run the app
streamlit run app.py
```

## Option 3: Kaggle Notebook

1. Upload `gemmafarm_notebook.ipynb` to Kaggle
2. Enable GPU (T4x2 recommended)
3. Run all cells
4. The notebook demonstrates actual Gemma 4 inference

## Option 4: Hugging Face Spaces

1. Create a new Space on [huggingface.co/spaces](https://huggingface.co/spaces)
2. Select Streamlit SDK
3. Upload `app.py` and `requirements.txt`
4. Add your Hugging Face token as a secret
5. Deploy

## Environment Variables

```bash
# For Hugging Face inference
export HF_TOKEN=your_huggingface_token

# For Ollama
export OLLAMA_HOST=http://localhost:11434
```

## Submission Checklist

- [ ] GitHub repo is public
- [ ] Live demo is accessible
- [ ] Kaggle Writeup is under 1,500 words
- [ ] Track is selected in Kaggle
- [ ] All attachments (repo + demo) are linked in writeup
- [ ] Code is well-documented
- [ ] Demo runs without errors
