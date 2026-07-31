# 🌾 GemmaFarm - AI Agricultural Advisory for Northern Nigeria

[![Built with Gemma 4](https://img.shields.io/badge/Built%20with-Gemma%204-green)](https://ai.google.dev/gemma)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)

> **Hackathon Project** for the *Build with Gemma 4 Hackathon Sprint* hosted by GDGoC BUK (Bayero University Kano)

## 🎯 Track
**GenAI for Good** (Agriculture) with **Local Language** crossover support

## 📋 Problem Statement

Smallholder farmers in Northern Nigeria face critical challenges:
- **Limited access to agricultural expertise** — Extension officers are scarce, especially in rural areas
- **Pest and disease identification** — Farmers lose 30-40% of crops due to late pest detection
- **Market information asymmetry** — Farmers sell at low prices due to lack of real-time market data
- **Language barriers** — Most advisory services are only available in English, excluding Hausa-speaking farmers
- **Climate variability** — Erratic rainfall patterns require adaptive farming strategies

## 💡 Solution

**GemmaFarm** is an AI-powered agricultural advisory assistant that leverages **Google's Gemma 4** open models to provide:

1. **Multilingual Support** — Answers in both **Hausa** and **English**
2. **Multimodal Pest Identification** — Farmers upload photos of affected crops; Gemma 4 analyzes and identifies pests/diseases
3. **Native Function Calling** — Real-time weather data and market prices via structured tool use
4. **Localized Advice** — Tailored recommendations for Northern Nigeria's agro-ecological zones
5. **Offline-First Design** — Can run locally via Ollama for areas with poor connectivity

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    GemmaFarm Web App                         │
│                     (Streamlit UI)                           │
└───────────────────────┬─────────────────────────────────────┘
                        │
        ┌───────────────┼───────────────┐
        ▼               ▼               ▼
┌──────────────┐ ┌─────────────┐ ┌──────────────┐
│   Gemma 4    │ │  Tool APIs  │ │  Multimodal  │
│   (Ollama/   │ │  (Weather,  │ │   Analysis   │
│  HuggingFace)│ │  Market)    │ │  (Pest ID)   │
└──────────────┘ └─────────────┘ └──────────────┘
```

### Key Technical Components

- **Gemma 4 E4B/12B** — Core reasoning engine with 128K context window
- **Native Function Calling** — Structured tool use for weather and market data
- **Multimodal Understanding** — Image analysis for pest/crop health assessment
- **System Prompt Engineering** — Domain-specific agricultural knowledge injection
- **Bilingual Tokenization** — Native support for Hausa and English (140+ languages)

## 🚀 Quick Start

### Option 1: Local Deployment (Ollama)

```bash
# 1. Install Ollama
brew install ollama  # macOS
# or download from https://ollama.com

# 2. Pull Gemma 4
ollama pull gemma4:4b

# 3. Clone and run
https://github.com/yourusername/gemmafarm
cd gemmafarm
pip install -r requirements.txt
streamlit run app.py
```

### Option 2: Hugging Face Inference

```bash
pip install -r requirements.txt
export HF_TOKEN=your_huggingface_token
streamlit run app.py
```

### Option 3: Kaggle Notebook

Open `gemmafarm_notebook.ipynb` in Kaggle and run all cells.

## 📸 Features

| Feature | Description | Gemma 4 Capability Used |
|---------|-------------|------------------------|
| 🌾 Crop Advisory | Personalized farming advice for maize, rice, millet, sorghum, groundnut | Text generation + reasoning |
| 🐛 Pest ID | Upload photos to identify Fall Armyworm, locusts, aphids, striga | Multimodal vision understanding |
| 🌤️ Weather | Location-based weather forecasts and farming recommendations | Native function calling |
| 💰 Market Prices | Real-time crop price data and selling recommendations | Native function calling |
| 🗣️ Bilingual | Full Hausa and English support | 140+ language pretraining |
| 💡 Thinking Mode | Step-by-step reasoning before recommendations | `<\|think\|>` token |

## 🗂️ Project Structure

```
gemmafarm/
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
├── gemmafarm_notebook.ipynb # Kaggle Notebook version
└── assets/
    ├── demo_screenshot.png
    └── architecture.png
```

## 🧪 Demo

**Live Demo:** [https://gemmafarm-demo.streamlit.app](https://gemmafarm-demo.streamlit.app)

### Example Interactions

**English:**
> *User:* "What should I plant in Kano this season?"
> 
> *GemmaFarm:* "For Kano's Sudanian savanna zone, I recommend maize (SAMMAZ 52) or cowpea. Plant at the onset of rains (May-June). Ensure soil pH is 6.0-7.0. Apply NPK 15-15-15 at planting..."

**Hausa:**
> *User:* "Ina zan iya sayar da gyada a Kano?"
> 
> *GemmaFarm:* "**Farashin Groundnut a Kano:** 💰 ₦480 per 100kg bag 📈 Trend: Rising. Shawara: Excellent time to sell. High demand from oil processors..."

## ⚙️ Technical Challenges Overcome

1. **Multimodal Integration** — Gemma 4's native vision encoder required careful prompt ordering (image before text) for accurate pest identification
2. **Function Calling Reliability** — Implemented structured JSON output parsing with fallback mechanisms for weather/market tool responses
3. **Bilingual Consistency** — Leveraged Gemma 4's 140+ language support with culture-specific system prompts for Hausa agricultural terminology
4. **Edge Optimization** — Designed for Gemma 4 E4B (4B params) to enable laptop/mobile deployment in rural areas
5. **Context Window Management** — Used 128K context to maintain conversation history and reference agricultural knowledge base

## 📊 Impact Metrics

- **Target Users:** 15+ million smallholder farmers in Northern Nigeria
- **Languages Supported:** Hausa, English (expandable to Fulfulde, Kanuri)
- **Crops Covered:** 6 major staples (maize, rice, millet, sorghum, groundnut, cowpea)
- **Pests Identified:** 4 major threats (Fall Armyworm, locusts, aphids, striga)
- **Potential Yield Improvement:** 20-30% through timely intervention

## 🔮 Future Roadmap

- [ ] Fine-tune Gemma 4 on Northern Nigerian agricultural datasets
- [ ] Add SMS/WhatsApp integration for feature phone users
- [ ] Integrate with NIMET weather API and AFEX commodity exchange
- [ ] Expand to Fulfulde and Kanuri languages
- [ ] Offline voice input using Gemma 4's native audio (E2B/E4B)
- [ ] Community knowledge sharing platform

## 👥 Team

Built with ❤️ for Northern Nigerian farmers at the GDGoC BUK Hackathon 2026.

## 📄 License

Apache 2.0 — Same as Gemma 4

## 🙏 Acknowledgments

- Google DeepMind for Gemma 4 open models
- GDGoC BUK for hosting the hackathon
- NAERLS (National Agricultural Extension & Research Liaison Services) for domain knowledge
- Northern Nigerian farming communities for inspiration

---

> *"Technology is most powerful when it empowers everyone."* — Sundar Pichai
