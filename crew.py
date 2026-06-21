from crewai import Crew, Process

from agents import ContentAgents
from tasks import ContentTasks

class ContentCrew:

    def run(
        self,
        category,
        platform
    ):

        agents = ContentAgents()
        tasks = ContentTasks()

        trend_agent = agents.trend_agent()
        research_agent = agents.research_agent()
        strategy_agent = agents.strategy_agent()
        writer_agent = agents.writer_agent()
        editor_agent = agents.editor_agent()

        trend_task = tasks.trend_task(
            trend_agent,
            category
        )

        research_task = tasks.research_task(
            research_agent
        )

        strategy_task = tasks.strategy_task(
            strategy_agent,
            platform
        )

        writer_task = tasks.writer_task(
            writer_agent,
            platform
        )

        editor_task = tasks.editor_task(
            editor_agent
        )

        crew = Crew(
            agents=[
                trend_agent,
                research_agent,
                strategy_agent,
                writer_agent,
                editor_agent
            ],
            tasks=[
                trend_task,
                research_task,
                strategy_task,
                writer_task,
                editor_task
            ],
            process=Process.sequential,
            verbose=True
        )

        result = crew.kickoff()

        return result