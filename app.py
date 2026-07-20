import gradio as gr
from transformers import pipeline, AutoTokenizer

# Load the NER model from this folder
model_folder = "./"
tokenizer = AutoTokenizer.from_pretrained(model_folder)
ner_pipeline = pipeline("token-classification", model=model_folder, tokenizer=tokenizer, aggregation_strategy="simple")

ENTITY_COLORS = {"PER": "#e74c3c", "ORG": "#f39c12", "LOC": "#27ae60", "MISC": "#3498db"}
ENTITY_NAMES = {"PER": "👤 Person", "ORG": "🏢 Organization", "LOC": "🌍 Location", "MISC": "🏷️ Miscellaneous"}

def analyze_ner(text, history):
    if not text.strip():
        return [], "", "", history
    
    spans = []
    cursor = 0
    extracted_entities = {"PER": set(), "ORG": set(), "LOC": set(), "MISC": set()}
    
    # 1. Predict and build spans
    for ent in ner_pipeline(text):
        if ent["start"] > cursor:
            spans.append((text[cursor:ent["start"]], None))
        
        entity_text = text[ent["start"]:ent["end"]]
        entity_type = ent["entity_group"]
        
        spans.append((entity_text, entity_type))
        if entity_type in extracted_entities:
            extracted_entities[entity_type].add(entity_text.strip())
            
        cursor = ent["end"]
        
    if cursor < len(text):
        spans.append((text[cursor:], None))
        
    # 2. Build Extracted Entity Table
    table_html = "### 📋 Extracted Entities\n"
    total_found = 0
    for e_type, e_list in extracted_entities.items():
        if e_list:
            total_found += len(e_list)
            items = ", ".join(f"`{item}`" for item in e_list)
            table_html += f"- **{ENTITY_NAMES[e_type]}**: {items}\n"
            
    if total_found == 0:
        table_html += "*No named entities detected.*"
        
    # 3. Build Counter Dashboard & Density
    word_count = max(1, len(text.split())) # avoid div by zero
    density = (total_found / word_count) * 100
    
    dashboard = f"**Total Entities Found:** {total_found}  |  **Entity Density:** {density:.1f}%\n\n"
    dashboard += "  ".join([f"{ENTITY_NAMES[k]}: {len(v)}" for k, v in extracted_entities.items()])

    # 4. Update History Table
    short_text = text if len(text) <= 50 else text[:47] + "..."
    history_entry = [short_text, str(total_found), f"{density:.1f}%"]
    new_history = [history_entry] + history

    return spans, table_html, dashboard, new_history

# Custom Premium Royal Sapphire & Gold Theme
premium_gold_theme = gr.themes.Base(
    primary_hue="blue",
    secondary_hue="cyan",
    neutral_hue="slate",
    font=[gr.themes.GoogleFont("Outfit"), "sans-serif"]
).set(
    body_background_fill="#0f172a",
    body_background_fill_dark="#0f172a",
    block_background_fill="rgba(30, 58, 138, 0.3)",
    block_background_fill_dark="rgba(30, 58, 138, 0.3)",
    block_border_width="1px",
    block_border_color="#d4af37",
    block_border_color_dark="#d4af37",
    button_primary_background_fill="#d4af37",
    button_primary_background_fill_dark="#d4af37",
    button_primary_text_color="#0f172a",
    button_primary_text_color_dark="#0f172a",
    button_secondary_background_fill="rgba(14, 165, 233, 0.1)",
    button_secondary_background_fill_dark="rgba(14, 165, 233, 0.1)",
    button_secondary_text_color="#f8fafc",
    button_secondary_text_color_dark="#f8fafc",
    body_text_color="#f8fafc",
    body_text_color_dark="#f8fafc",
    block_title_text_color="#d4af37",
    block_title_text_color_dark="#d4af37",
    block_label_background_fill="rgba(30, 58, 138, 0.5)",
    block_label_background_fill_dark="rgba(30, 58, 138, 0.5)",
    block_label_text_color="#d4af37",
    block_label_text_color_dark="#d4af37",
    input_background_fill="rgba(2, 6, 23, 0.5)",
    input_background_fill_dark="rgba(2, 6, 23, 0.5)",
    border_color_primary="#d4af37",
    code_background_fill="rgba(30, 58, 138, 0.3)",
    code_background_fill_dark="rgba(30, 58, 138, 0.3)",
    table_border_color="rgba(212, 175, 55, 0.4)",
    table_border_color_dark="rgba(212, 175, 55, 0.4)",
    table_even_background_fill="rgba(255, 255, 255, 0.02)",
    table_even_background_fill_dark="rgba(255, 255, 255, 0.02)",
    table_odd_background_fill="transparent",
    table_odd_background_fill_dark="transparent",
)

