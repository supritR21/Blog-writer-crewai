from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import BaseTool
from youtube_transcript_api import YouTubeTranscriptApi
from pytube import Search
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Custom YouTube Transcript Tool
class YouTubeTranscriptTool(BaseTool):
    name = "YouTube Transcript Fetcher"
    description = "Fetches and analyzes transcripts from YouTube videos"
    
    def _run(self, query: str) -> str:
        # Search for videos on the channel
        search = Search(f"{query} site:youtube.com @krishnaik06")
        video = search.results[0]  # Get first result
        
        try:
            # Get transcript
            transcript = YouTubeTranscriptApi.get_transcript(video.video_id)
            full_text = " ".join([entry['text'] for entry in transcript])
            
            return f"""
            Video Title: {video.title}
            URL: {video.watch_url}
            Transcript Excerpt:
            {full_text[:1000]}... [truncated]
            """
        except Exception as e:
            return f"Error getting transcript: {str(e)}"

# Initialize LLM
llm = LLM(
    model="gpt-3.5-turbo",  # or "gpt-4"
    api_key=os.getenv("OPENAI_API_KEY")
)

# Create Agents
researcher = Agent(
    role="YouTube Research Specialist",
    goal="Analyze YouTube video content about {topic}",
    backstory="Expert in extracting key insights from technical videos",
    tools=[YouTubeTranscriptTool()],
    llm=llm,
    verbose=True
)

writer = Agent(
    role="Technical Content Writer",
    goal="Create engaging blog posts about {topic}",
    backstory="Skilled at transforming technical content into readable articles",
    llm=llm,
    verbose=True
)

# Create Tasks
research_task = Task(
    description="Find and analyze YouTube videos about {topic}",
    expected_output="Key insights extracted from video transcripts",
    agent=researcher,
    output_file="research.txt"
)

write_task = Task(
    description="Write blog post about {topic} using research",
    expected_output="Well-structured technical article (800-1000 words)",
    agent=writer,
    output_file="blog_post.md",
    context=[research_task]
)

# Create and Run Crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, write_task],
    process=Process.sequential,
    verbose=2
)

# Execute
result = crew.kickoff(inputs={"topic": "AI vs ML vs DL vs Data Science"})
print("\n=== FINAL OUTPUT ===\n")
print(result)