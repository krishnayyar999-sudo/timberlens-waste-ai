import json
import streamlit as st
from PIL import Image
import plotly.graph_objects as go
from google import genai
from google.genai import types

st.set_page_config(page_title="TimberLens AI | Scrap Reuse Engine", page_icon="🪵", layout="wide")

st.title("🪵 TimberLens AI — Smart Scrap & Material Reuse Engine")
st.markdown("Turn leftover wood offcuts, pallets, and workshop scrap into actionable upcycle cut-lists and track real landfill & CO₂ diversion.")

with st.sidebar:
    st.header("🔑 API Configuration")
    api_key = st.text_input("Enter Gemini API Key", type="password", help="Get your free key from aistudio.google.com")
    st.divider()
    st.header("📊 Session Impact")
    if "total_kg" not in st.session_state:
        st.session_state.total_kg = 0.0
        st.session_state.total_co2 = 0.0
        st.session_state.items_saved = 0
    st.metric("Scrap Diverted (kg)", f"{st.session_state.total_kg:.1f} kg")
    st.metric("CO₂ Emissions Saved", f"{st.session_state.total_co2:.1f} kg")
    st.metric("Items Upcycled", st.session_state.items_saved)

col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("1. Upload or Describe Scrap Material")
    uploaded_file = st.file_uploader("Upload a photo of scrap wood, pallets, or offcuts", type=["jpg", "jpeg", "png", "webp"])
    image = None
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Scrap Material", use_container_width=True)

    dimensions = st.text_input("Approximate Dimensions / Quantity (Optional)", placeholder="e.g., 4 pine planks, ~90cm x 15cm x 2cm each")
    skill_level = st.selectbox("Builder Skill & Tools Available", ["Beginner (Hand saw, drill, glue)", "Intermediate (Jigsaw, sander, clamps)", "Workshop (Table saw, miter saw, router)"])
    analyze_btn = st.button("🔍 Analyze & Generate Upcycle Plan", type="primary", use_container_width=True)

with col2:
    st.subheader("2. AI Material Audit & Upcycle Blueprint")
    if analyze_btn:
        if not api_key:
            st.error("Please enter your Gemini API Key in the left sidebar first.")
        elif not image and not dimensions:
            st.warning("Please upload a photo or enter material dimensions to analyze.")
        else:
            with st.spinner("Inspecting material grade, calculating weight, and drafting cut-list..."):
                try:
                    client = genai.Client(api_key=api_key)
                    prompt = f"""
                    You are an expert sustainable materials engineer and master carpenter.
                    Analyze the provided scrap material image and/or description.
                    User dimensions/notes: {dimensions if dimensions else 'Estimate from image'}
                    User tool/skill level: {skill_level}

                    Return ONLY a valid JSON object with these exact keys:
                    {{
                      "material_type": "Specific material identified (e.g., Heat-Treated Pine Pallet Wood, Birch Plywood Offcuts)",
                      "condition_grade": "Grade A (Clean/Structural), Grade B (Minor wear/nails), or Grade C (Mulch/Biomass only)",
                      "estimated_weight_kg": 4.5,
                      "co2_saved_kg": 7.2,
                      "reusability_score": 88,
                      "project_title": "Practical item to build from these exact pieces",
                      "cut_list": ["Step/piece 1 with dimensions", "Step/piece 2 with dimensions"],
                      "build_steps": ["Step 1", "Step 2", "Step 3", "Step 4"],
                      "safety_prep": "Brief prep note (e.g., check for nails, sand rough edges, avoid pressure-treated wood indoors)"
                    }}
                    """
                    contents = [prompt]
                    if image:
                        contents.append(image)

                    response = None
                    last_err = None
                    for model_id in ["gemini-4-hydrogen", "gemini-3.5-flash-lite", "gemini-3.8-flash"]:
                        try:
                            response = client.models.generate_content(
                                model=model_id,
                                contents=contents,
                                config=types.GenerateContentConfig(response_mime_type="application/json")
                            )
                            break
                        except Exception as err:
                            last_err = err
                    if response is None:
                        raise last_err

                    data = json.loads(response.text)

                    st.session_state.total_kg += float(data["estimated_weight_kg"])
                    st.session_state.total_co2 += float(data["co2_saved_kg"])
                    st.session_state.items_saved += 1

                    m1, m2, m3 = st.columns(3)
                    m1.metric("Reusability Score", f"{data['reusability_score']}/100")
                    m2.metric("Landfill Diverted", f"{data['estimated_weight_kg']} kg")
                    m3.metric("CO₂ Prevented", f"{data['co2_saved_kg']} kg")

                    st.success(f"**Identified:** {data['material_type']} — **{data['condition_grade']}**")
                    st.info(f"⚠️ **Prep & Safety:** {data['safety_prep']}")

                    st.markdown(f"### 🛠️ Recommended Build: {data['project_title']}")
                    st.markdown("**Cut List:**")
                    for item in data["cut_list"]:
                        st.markdown(f"- {item}")

                    st.markdown("**Step-by-Step Assembly:**")
                    for idx, step in enumerate(data["build_steps"], 1):
                        st.markdown(f"{idx}. {step}")

                    fig = go.Figure(go.Bar(
                        x=["Landfill Waste Diverted (kg)", "CO₂ Emissions Saved (kg)"],
                        y=[data["estimated_weight_kg"], data["co2_saved_kg"]],
                        marker_color=["#2E7D32", "#00897B"]
                    ))
                    fig.update_layout(title="Environmental Impact of Upcycling This Batch", height=280, margin=dict(t=40, b=20))
                    st.plotly_chart(fig, use_container_width=True)

                except Exception as e:
                    st.error(f"Analysis failed: {e}")
    else:
        st.info("👈 Upload a scrap wood/material photo or enter dimensions on the left, then click **Analyze & Generate Upcycle Plan**.")