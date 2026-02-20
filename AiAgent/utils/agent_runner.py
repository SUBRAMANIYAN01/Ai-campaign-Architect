from utils.llm import ask_llm

def run_agent(agent_name, prompt):
    print(f"\n🤖 Running {agent_name}...")
    result = ask_llm(prompt)
    print(f"✅ {agent_name} completed")
    return result
