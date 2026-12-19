# ClaimClear — Health Insurance Claim Pre-check & Appeal Agent

An AI-powered Python & Streamlit web application that helps patients, hospital billing desks, and TPA teams review health insurance claims, verify document completeness, analyze rejection letters, and draft appeal letters.

## Installation & Setup (VS Code)

1. **Extract the ZIP** and open the `claimclear` folder in **VS Code** (`File -> Open Folder`).

2. **Open the integrated terminal** (`Ctrl + ~`) and create a virtual environment:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your environment variable (optional for Demo Mode):**
   Copy `.env.example` to `.env` and add your Google Gemini API key:
   ```env
   GEMINI_API_KEY=your_actual_api_key
   GEMINI_MODEL=gemini-3.8-flash
   ```
   *(If left blank, ClaimClear automatically starts in Demo Mode so you can test every feature offline.)*

5. **Run the application:**
   ```bash
   streamlit run app.py
   ```
