import streamlit as st
from PIL import Image
from logic import logic
import os

def init_app():
    """Setup app aesthetics."""
    st.set_page_config(
        page_title="Hotdog or Not?",
        page_icon="🌭",
        layout="centered",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS for rich aesthetic
    st.markdown("""
        <style>
        .stButton>button {
            width: 100%;
            border-radius: 20px;
            height: 3.5em;
            background-color: #FF4B4B;
            color: white;
            font-weight: bold;
            border: none;
            transition: 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }
        .stButton>button:hover {
            background-color: #FF2E2E;
            box-shadow: 0 10px 20px rgba(255, 75, 75, 0.2);
            transform: translateY(-2px);
        }
        .metric-card {
            background-color: #f9f9f9;
            padding: 1.5rem;
            border-radius: 12px;
            border-left: 5px solid #FF4B4B;
            margin-bottom: 1rem;
        }
        .prediction-label {
            font-size: 1.1rem;
            font-weight: 500;
        }
        </style>
    """, unsafe_allow_html=True)

def main():
    init_app()
    
    st.title("🌭 Hotdog or Not?")
    st.markdown("Choose your engine and upload an image to start the analysis.")

    # Sidebar stats & Config
    with st.sidebar:
        st.header("📊 Session Statistics")
        st.metric("Images Processed", st.session_state.get("images_processed", 0))
        st.metric("Total API Cost", f"${st.session_state.get('total_cost', 0.0):.4f}")
        
        st.divider()
        st.header("🔑 Configuration")
        
        # Check system key
        from config import config
        from ai_service import ai_service
        
        system_key_exists = bool(config._get_secret("GEMINI_API_KEY"))
        
        if not system_key_exists and "gemini_api_key_override" not in st.session_state:
            st.warning("No Gemini API Key found in system secrets.")
            new_key = st.text_input("Enter Gemini API Key", type="password", help="Get one at https://aistudio.google.com/")
            if st.button("🔓 Unlock AI Features"):
                if ai_service.validate_key(new_key):
                    st.session_state.gemini_api_key_override = new_key
                    st.success("Key validated! AI features unlocked.")
                    st.rerun()
                else:
                    st.error("Invalid API Key. Please check and try again.")
        elif "gemini_api_key_override" in st.session_state:
            st.success("Using User-Provided Key")
            if st.button("🗑️ Clear Provided Key"):
                del st.session_state.gemini_api_key_override
                st.rerun()
        else:
            st.success("✅ System API Key Active")

        st.divider()
        if st.button("🧹 Reset Session"):
            keys_to_keep = ["total_tokens", "total_cost", "images_processed"]
            for key in list(st.session_state.keys()):
                if key not in keys_to_keep:
                    del st.session_state[key]
            st.rerun()

    # Image Upload Section
    uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png", "webp"])
    
    # Engine Selection
    from config import config
    ai_available = bool(config.GEMINI_API_KEY)
    
    options = ["AI (Gemini 2.5 Flash)", "Local (MobileNetV2)"]
    index = 1 if not ai_available else 0
    
    method_select = st.radio(
        "Recognition Engine",
        options,
        index=index,
        horizontal=True,
        help="AI uses cloud-based Gemini. Local uses local ImageNet model (Stable PyTorch backend).",
        disabled=not ai_available
    )
    
    if not ai_available:
        st.info("💡 **AI Engine Offline**: Provide a Gemini API key in the sidebar to unlock Cloud features.")
    
    method = "AI" if "AI" in method_select and ai_available else "Classic"

    if uploaded_file:
        image = Image.open(uploaded_file)
        result_key = f"res_{uploaded_file.name}_{method}"
        
        st.image(image, caption="Uploaded Image", use_container_width=True)

        if st.button("🚀 Analyze Status"):
            with st.spinner(f"Analyzing with {method} engine..."):
                result = logic.classify_image(image, method=method)
                st.session_state[result_key] = result

        # Display persistence
        if result_key in st.session_state:
            res = st.session_state[result_key]
            
            st.divider()
            status_color = "#28a745" if res["is_hotdog"] else "#dc3545"
            status_text = "🌭 IT'S A HOTDOG!" if res["is_hotdog"] else "❌ NOT A HOTDOG"
            
            st.markdown(f"""
                <div style="background-color: {status_color}; padding: 2rem; border-radius: 15px; text-align: center; color: white; margin-bottom: 2rem;">
                    <h1 style="margin: 0;">{status_text}</h1>
                    <h3 style="opacity: 0.9;">{res['confidence']:.1f}% Confidence</h3>
                </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Top 3 Predictions")
                for pred in res["top_3"]:
                    st.markdown(f'<p class="prediction-label">{pred["label"].title()}</p>', unsafe_allow_html=True)
                    st.progress(pred["confidence"] / 100)
                    st.caption(f"{pred['confidence']:.1f}% Match")

            with col2:
                st.subheader("Analysis Summary")
                st.info(res["description"])
                st.markdown(f"""
                <div class="metric-card">
                    <b>Engine:</b> {res['method']}<br>
                    <b>Duration:</b> {res['duration']:.2f}s<br>
                    <b>Call Cost:</b> ${res['cost']:.5f}
                </div>
                """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
