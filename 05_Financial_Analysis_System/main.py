import os
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from crewai_tools import SerperDevTool, ScrapyTool
from dotenv import load_dotenv

# Load Environment Variables
load_dotenv()

# --- 1. Tool Definitions ---
search_tool = SerperDevTool()
scrape_tool = ScrapyTool()

# --- 2. Agent Definitions ---

# Data Analyst Agent: Monitors and analyzes market data
data_analyst_agent = Agent(
    role="Data Analyst",
    goal="Monitor and analyze market data in real-time to identify trends",
    backstory="Specializing in financial markets, you use statistical modeling "
              "and machine learning to provide crucial insights for trading decisions.",
    tools=[scrape_tool, search_tool],
    verbose=True
)

# Trading Strategy Agent: Develops strategies based on data
trading_strategy_agent = Agent(
    role="Trading Strategy Developer",
    goal="Develop and test various trading strategies based on data insights",
    backstory="Equipped with a deep understanding of financial markets and "
              "quantitative analysis, you devise strategies to maximize profit.",
    tools=[scrape_tool, search_tool],
    verbose=True
)

# Execution Agent: Plans trade execution
execution_agent = Agent(
    role="Trade Advisor",
    goal="Suggest optimal trade execution strategies based on approved plans",
    backstory="This agent specializes in analyzing the timing, price, and "
              "logistical details of potential trades for efficiency.",
    tools=[scrape_tool, search_tool],
    verbose=True
)

# Risk Management Agent: Evaluates potential risks
risk_management_agent = Agent(
    role="Risk Advisor",
    goal="Evaluate and provide insights on the risks associated with trading activities",
    backstory="Armed with a deep understanding of risk assessment models, "
              "you offer a detailed analysis of potential risks to ensure stability.",
    tools=[scrape_tool, search_tool],
    verbose=True
)

# --- 3. Task Definitions ---

data_analysis_task = Task(
    description="Continuously monitor and analyze market data for {stock_selection}.",
    expected_output="Insights and alerts about significant market opportunities or threats.",
    agent=data_analyst_agent
)

strategy_development_task = Task(
    description="Develop and refine trading strategies based on insights for {stock_selection}.",
    expected_output="A set of potential trading strategies for {stock_selection}.",
    agent=trading_strategy_agent
)

execution_planning_task = Task(
    description="Analyze approved trading strategies to determine the best execution methods.",
    expected_output="Detailed execution plans suggesting how and when to execute trades.",
    agent=execution_agent
)

risk_assessment_task = Task(
    description="Evaluate the risks associated with the proposed trading strategies.",
    expected_output="A comprehensive risk analysis report detailing potential risks.",
    agent=risk_management_agent
)

# --- 4. Crew Assembly with Hierarchical Process ---

# We define a Manager LLM to oversee the crew
manager_llm = ChatOpenAI(model="gpt-4o", temperature=0.7)

financial_trading_crew = Crew(
    agents=[data_analyst_agent, trading_strategy_agent, execution_agent, risk_management_agent],
    tasks=[data_analysis_task, strategy_development_task, execution_planning_task, risk_assessment_task],
    manager_llm=manager_llm,  # The manager orchestrates the workflow
    process=Process.hierarchical, # Enables manager-based delegation
    verbose=True
)

if __name__ == "__main__":
    print("🚀 Starting Financial Analysis Crew...")
    
    # Inputs for the financial scenario
    financial_trading_inputs = {
        "stock_selection": "AAPL",
        "initial_capital": "100000",
        "risk_tolerance": "Medium",
        "trading_strategy_preference": "Day Trading",
        "news_impact_consideration": "True"
    }
    
    result = financial_trading_crew.kickoff(inputs=financial_trading_inputs)
    
    print("\n\n############################")
    print("## FINAL FINANCIAL REPORT ##")
    print("############################\n")
    print(result)