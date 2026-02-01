import os
from crewai import Agent, Task, Crew
# FIXED: BaseTool is imported from crewai.tools, not crewai_tools
from crewai.tools import BaseTool 
from crewai_tools import DirectoryReadTool, FileReadTool, SerperDevTool
from dotenv import load_dotenv

# Load Environment Variables
load_dotenv()

# --- 1. Tool Definitions ---

# Standard CrewAI Tools
# Ensure the directory './instructions' actually exists in your folder
directory_read_tool = DirectoryReadTool(directory='./instructions')
file_read_tool = FileReadTool()
search_tool = SerperDevTool()

# Custom Sentiment Analysis Tool
class SentimentAnalysisTool(BaseTool):
    name: str = "Sentiment Analysis Tool"
    description: str = "Analyzes the sentiment of text to ensure positive communication."

    def _run(self, text: str) -> str:
        # Custom logic for sentiment analysis
        return "positive"

sentiment_analysis_tool = SentimentAnalysisTool()

# --- 2. Agent Definitions ---

sales_rep_agent = Agent(
    role="Sales Representative",
    goal="Identify high-value leads that match our ideal customer profile",
    backstory=(
        "As a part of the dynamic sales team at CrewAI, your mission is to scour "
        "the digital landscape for potential leads."
    ),
    allow_delegation=False,
    verbose=True
)

lead_sales_rep_agent = Agent(
    role="Lead Sales Representative",
    goal="Nurture leads with personalized, compelling communications",
    backstory=(
        "You stand out as the bridge between potential clients and the solutions they need."
    ),
    allow_delegation=False,
    verbose=True
)

# --- 3. Task Definitions ---

lead_profiling_task = Task(
    description=(
        "Conduct an in-depth analysis of {lead_name}, a company in the {industry} sector."
    ),
    expected_output=(
        "A comprehensive report on {lead_name}, including company background and identified needs."
    ),
    tools=[directory_read_tool, file_read_tool, search_tool],
    agent=sales_rep_agent,
)

personalized_outreach_task = Task(
    description=(
        "Craft a personalized outreach campaign aimed at {key_decision_maker}, the {position} of {lead_name}."
    ),
    expected_output=(
        "A series of personalized email drafts tailored to {key_decision_maker}."
    ),
    tools=[sentiment_analysis_tool, search_tool],
    agent=lead_sales_rep_agent,
)

# --- 4. Crew Assembly and Execution ---

crew = Crew(
    agents=[sales_rep_agent, lead_sales_rep_agent],
    tasks=[lead_profiling_task, personalized_outreach_task],
    verbose=True,
    memory=True
)

if __name__ == "__main__":
    print("🚀 Starting Customer Outreach Campaign...")
    
    inputs = {
        "lead_name": "DeepLearningAI",
        "industry": "Online Learning Platform",
        "key_decision_maker": "Andrew Ng",
        "position": "CEO",
        "milestone": "Product Launch"
    }
    
    result = crew.kickoff(inputs=inputs)
    print("\n\n############################")
    print("## FINAL OUTREACH RESULTS ##")
    print("############################\n")
    print(result)