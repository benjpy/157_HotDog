import os
import streamlit as st
from dotenv import load_dotenv

# Load local .env if it exists
load_dotenv()

class Config:
    """Centralized configuration manager following secret-loading precedence."""
    
    def __init__(self):
        # Precedence: 1. st.secrets, 2. os.environ, 3. .env (via load_dotenv)
        self.GEMINI_API_KEY = self._get_secret("GEMINI_API_KEY")
        self.DEFAULT_MODEL = self._get_secret("DEFAULT_MODEL", "gemini-2.5-flash")
        
        # Validate required configs
        if not self.GEMINI_API_KEY:
            raise ValueError("CRITICAL: GEMINI_API_KEY is missing. Check .env or Streamlit Secrets.")

    def _get_secret(self, key: str, default: str = None) -> str:
        """Helper to fetch secrets with specific precedence."""
        # 1. Streamlit Secrets (safe check for local/cloud)
        try:
            if key in st.secrets:
                return st.secrets[key]
        except (FileNotFoundError, Exception):
            # Streamlit may raise various exceptions if secrets are not configured locally
            pass
        
        # 2 & 3. Env variables / .env file
        return os.getenv(key, default)

config = Config()
