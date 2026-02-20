from utils.agent_runner import run_agent


STRATEGY_PROMPT = """
You are a senior digital marketing strategist.

Using this campaign brief, create a campaign strategy.

CAMPAIGN BRIEF:
{brief}

Include:
1. Target Audience Deep Dive
2. Value Proposition
3. Messaging Pillars
4. Launch Plan
5. Marketing Channels
"""

def generate_strategy(brief):
    return run_agent("Strategy Agent", STRATEGY_PROMPT.format(brief=brief))
