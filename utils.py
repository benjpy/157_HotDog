import time
import functools
import streamlit as st

def measure_execution_time(func):
    """Decorator to measure execution time and return it with the original result."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result, tokens = func(*args, **kwargs)
        end_time = time.time()
        duration = end_time - start_time
        return result, tokens, duration
    return wrapper

class CostTracker:
    """Utility for tracking Gemini API usage costs."""
    
    # Gemini 2.0 Flash Pricing
    INPUT_COST_PER_1M = 0.30
    OUTPUT_COST_PER_1M = 2.50

    @staticmethod
    def calculate_cost(input_tokens: int, output_tokens: int) -> float:
        """Calculate USD cost for a given token count."""
        in_cost = (input_tokens / 1_000_000) * CostTracker.INPUT_COST_PER_1M
        out_cost = (output_tokens / 1_000_000) * CostTracker.OUTPUT_COST_PER_1M
        return in_cost + out_cost

    @staticmethod
    def update_session_stats(input_tokens: int, output_tokens: int):
        """Update cumulative session statistics in Streamlit state."""
        if "total_tokens" not in st.session_state:
            st.session_state.total_tokens = 0
        if "total_cost" not in st.session_state:
            st.session_state.total_cost = 0.0
        if "images_processed" not in st.session_state:
            st.session_state.images_processed = 0

        cost = CostTracker.calculate_cost(input_tokens, output_tokens)
        st.session_state.total_tokens += (input_tokens + output_tokens)
        st.session_state.total_cost += cost
        st.session_state.images_processed += 1
        
        return cost
