from crewai import Task
from tools import yt_tool, yt_transcript_tool
from agents import blog_researcher, blog_writer

research_task = Task(
    description=(
        "Find a relevant video for the topic '{topic}' from the channel. "
        "Retrieve its transcript and summarize the main ideas and insights."
    ),
    expected_output="A 3-paragraph summary of the video on '{topic}'.",
    tools=[yt_tool, yt_transcript_tool],
    agent=blog_researcher,
)

write_task = Task(
    description=(
        "Based on the transcript and summary of the video on '{topic}', "
        "write a blog post that educates and informs the reader in an engaging tone."
    ),
    expected_output="A blog post in Markdown format about the topic '{topic}'.",
    tools=[yt_tool, yt_transcript_tool],
    agent=blog_writer,
    async_execution=False,
    output_file="new-blog-post.md"
)
