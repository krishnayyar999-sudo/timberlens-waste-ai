@'
# 🪵 TimberLens AI — Smart Scrap & Material Reuse Engine

**Built for Arbiter Hacks V1 (Theme Track: Rethinking Waste)**

TimberLens AI turns leftover construction offcuts, shipping pallets, and workshop scrap into actionable upcycle cut-lists while tracking real-time landfill and CO₂ diversion.

## 🚀 Key Features
- **Multimodal Material Audit:** Identifies wood/scrap species, structural condition grade (Grade A/B/C), and safety prep notes from photos or dimensions.
- **Skill-Aware Upcycle Blueprints:** Generates custom cut-lists and step-by-step build instructions matched to the user's available tools (Hand tools, Power tools, or Full Workshop).
- **Environmental Impact Telemetry:** Calculates exact landfill mass diverted (kg) and CO₂ emissions prevented (kg) per batch with interactive Plotly visualizations.
- **Resilient AI Pipeline:** Automatic multi-model fallback across Gemini models (`gemini-4-hydrogen`, `gemini-3.5-flash-lite`, `gemini-3.8-flash`) for zero-downtime inference.

## 🛠️ Tech Stack
- **Frontend & UI:** Python, Streamlit
- **AI & Vision Engine:** Google GenAI SDK (`google-genai`)
- **Data Visualization & Imaging:** Plotly, Pillow (PIL)

## ⚙️ Run Locally
```bash
git clone [https://github.com/krishnayyar999-sudo/timberlens-waste-ai.git](https://github.com/krishnayyar999-sudo/timberlens-waste-ai.git)
cd timberlens-waste-ai
pip install -r requirements.txt
python -m streamlit run app.py