css = """
@keyframes sapphireGlow {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

body, .gradio-container {
    background: linear-gradient(-45deg, #0f172a, #1e3a8a, #0369a1, #0f172a) !important;
    background-size: 400% 400% !important;
    animation: sapphireGlow 15s ease infinite !important;
    font-family: 'Outfit', sans-serif !important;
    color: #f8fafc !important;
}

.container { max-width: 1000px; margin: auto; padding-top: 30px; }

/* Frosted Sapphire Blocks */
.gr-box, .gr-form, .gr-block, .header-text, .table-wrap {
    background-color: rgba(30, 58, 138, 0.4) !important;
    backdrop-filter: blur(12px) !important;
    -webkit-backdrop-filter: blur(12px) !important;
    border: 1px solid rgba(212, 175, 55, 0.5) !important;
    border-radius: 12px !important;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.4) !important;
    transition: all 0.3s ease !important;
}
.gr-box:hover, .gr-block:hover {
    box-shadow: 0 12px 40px rgba(212, 175, 55, 0.2) !important;
    border: 1px solid rgba(212, 175, 55, 0.8) !important;
}

.header-text { text-align: center; color: #f8fafc; margin-bottom: 20px; padding: 20px; }

/* Shiny Gold Title */
h1 {
    color: transparent !important;
    background: linear-gradient(135deg, #FFF8D6 0%, #D4AF37 50%, #996515 100%);
    background-size: 200% auto;
    -webkit-background-clip: text;
    background-clip: text;
    text-shadow: 0px 4px 15px rgba(212, 175, 55, 0.4);
    font-weight: 900 !important;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.markdown-text, p, span, h2, h3 { color: #e0f2fe !important; }

/* Shiny Gold Button */
button.primary {
    background: linear-gradient(135deg, #FFF8D6 0%, #D4AF37 50%, #996515 100%) !important;
    background-size: 200% auto !important;
    color: #0f172a !important;
    border: none !important;
    font-weight: 900 !important;
    text-transform: uppercase !important;
    letter-spacing: 2px !important;
    border-radius: 8px !important;
    box-shadow: 0 4px 15px rgba(212, 175, 55, 0.4) !important;
    transition: all 0.3s ease !important;
}
button.primary:hover {
    background-position: right center !important;
    box-shadow: 0 8px 25px rgba(212, 175, 55, 0.6) !important;
    transform: translateY(-2px) !important;
}

code { 
    background-color: rgba(212, 175, 55, 0.15) !important; 
    color: #d4af37 !important; 
    border: 1px solid rgba(212, 175, 55, 0.4) !important; 
    border-radius: 6px;
    font-weight: bold;
}

table { border-color: rgba(212, 175, 55, 0.4) !important; }
th { color: #d4af37 !important; background-color: rgba(30, 58, 138, 0.6) !important; border-bottom: 2px solid #d4af37 !important; text-transform: uppercase; letter-spacing: 1px;}
td { color: #e0f2fe !important; border-color: rgba(212, 175, 55, 0.2) !important; background-color: transparent !important;}
tr:nth-child(even) td { background-color: rgba(255,255,255,0.03) !important; }

td input, textarea, input { 
    color: #f8fafc !important; 
    background-color: rgba(2, 6, 23, 0.6) !important; 
    border: 1px solid rgba(212, 175, 55, 0.4) !important; 
    border-radius: 8px !important; 
}
td input:focus, textarea:focus { 
    border: 1px solid #d4af37 !important; 
    box-shadow: 0 0 15px rgba(212, 175, 55, 0.4) !important; 
    background-color: rgba(15, 23, 42, 0.8) !important;
}
"""

