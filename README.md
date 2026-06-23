# AI Tutor for Students with Doubt Scanner

An AI-powered learning assistant that helps students follow programming roadmaps, chat with an AI tutor, and scan code/text from images to clarify doubts.

## Features

- **Personalized Roadmaps**: Detailed paths for learning Python, JavaScript, and more.
- **AI Chatbot**: Context-aware AI tutor to answer programming questions.
- **Doubt Scanner (OCR)**: Upload an image of code or text to get instant explanations.
- **Progress Tracking**: Personal dashboard to monitor learning milestones.
- **Study Scheduler**: Plan your learning sessions effectively.

## Prerequisites

- **Python 3.8+**
- **Tesseract OCR**: Required for the Doubt Scanner feature.
  - **Windows**: Download and install from [UB-Mannheim](https://github.com/UB-Mannheim/tesseract/wiki). After installing, add the Tesseract executable path to your system's PATH environment variable.
  - **macOS**: `brew install tesseract`
  - **Linux**: `sudo apt install tesseract-ocr`

## Setup Instructions

1. **Clone the Repository** (or navigate to the project folder):
   ```bash
   cd student
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the Virtual Environment**:
   - **Windows**: `venv\Scripts\activate`
   - **macOS/Linux**: `source venv/bin/activate`

4. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure Environment Variables**:
   - Create a `.env` file in the root directory.
   - Add your OpenAI API Key:
     ```env
     OPENAI_API_KEY=your_actual_api_key_here
     ```

6. **Run the Application**:
   ```bash
   python app.py
   ```
   The app will be available at `http://127.0.0.1:5000`.

## Project Structure

- `app.py`: Main Flask application and routes.
- `models.py`: Database models for users, schedules, and progress.
- `chatbot_engine.py`: Logic for the AI tutor (OpenAI integration).
- `roadmap_data.py`: Predefined curriculum for various languages.
- `templates/`: HTML templates for the UI.
- `static/`: CSS, JavaScript, and asset files.

## Troubleshooting

- **ModuleNotFoundError**: Ensure you've activated the virtual environment and run `pip install -r requirements.txt`.
- **OCR Error**: If the doubt scanner fails, verify that Tesseract is installed and accessible in your command line.
- **OpenAI Error**: Ensure your API key is valid and you have sufficient credits.
