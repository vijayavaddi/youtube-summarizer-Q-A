import os
import streamlit as st


def get_key(key_name):
    """
    Try to read key from .env (os.environ).
    If not found, fallback to Streamlit Secrets.
    """
    # First check environment variable (for local .env)
    value = os.getenv(key_name)
    if value:
        return value
    # Fallback to Streamlit secrets
    try:
        return st.secrets[key_name]
    except KeyError:
        raise ValueError(
            f"Key '{key_name}' not found in environment or Streamlit Secrets.")
