# Hotdog or Not Recognition App (V4)

A production-quality prototype for determining if an image contains a hotdog, featuring dual recognition engines and a modern Streamlit interface.

## Features
- **Dual Engines**: AI (Cloud Gemini 2.0 Flash) and Classic (Local MobileNetV2).
- **Stability**: Local engine uses PyTorch/Transformers for guaranteed stability on macOS ARM.
- **Rich UI**: High-fidelity Streamlit interface with animations and light theme.
- **Observability**: Real-time cost tracking and execution timing.

## Setup

### 1. Environment (macOS ARM Recommended)
1. **Install Python 3.11+** (3.11 via Homebrew is ideal).
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### 2. Configuration
1. Copy `.env.example` to `.env`.
2. Add your `GEMINI_API_KEY`.

### 3. Usage
```bash
streamlit run app.py
```

## Security
A security audit has been performed and documented in `security_audit.txt`. All secrets are managed via environment variables and Streamlit secrets.
