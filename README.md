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

## Deployment
For instructions on how to deploy this app to GitHub and Streamlit Cloud, see [DEPLOYMENT.md](file:///Users/benjaminjoffe/Documents/Code/157_HotDog/DEPLOYMENT.md).

## Architecture
- `app.py`: Streamlit entry point and UI.
- `logic.py`: Image processing and session state logic.
- `ai_service.py`: Google Gemini 2.5 Flash integration.
- `classic_service.py`: Local ImageNet (PyTorch) integration.
- `config.py`: Configuration and secret management.
- `utils.py`: Timing and cost calculation utilities.

## Security
A security audit was performed and documented in `security_audit.txt` (local only). Secrets are managed via environment variables and Streamlit secrets.
