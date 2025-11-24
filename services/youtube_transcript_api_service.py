import os
from youtube_transcript_api import YouTubeTranscriptApi
import requests
from config import keys


def get_youtube_transcript_from_api(link):
    try:
        # Extract video ID
        video_id = link.split("v=")[1].split("&")[0]
        print("Video ID:", video_id)
        youtube_transcript_api = keys.get_key("YOUTUBE_TRANSCRIPT_KEY")

        # Call API
        response = requests.post(
            "https://www.youtube-transcript.io/api/transcripts",
            headers={
                "Authorization": f"Basic {youtube_transcript_api}",
                "Content-Type": "application/json"
            },
            json={"ids": [video_id]}
        )

        # Convert to Python dict
        data = response.json()
        return data

    except Exception as e:
        print("Error:", e)
        return None
