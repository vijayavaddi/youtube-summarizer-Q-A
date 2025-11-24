# YouTube Summarizer Q&A

YouTube Summarizer Q&A is an AI-powered application that generates *summaries, chapter-based content, and Q&A* from any YouTube video link. Users can also ask *custom questions* about the video content. This project leverages *Azure OpenAI, YouTube Transcript API, and LangChain* for a seamless, interactive experience.

---

## Features

- *Video Summary:* Automatically generate a concise summary from any YouTube video.
- *Chapter-Based Content:* Organize content into chapters for easier navigation.
- *Q&A Generation:* Generate question-answer pairs based on the video content.
- *Custom Queries:* Ask your own questions about the video and get AI-generated answers.
- *AI-Powered:* Uses Azure OpenAI GPT models for natural language processing.
- *LangChain Integration:* Efficient handling of large transcripts and streaming responses.
- *YouTube Transcript Extraction:* Automatically fetches video transcripts using YouTube Transcript API.

---

## Tech Stack

- *Backend:* Python
- *AI Models:* Azure OpenAI (GPT-3.5 / GPT-4)
- *Libraries/Frameworks:* LangChain, YouTube Transcript API
- *Deployment:* Streamlit

---

## Installation
1.Clone the repository

```bash git clone https://github.com/your-username/youtube-summarizer-qa.git ```


2.create and activate an virtual environment

3.Install Dependencies
-> requirements.txt

4.setup .env file and .streamlit/secrets.toml in the project root with the following
```bash
AZURE_ENDPOINT=
AZURE_API_KEY=
AZURE_DEPLOYMENT_NAME=
AZURE_API_VERSION=
YOUTUBE_TRANSCRIPT_KEY=
```

5.run the application
```bash
streamlit run app.py
```
