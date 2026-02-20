from utils.agent_runner import run_agent

PLANNER_PROMPT = """
You are a senior marketing strategist.

Convert the product idea into a campaign brief.

PRODUCT IDEA:
{idea}

OUTPUT FORMAT:

Product Summary:
Target Audience:
Core Problem:
Unique Selling Proposition:
Brand Tone:
Key Message:
Main Benefits (bullet points):
"""


def generate_brief(idea):
    return run_agent("Planner Agent", PLANNER_PROMPT.format(idea=idea))
