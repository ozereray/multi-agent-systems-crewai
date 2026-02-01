import os
from datetime import datetime
from crewai import Agent, Task, Crew
from crewai_tools import SerperDevTool, ScrapyTool
from pydantic import BaseModel
from dotenv import load_dotenv

# Load Environment Variables
load_dotenv()

# --- 1. Structured Output Definition ---

# Define a Pydantic model for structured venue details
class VenueDetails(BaseModel):
    name: str
    address: str
    capacity: int
    booking_status: str

# --- 2. Tool Definitions ---

search_tool = SerperDevTool()
scrape_tool = ScrapyTool()

# --- 3. Agent Definitions ---

# Venue Coordinator: Finds and books the location
venue_coordinator = Agent(
    role="Venue Coordinator",
    goal="Identify and book an appropriate venue based on event requirements",
    backstory=(
        "With a keen sense of space and an understanding of event logistics, "
        "you excel at finding and securing the perfect venue that fits the "
        "event's theme, size, and budget constraints."
    ),
    tools=[search_tool, scrape_tool],
    verbose=True
)

# Logistics Manager: Handles catering and equipment
logistics_manager = Agent(
    role="Logistics Manager",
    goal="Manage all logistics for the event including catering and equipment",
    backstory=(
        "Organized and detail-oriented, you ensure every logistical aspect of "
        "the event, from catering to equipment setup, is flawlessly executed "
        "to create a seamless experience."
    ),
    tools=[search_tool, scrape_tool],
    verbose=True
)

# Marketing Agent: Promotes the event
marketing_communications_agent = Agent(
    role="Marketing and Communications Agent",
    goal="Effectively market the event and communicate with participants",
    backstory=(
        "Creative and communicative, you craft compelling messages and "
        "engagement strategies to maximize event exposure and participation."
    ),
    tools=[search_tool, scrape_tool],
    verbose=True
)

# --- 4. Task Definitions ---

# Venue Task: Includes human-in-the-loop and structured output
venue_task = Task(
    description="Find a venue in {event_city} that meets criteria for {event_topic}.",
    expected_output="All the venue details specifically chosen, formatted in JSON.",
    human_input=True,  # Human must approve the found venue
    output_json=VenueDetails,
    output_file="venue_details.json",
    agent=venue_coordinator
)

# Logistics Task: Includes human-in-the-loop
logistics_task = Task(
    description="Coordinate catering and equipment for the event at the chosen venue.",
    expected_output="A detailed plan for catering and equipment setup.",
    human_input=True,  # Human must approve the logistics plan
    agent=logistics_manager
)

# Marketing Task: Runs asynchronously
marketing_task = Task(
    description="Promote the {event_topic} to potential attendees.",
    expected_output="A report on marketing activities and engagement strategy.",
    async_execution=True,  # Runs in parallel with other tasks
    output_file="marketing_report.md",
    agent=marketing_communications_agent
)

# --- 5. Crew Assembly and Execution ---

event_management_crew = Crew(
    agents=[venue_coordinator, logistics_manager, marketing_communications_agent],
    tasks=[venue_task, logistics_task, marketing_task],
    verbose=True
)

if __name__ == "__main__":
    print("🚀 Starting Automated Event Planning...")
    
    # Event input data
    event_details = {
        "event_topic": "Tech Innovation Conference",
        "event_description": "A gathering of tech innovators and industry leaders to explore future technologies.",
        "event_city": "San Francisco",
        "tentative_date": "2024-10-15",
        "expected_participants": 500,
        "budget": 20000,
        "venue_type": "Conference Hall"
    }
    
    result = event_management_crew.kickoff(inputs=event_details)
    
    print("\n\n##########################")
    print("## EVENT PLANNING RESULT ##")
    print("##########################\n")
    print(result)