from utils.agent_runner import run_agent

VIDEO_PROMPT = """
You are a video ad director.

Create a 60-second promotional video script.

CAMPAIGN BRIEF:
{brief}

Include voiceover + scene descriptions.
"""

def generate_video_script(brief):
    return run_agent("Video Script Agent", VIDEO_PROMPT.format(brief=brief))
