import os
import streamlit as st
from dotenv import load_dotenv

# Load local .env if it exists
load_dotenv()

class Config:
    """Centralized configuration manager supporting dynamic UI overrides."""
    
    def __init__(self):
        self.refresh_config()

    def refresh_config(self):
        """Update configuration from all sources, prioritizing session state overrides."""
        self.DEFAULT_MODEL = self._get_secret("DEFAULT_MODEL", "gemini-2.5-flash")
        
        # Priority: session_state (user input) > st.secrets > os.environ > .env
        session_key = st.session_state.get("gemini_api_key_override")
        if session_key:
            self.GEMINI_API_KEY = session_key
        else:
            self.GEMINI_API_KEY = self._get_secret("GEMINI_API_KEY")

    def _get_secret(self, key: str, default: str = None) -> str:
        """Helper to fetch secrets with specific precedence."""
        # 1. Streamlit Secrets (safe check)
        try:
            if key in st.secrets:
                return st.secrets[key]
        except (FileNotFoundError, Exception):
            pass
        
        # 2 & 3. Env variables / .env file
        return os.getenv(key, default)

config = Config()
