from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task

from src.components.tools import SearchTool


from dotenv import load_dotenv
load_dotenv()

@CrewBase
class ResearchCrew():
    """Industry Research Crew"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    llm = LLM(
            # model="bedrock/anthropic.claude-3-sonnet-20240229-v1:0"
            # model="bedrock/amazon.titan-text-express-v1"
            model="bedrock/amazon.titan-text-lite-v1"
        )

    @agent
    def search_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["search_agent"],
            verbose=True,
            tools=[SearchTool()],
            llm=self.llm
        )
    
    @agent
    def reporting_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["reporting_analyst"],
            verbose=True,
            llm=self.llm
        )
    
    @task
    def search_task(self) -> Task:
        return Task(
            config=self.tasks_config["search_task"]
        )
    
    @task
    def reporting_task(self) -> Task:
        return Task(
            config=self.tasks_config["reporting_task"],
            output_file="output_report.md"
        )
    
    @crew
    def crew(self) -> Crew:
        """Returns the Research crew"""

        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )


