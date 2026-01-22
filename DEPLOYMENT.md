# Deployment Guide: Hotdog Recognition App

This guide will help you deploy the Hotdog Recognition App to GitHub and Streamlit Cloud.

## 1. Push to GitHub

Since I cannot access your GitHub account directly, please follow these steps:

1.  **Repository Created**: The repository has been successfully created at [https://github.com/benjpy/157_HotDog](https://github.com/benjpy/157_HotDog).
2.  **Code Pushed**: I have already pushed the current main branch to this repository.

## 2. Deploy to Streamlit Cloud

1.  **Sign in** to [Streamlit Cloud](https://share.streamlit.io/).
2.  Click **"New app"**.
3.  Select the repository you just pushed (`157_HotDog`).
4.  Set the main file path to `app.py`.
5.  **CRITICAL: Set Secrets**
    - In the app settings on Streamlit Cloud, go to **"Secrets"**.
    - Add your Gemini API Key in the TOML format:
      ```toml
      GEMINI_API_KEY = "YOUR_ACTUAL_API_KEY"
      DEFAULT_MODEL = "gemini-2.5-flash"
      ```
6.  Click **"Deploy"**.

## Ongoing Maintenance

- **Adding Features**: Make changes locally, commit, and push to GitHub. Streamlit Cloud will redeploy automatically.
- **Security**: Never commit your `.env` file. If you accidentally leak a key, rotate it immediately in the Google Cloud Console and update your Streamlit Secrets.
