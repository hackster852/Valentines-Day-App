# Be My Valentine? (Varun & Sabrina Edition) 💖

A personalized, interactive, and mobile-friendly Valentine's proposal app built with Streamlit.

## Features

- **Interactive Proposal**: A customized "No" button that playfully dodges the cursor/finger.
- **Mobile Optimized**: Touch support ensures the dodge mechanic works on phones.
- **Cute Gallery**: A randomly scattered polaroid gallery of your photos on the celebration screen.
- **Self-Contained**: All assets are embedded, making it ready for cloud deployment.

## Deployment Instructions (Streamlit Cloud)

This app is ready to deploy! Follow these steps:

1.  **Upload to GitHub**:
    - Create a new repository.
    - Upload **ALL** of the following files/folders:
      - `app.py` (The main application)
      - `requirements.txt` (Required for the cloud server)
      - `images/` folder (Your gallery photos)
      - `bear_giving_flower.webp`, `bear_gives_kiss.webp`, `bear_spinning_around.webp` (The animations)

2.  **Deploy**:
    - Go to [share.streamlit.io](https://share.streamlit.io/).
    - Connect your GitHub account.
    - Select your new repository.
    - Set the **Main file path** to `app.py`.
    - Click **Deploy!**

## Local Testing

To run it on your own computer:

```bash
pip install -r requirements.txt
streamlit run app.py
```
