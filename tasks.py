from crewai import Task

class ContentTasks:

    def trend_task(self, agent, category):
        return Task(
            description=f"""
            Find the top 5 trending topics in {category}.

            Return:
            - Topic
            - Why it is trending
            - Opportunity score
            """,
            expected_output="List of trending topics",
            agent=agent
        )

    def research_task(self, agent):
        return Task(
            description="""
            Research the most promising topic identified earlier.

            Provide:
            - Key insights
            - Important facts
            - Challenges
            - Opportunities
            """,
            expected_output="Detailed topic research",
            agent=agent
        )

    def strategy_task(self, agent, platform):
        return Task(
            description=f"""
            Create a content strategy for {platform}.

            Include:
            - Target audience
            - Hook
            - CTA
            - Content angle
            """,
            expected_output="Content strategy",
            agent=agent
        )

    def writer_task(self, agent, platform):
        return Task(
            description=f"""
            Create a complete {platform} post.

            Include:
            - Hook
            - Main content
            - CTA
            """,
            expected_output="Platform-ready content",
            agent=agent
        )

    def editor_task(self, agent):
        return Task(
            description="""
            Improve readability,
            engagement,
            clarity,
            and grammar.
            """,
            expected_output="Final polished content",
            agent=agent
        )