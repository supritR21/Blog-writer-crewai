from crewai_tools import YoutubeChannelSearchTool
from youtube_transcript_api import YouTubeTranscriptApi
from crewai.tools.base_tool import BaseTool


# Tool for searching YouTube videos on a channel
yt_tool = YoutubeChannelSearchTool(youtube_channel_handle='@krishnaik06')

# ✅ Custom transcript tool using correct BaseTool from `crewai_tools`
class YoutubeTranscriptTool(BaseTool):
    name = "YoutubeTranscriptTool"
    description = "Fetches transcript of a YouTube video by its ID"

    def _run(self, video_id: str) -> str:
        try:
            transcript = YouTubeTranscriptApi.get_transcript(video_id)
            return "\n".join([entry['text'] for entry in transcript])
        except Exception as e:
            return f"Transcript could not be fetched: {str(e)}"

# Export instance
yt_transcript_tool = YoutubeTranscriptTool()
