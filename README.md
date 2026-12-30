# LLM Gateway with Smart Fallback

A multi-provider LLM application built with Python, Groq, and Google Gemini. The main goal of this project is to integrate two LLM providers into one system and implement automatic fallback when the primary provider fails.

Instead of depending on a single LLM API, this application uses Groq as the primary provider and Gemini as the fallback provider. If a Groq request fails, the gateway automatically attempts to generate the response using Gemini.

I built this project to understand how multiple LLM providers can be integrated and managed through a centralized gateway.

## Features

- Integration of Groq and Google Gemini APIs.
- Groq as the primary LLM provider.
- Automatic fallback to Gemini when Groq fails.
- Centralized LLM management using Python OOP.
- Conversation history for contextual responses.
- Exception handling for API failures.
- Environment variables for secure API key management.
- Streamlit interface for interacting with the chatbot.

## Tech Stack

- Python
- Groq API
- Google Gemini API
- Streamlit
- python-dotenv

## How It Works

The application follows a primary-fallback architecture:

1. The user enters a prompt through the Streamlit interface.
2. The request is passed to the LLM Gateway.
3. The gateway first sends the request to Groq.
4. If Groq generates a response successfully, it is returned to the user.
5. If Groq encounters an error, the gateway automatically switches to Gemini.
6. Gemini processes the same conversation and generates the response.
7. If both providers fail, the application reports the errors.

## Project Structure

```text
llm-gateway-smart-fallback/
│
├── app.py
├── llm_gateway.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/llm-gateway-smart-fallback.git
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Configure API keys**

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key
```

**4. Run the application**

```bash
streamlit run app.py
```

## API Keys

You can obtain API keys from:

- [Groq Console](https://console.groq.com/keys)
- [Google AI Studio](https://aistudio.google.com/apikey)

Keep your API keys private. The `.env` file should never be uploaded to GitHub.

## What I Learned

While building this project, I worked with:

- Integrating multiple LLM providers.
- Managing API requests through a centralized Python class.
- Implementing automatic fallback between different models.
- Handling API exceptions and provider failures.
- Maintaining conversation history.
- Building an interactive AI application with Streamlit.

## Future Improvements

- Retry logic with exponential backoff.
- API response-time tracking.
- Provider health monitoring.
- FastAPI integration.
- Automated testing with Pytest.

---

**Built by Mishkat**

Python | Groq | Google Gemini | Streamlit