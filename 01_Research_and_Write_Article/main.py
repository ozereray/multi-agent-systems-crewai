import os
from crewai import Agent, Task, Crew, Process
from dotenv import load_dotenv

# Load Environment Variables (Ensure OPENAI_API_KEY is set in your .env file)
load_dotenv()

# --- 1. Agent Definitions ---

# Content Planner Agent: Responsible for research and outlining
planner = Agent(
    role="Content Planner",
    goal="Plan engaging and factually accurate content on {topic}",
    backstory="You are working on planning a blog article about the topic: {topic}. "
              "Your work is the foundation for the Content Writer to write an article on this topic. "
              "You collect information that helps the audience learn something and make informed decisions.",
    allow_delegation=False,
    verbose=True
)

# Content Writer Agent: Responsible for drafting the article
writer = Agent(
    role="Content Writer",
    goal="Write insightful and factually accurate opinion piece about the topic: {topic}",
    backstory="You are working on writing a new opinion piece about the topic: {topic}. "
              "You base your writing on the work of the Content Planner, who provides an outline. "
              "You provide objective and impartial insights, backing them up with information provided by the planner.",
    allow_delegation=False,
    verbose=True
)

# Editor Agent: Responsible for quality control and alignment
editor = Agent(
    role="Editor",
    goal="Edit a given blog post to align with the writing style of the organization.",
    backstory="You are an editor who receives a blog post from the Content Writer. "
              "Your goal is to review the blog post to ensure that it follows journalistic best practices, "
              "provides balanced viewpoints, and avoids controversial topics when possible.",
    allow_delegation=False,
    verbose=True
)

# --- 2. Task Definitions ---

# Task for the Planner: Create a structured outline
plan = Task(
    description=(
        "1. Prioritize the latest trends, key players, and noteworthy news on {topic}.\n"
        "2. Identify the target audience, considering their interests and pain points.\n"
        "3. Develop a detailed content outline including an introduction, key points, and a call to action.\n"
        "4. Include SEO keywords and relevant data or sources."
    ),
    expected_output="A comprehensive content plan document with an outline, audience analysis, and SEO keywords.",
    agent=planner,
)

# Task for the Writer: Draft the markdown article
write = Task(
    description=(
        "1. Use the content plan to craft a compelling blog post on {topic}.\n"
        "2. Incorporate SEO keywords naturally.\n"
        "3. Ensure sections/subtitles are properly named in an engaging manner.\n"
        "4. Proofread for grammatical errors and alignment with the brand's voice."
    ),
    expected_output="A well-written blog post in markdown format, ready for publication, with 2 or 3 paragraphs per section.",
    agent=writer,
)

# Task for the Editor: Final review and polishing
edit = Task(
    description="Proofread the given blog post for grammatical errors and alignment with the brand's voice.",
    expected_output="A polished, publication-ready blog post in markdown format.",
    agent=editor,
)

# --- 3. Crew Assembly and Execution ---

# Assemble the crew with a sequential process
crew = Crew(
    agents=[planner, writer, editor],
    tasks=[plan, write, edit],
    verbose=True
)

if __name__ == "__main__":
    print("🚀 CrewAI is starting the collaborative writing process...")
    # Define the topic and initiate the workflow
    result = crew.kickoff(inputs={"topic": "Artificial Intelligence in Healthcare"})
    
    print("\n\n########################")
    print("## FINAL ARTICLE OUTPUT ##")
    print("########################\n")
    print(result)