import streamlit as str
import time

# 1. Page Configuration
str.set_page_config(
    page_title="RepoClip - MVP",
    page_icon="🚀",
    layout="centered"
)

if 'usos_gratuitos' not in str.session_state:
    str.session_state['usos_gratuitos'] = 0

LINK_STRIPE_PAGO = "https://tally.so/r/7RMWOZ"

# Visual Styles
str.markdown("""
    <style>
    .main-title { font-size: 42px !important; font-weight: 800; text-align: center; margin-bottom: 10px; }
    .subtitle { font-size: 18px !important; text-align: center; color: #a0a0a0; margin-bottom: 40px; }
    .card { background-color: #1e1e1e; padding: 20px; border-radius: 10px; border: 1px solid #333; margin-bottom: 5px; }
    .timestamp { color: #ff4b4b; font-weight: bold; font-size: 14px; }
    .paywall-box { background-color: #2a1a1a; padding: 25px; border-radius: 10px; border: 1px solid #ff4b4b; text-align: center; margin-top: 20px; }
    .stripe-button { background-color: #635bff; color: white; padding: 12px 24px; text-decoration: none; border-radius: 5px; font-weight: bold; display: inline-block; margin-top: 15px; }
    </style>
""", unsafe_allow_html=True)

# 2. Header
str.markdown('<div class="main-title">🎬 RepoClip</div>', unsafe_allow_html=True)
str.markdown('<div class="subtitle">Convert your long Webinars into ready-to-publish LinkedIn posts in 60 seconds</div>', unsafe_allow_html=True)

# 3. User Input
url_usuario = str.text_input(
    label="Paste your YouTube Webinar or Video link:",
    placeholder="https://www.youtube.com/watch?v=..."
)

# 4. GLOBAL PAYWALL CHECK (For repeat visits)
if str.session_state['usos_gratuitos'] >= 1:
    str.markdown(f"""
        <div class="paywall-box">
            <h3>⚠️ You have exhausted your free trial</h3>
            <p>To keep processing unlimited webinars and saving hours of work, subscribe to RepoClip Pro for only $5/mo.</p>
            <a href="{LINK_STRIPE_PAGO}" target="_blank" class="stripe-button">🚀 Unlock RepoClip Pro ($5/mo)</a>
        </div>
    """, unsafe_allow_html=True)
else:
    boton_generar = str.button("✨ Generate Viral Content", use_container_width=True)

    if boton_generar:
        if not url_usuario:
            str.warning("⚠️ Please enter a valid YouTube URL before proceeding.")
        else:
            with str.status("Processing your video with AI...", expanded=True) as status:
                str.write("📥 Downloading webinar audio in lightweight format...")
                time.sleep(1.5)
                str.write("🎙️ Transcribing full audio (Speech-to-Text)...")
                time.sleep(2.0)
                str.write("🤖 AI analyzing key moments and copywriting posts...")
                time.sleep(1.5)
                status.update(label="Analysis completed successfully! 🎉", state="complete", expanded=False)
            
            str.success("Analysis completed! We have extracted the key moments:")
            
            # Simulated Results
            posts_simulados = [
                {
                    "timestamp": "03:15",
                    "gancho": "🔥 90% of startups make this mistake when launching their first product...",
                    "cuerpo": "In today's webinar, we analyze why analysis paralysis destroys more companies than the competition. The key is not to have perfect code, but to launch fast.\n\n💡 Takeaway: If you're not embarrassed by the first version of your product, you launched too late.\n\nWhat do you think? Do you prefer to launch fast or perfect?",
                    "tema_oculto": ""
                },
                {
                    "timestamp": "12:40",
                    "gancho": "",
                    "cuerpo": "",
                    "tema_oculto": "3-step strategy to close high-ticket clients without making cold calls."
                }
            ]
            
            # --- COMMERCIAL PIPELINE LOOP ---
            for i, post in enumerate(posts_simulados, 1):
                if i == 1:
                    # SHOW FIRST POST IN FULL (THE HOOK)
                    str.markdown(f"""
                        <div class="card">
                            <span class="timestamp">📌 KEY MOMENT #{i} (Timestamp: {post['timestamp']}) - FREE ACCESS!</span>
                        </div>
                    """, unsafe_allow_html=True)
                    texto_completo_post = f"{post['gancho']}\n\n{post['cuerpo']}"
                    str.code(texto_completo_post, language="text", wrap_lines=True)
                else:
                    # LOCK SUBSEQUENT POSTS ON SERVER SIDE
                    str.markdown(f"""
                        <div class="card" style="opacity: 0.5; margin-top: 20px;">
                            <span class="timestamp">🔒 KEY MOMENT #{i} [Timestamp Hidden]</span><br>
                            <strong>💡 Topic detected: {post['tema_oculto']}</strong>
                        </div>
                    """, unsafe_allow_html=True)
            
            # In-line paywall for immediate conversion
            str.markdown(f"""
                <div class="paywall-box">
                    <h3>🔒 Premium Content Locked</h3>
                    <p>AI has detected high-value, ready-to-use copies regarding the hidden topics.</p>
                    <p>To unlock these posts and gain unlimited video processing, activate your Pro account.</p>
                    <a href="{LINK_STRIPE_PAGO}" target="_blank" class="stripe-button">🚀 Unlock RepoClip Pro ($5/mo)</a>
                </div>
                <br>
            """, unsafe_allow_html=True)
            
            # Mark free trial as used
            str.session_state['usos_gratuitos'] += 1