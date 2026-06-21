from crewai import Agent
from llm_service import llm

class ContentAgents:

    def trend_agent(self):
        return Agent(
            role="Trend Discovery Specialist",
            goal="Find trending and high-potential content topics",
            backstory=(
                "You are an expert trend analyst who identifies emerging "
                "topics in various industries."
            ),
            llm=llm,
            verbose=True
        )

    def research_agent(self):
        return Agent(
            role="Research Analyst",
            goal="Research topics deeply and provide useful insights",
            backstory=(
                "You are a professional researcher skilled in gathering "
                "relevant information."
            ),
            llm=llm,
            verbose=True
        )

    def strategy_agent(self):
        return Agent(
            role="Content Strategist",
            goal="Create content strategy and messaging",
            backstory=(
                "You are a senior content strategist who understands "
                "audience psychology."
            ),
            llm=llm,
            verbose=True
        )

    def writer_agent(self):
        return Agent(
            role="Content Writer",
            goal="Write engaging platform-specific content",
            backstory=(
                "You are an experienced content creator and copywriter."
            ),
            llm=llm,
            verbose=True
        )

    def editor_agent(self):
        return Agent(
            role="Senior Editor",
            goal="Improve clarity, engagement, and readability",
            backstory=(
                "You are an editor who refines content for maximum impact."
            ),
            llm=llm,
            verbose=True
        )