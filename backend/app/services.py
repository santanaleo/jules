from youtube_transcript_api import YouTubeTranscriptApi
from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def get_transcript(video_id):
    return YouTubeTranscriptApi.get_transcript(video_id)

def summarize_text(text):
    summary = summarizer(text, max_length=150, min_length=30, do_sample=False)
    return summary[0]['summary_text']