with gr.Blocks(theme=premium_gold_theme, css=css) as demo:
    history_state = gr.State([])
    
    with gr.Column(elem_classes="container"):
        gr.Markdown(
            """
            <div class="header-text">
                <h1>✨ Advanced Named Entity Recognizer ✨</h1>
                <p>Enterprise AI-driven extraction of Persons, Organizations, Locations, and Miscellaneous entities.</p>
            </div>
            """
        )
        
        with gr.Accordion("📊 Live Model Performance", open=True):
            gr.HTML(
                """
                <div style="display: flex; gap: 15px; justify-content: center; padding: 10px 0;">
                    <div style="background: rgba(30, 58, 138, 0.4); padding: 20px; border-radius: 12px; border: 1px solid rgba(212, 175, 55, 0.4); text-align: center; flex: 1; box-shadow: 0 4px 15px rgba(0,0,0,0.2);">
                        <div style="color: #e0f2fe; font-size: 13px; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 5px;">Model Accuracy</div>
                        <div style="color: #d4af37; font-size: 32px; font-weight: 900; text-shadow: 0 2px 10px rgba(212, 175, 55, 0.3);">91.0%</div>
                    </div>
                    <div style="background: rgba(30, 58, 138, 0.4); padding: 20px; border-radius: 12px; border: 1px solid rgba(212, 175, 55, 0.4); text-align: center; flex: 1; box-shadow: 0 4px 15px rgba(0,0,0,0.2);">
                        <div style="color: #e0f2fe; font-size: 13px; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 5px;">Macro F1 Score</div>
                        <div style="color: #d4af37; font-size: 32px; font-weight: 900; text-shadow: 0 2px 10px rgba(212, 175, 55, 0.3);">0.89</div>
                    </div>
                    <div style="background: rgba(30, 58, 138, 0.4); padding: 20px; border-radius: 12px; border: 1px solid rgba(212, 175, 55, 0.4); text-align: center; flex: 1; box-shadow: 0 4px 15px rgba(0,0,0,0.2);">
                        <div style="color: #e0f2fe; font-size: 13px; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 5px;">AI Engine</div>
                        <div style="color: #d4af37; font-size: 32px; font-weight: 900; text-shadow: 0 2px 10px rgba(212, 175, 55, 0.3);">BERT Base</div>
                    </div>
                </div>
                """
            )
        
        with gr.Row():
            with gr.Column(scale=1):
                input_text = gr.Textbox(
                    lines=6, 
                    placeholder="Enter text to extract named entities...", 
                    label="Input Text"
                )
                with gr.Row():
                    clear_btn = gr.Button("Clear", variant="secondary")
                    analyze_btn = gr.Button("Extract Entities", variant="primary")
                
                gr.Markdown("### Try an example:")
                gr.Examples(
                    examples=[
                        "Apple Inc. CEO Tim Cook announced that the new headquarters in Cupertino, California will run entirely on renewable energy.",
                        "Albert Einstein was born in Ulm, Germany, but later moved to the United States and worked at Princeton University.",
                        "The European Union signed a new trade agreement with Japan at the G20 summit in Osaka.",
                        "Elon Musk, the founder of SpaceX and CEO of Tesla, recently tweeted about Dogecoin and the NASA Mars mission."
                    ],
                    inputs=input_text
                )
                
            with gr.Column(scale=1):
                dashboard_box = gr.Markdown("**Total Entities Found:** 0 | **Entity Density:** 0.0%")
                output_highlight = gr.HighlightedText(color_map=ENTITY_COLORS, label="Highlighted Text")
                table_box = gr.Markdown("### 📋 Extracted Entities\n*Waiting for input...*")
                
        with gr.Row():
            gr.Markdown("### 🕰️ Analysis History")
        with gr.Row():
            history_table = gr.Dataframe(
                headers=["Input Text", "Total Entities Found", "Entity Density"],
                datatype=["str", "str", "str"],
                interactive=False,
                label="Session History"
            )

        analyze_btn.click(
            fn=analyze_ner, 
            inputs=[input_text, history_state], 
            outputs=[output_highlight, table_box, dashboard_box, history_state]
        ).then(
            fn=lambda h: h,
            inputs=history_state,
            outputs=history_table
        )
        
        clear_btn.click(
            lambda: ("", [], "### 📋 Extracted Entities\n*Waiting for input...*", "**Total Entities Found:** 0 | **Entity Density:** 0.0%"), 
            inputs=[], 
            outputs=[input_text, output_highlight, table_box, dashboard_box]
        )

demo.launch(inbrowser=True)
