import os
from crewai import Agent, Task, Crew
from crewai_tools import (
    FileReadTool, 
    ScrapyTool, 
    SerperDevTool, 
    MDXSearchTool
)
from dotenv import load_dotenv

# Load Environment Variables
load_dotenv()

# --- 1. Tool Definitions ---

# Search and Scrape tools for market research
search_tool = SerperDevTool()
scrape_tool = ScrapyTool()
read_resume = FileReadTool(file_path='./fake_resume.md')

# Semantic Search Tool to query the resume specifically
semantic_search_resume = MDXSearchTool(mdx='./fake_resume.md')

# --- 2. Agent Definitions ---

# Researcher: Analyzes job postings
researcher = Agent(
    role="Tech Job Researcher",
    goal="Make sure to do amazing analysis on job posting to help job applicants",
    backstory=(
        "As a Job Researcher, your prowess in navigating and extracting critical "
        "insights from job postings is unmatched. Your skills help pinpoint the "
        "necessary qualifications and skills sought by employers."
    ),
    tools=[scrape_tool, search_tool],
    verbose=True
)

# Profiler: Analyzes the candidate's background
profiler = Agent(
    role="Personal Profiler for Engineers",
    goal="Do incredible research on job applicants to help them stand out",
    backstory=(
        "Equipped with analytical prowess, you dissect and synthesize information "
        "from diverse sources to craft comprehensive personal profiles."
    ),
    tools=[scrape_tool, search_tool, read_resume, semantic_search_resume],
    verbose=True
)

# Resume Strategist: Tailors the resume
resume_strategist = Agent(
    role="Resume Strategist for Engineers",
    goal="Find all the best ways to make a resume stand out in the job market",
    backstory=(
        "With a strategic mind and an eye for detail, you excel at refining "
        "resumes to highlight the most relevant skills and experiences."
    ),
    tools=[scrape_tool, search_tool, read_resume, semantic_search_resume],
    verbose=True
)

# Interview Preparer: Creates talking points
interview_preparer = Agent(
    role="Engineering Interview Preparer",
    goal="Create interview questions and talking points based on the tailored resume",
    backstory=(
        "Your role is crucial in anticipating the dynamics of interviews. "
        "You prepare candidates for success by formulating key questions."
    ),
    tools=[scrape_tool, search_tool, read_resume, semantic_search_resume],
    verbose=True
)

# --- 3. Task Definitions ---

# Task 1: Extract requirements from URL
research_task = Task(
    description="Analyze the job posting URL provided ({job_posting_url}) to extract key requirements.",
    expected_output="A structured list of job requirements, skills, and qualifications.",
    agent=researcher,
    async_execution=True # Can run in parallel with profiling
)

# Task 2: Profile the candidate
profile_task = Task(
    description="Compile a detailed personal and professional profile using the GitHub ({github_url}) and resume.",
    expected_output="A comprehensive profile document including skills and interests.",
    agent=profiler,
    async_execution=True
)

# Task 3: Tailor the Resume
resume_strategy_task = Task(
    description="Using the profile and requirements, tailor the resume to highlight the best match.",
    expected_output="An updated resume that effectively highlights the candidate's match for the job.",
    output_file="tailored_resume.md",
    context=[research_task, profile_task], # Depends on the first two tasks
    agent=resume_strategist
)

# Task 4: Interview Prep
interview_preparation_task = Task(
    description="Create potential interview questions based on the tailored resume and job requirements.",
    expected_output="A document containing key interview questions and talking points.",
    output_file="interview_materials.md",
    context=[research_task, profile_task, resume_strategy_task],
    agent=interview_preparer
)

# --- 4. Crew Assembly ---

job_application_crew = Crew(
    agents=[researcher, profiler, resume_strategist, interview_preparer],
    tasks=[research_task, profile_task, resume_strategy_task, interview_preparation_task],
    verbose=True
)

if __name__ == "__main__":
    job_inputs = {
        "job_posting_url": "https://jobs.lever.co/AIGeneratedLink",
        "github_url": "https://github.com/joaomoura",
        "personal_writeup": "I am an experienced AI Engineer with a background in multi-agent systems."
    }
    
    result = job_application_crew.kickoff(inputs=job_inputs)
    print("\n\n########################")
    print("## APPLICATION READY ##")
    print("########################\n")
    print(result)