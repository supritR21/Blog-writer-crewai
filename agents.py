from crewai import Agent
from tools import yt_tool, yt_transcript_tool
from dotenv import load_dotenv
import os

load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_MODEL_NAME"] = "gpt-4-0125-preview"

blog_researcher = Agent(
    role='Blog Researcher from Youtube Videos',
    goal='Get the relevant video and transcription for the topic "{topic}" from the YouTube channel.',
    verbose=True,
    memory=True,
    backstory="Expert in analyzing videos on AI, Data Science, ML, and GenAI.",
    tools=[yt_tool, yt_transcript_tool],
    allow_delegation=True
)

blog_writer = Agent(
    role='Blog Writer',
    goal='Write compelling blog content about the video topic "{topic}".',
    verbose=True,
    memory=True,
    backstory="Crafts clear and engaging tech blogs based on video insights.",
    tools=[yt_tool, yt_transcript_tool],
    allow_delegation=False
)
