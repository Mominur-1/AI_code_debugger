# 🐞 AI Code Debugger

An AI-powered Streamlit application that detects bugs and errors in your code directly from a screenshot, and provides hints or a complete solution using Google Gemini AI.

## ✨ Features

* 📸 **Upload Code Screenshot** – Upload a screenshot of your code (PNG, JPG, JPEG) that contains an error
* 💡 **Hints Mode** – Get helpful hints to figure out the bug yourself
* ✅ **Solution with Code Mode** – Get a full explanation of the error along with the corrected code
* 🖱️ **Debug Code Button** – Nothing is displayed until you click the button
* ⚠️ **Input Validation** – Clear warning shown via `st.error()` if you press the button without uploading a file or selecting an option
* ⏳ **Loading Spinner** – `st.spinner` shown while Gemini API processes your request
* 📝 **Clean Markdown Output** – Error explanation and corrected code displayed neatly with `st.markdown()`

## 🚀 Live Demo

App URL: https://ai-code-fix.streamlit.app/

Click the link above to try the app!

## 🛠️ Technologies Used

* Streamlit
* Google Gemini API
* python-dotenv
* Python

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/Mominur-1/AI_code_debugger.git
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set your API key (see [Environment Variables](#-environment-variables) below)

4. Run the app:

```bash
streamlit run app.py
```

## 📝 How to Use

1. Upload a screenshot of your buggy code
2. Select an option: **Hints** or **Solution with Code**
3. Click the **"Debug Code"** button
4. If no file is uploaded or no option is selected, an error message will be shown
5. Wait for the spinner while Gemini analyzes your code
6. View the AI-generated explanation and fix, neatly formatted in Markdown

## 🔐 Environment Variables

Create a `.env` file in the project root:

```
GEMINI_API_KEY=your_api_key_here
```

## 👨‍💻 Author

Mominur - [@Mominur-1](https://github.com/Mominur-1)

## 📄 License

This project is open source.
