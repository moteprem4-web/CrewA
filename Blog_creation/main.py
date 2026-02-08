from dotenv import load_dotenv
load_dotenv()
from bolg_creation.crew import bolg_creation

def run():
    inputs = {
        "topic": "AI Agents in coding"
    }

    try:
        bolg_creation().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")
