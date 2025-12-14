from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import SerperDevTool

@CrewBase
class Slave2():
    """Slave2 crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @task
    def research_business_flow(self) -> Task:
        return Task(
            config=self.tasks_config['research_business_flow'], # type: ignore[index]
            tools=[SerperDevTool()],
        )

    @agent
    def business_research(self) -> Agent:
        return Agent(
            config=self.agents_config['business_research'], # type: ignore[index]
            verbose=True
        )


    @crew
    def crew(self) -> Crew:
        """Creates the Slave2 crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
