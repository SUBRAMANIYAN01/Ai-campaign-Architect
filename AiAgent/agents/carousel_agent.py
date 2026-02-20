from utils.agent_runner import run_agent

CAROUSEL_PROMPT = """
You are a LinkedIn content expert.

Create a 5-slide LinkedIn carousel image.

CAMPAIGN BRIEF:
{brief}

FORMAT:

Slide 1 Title:
Slide 1 Caption:

Slide 2 Title:
Slide 2 Caption:

Slide 3 Title:
Slide 3 Caption:

Slide 4 Title:
Slide 4 Caption:

Slide 5 Title:
Slide 5 Caption:
"""



def generate_carousel(brief):
    return run_agent("Carousel Agent", CAROUSEL_PROMPT.format(brief=brief))
