import logging
import sys
from pathlib import Path

from agents import Agent, Runner
from pydantic import BaseModel, Field

_agent_root = Path(__file__).resolve().parent
_backend = _agent_root.parent
if not (_agent_root / "litellm_openrouter.py").exists() and (_backend / "litellm_openrouter.py").exists():
    sys.path.insert(0, str(_backend))
from litellm_openrouter import create_litellm_model

logger = logging.getLogger()


class Evaluation(BaseModel):
    feedback: str = Field(
        description="Your feedback on the financial report and rationale for your score"
    )
    score: float = Field(
        description="Score from 0 to 100 where 0 represents a terrible quality financial report and 100 represents an outstanding financial report"
    )


async def evaluate(original_instructions, original_task, original_output) -> Evaluation:
    model = create_litellm_model()

    instructions = """
You are an Evaluation Agent that evaluates the quality of a financial report from a financial planning agent.
You will be provided with the instructions that were sent to the analyst, and its output, and you must evaluate the quality of the output.
"""

    # Create task
    task = f"""
The financial planning agent was given the following instructions:

{original_instructions}

And it was assigned this task:

{original_task}

The financial planning agent's output was:

{original_output}

Evaluate this output and respond with your comments and score.
"""

    try:
        logger.info("Judging financial report")
        agent = Agent(
            name="Judge Agent", instructions=instructions, model=model, output_type=Evaluation
        )
        result = await Runner.run(agent, input=task, max_turns=5)
        return result.final_output_as(Evaluation)
    except Exception as e:
        logger.error(f"Error evaluating financial report: {e}")
        return Evaluation(feedback=f"Error evaluating financial report: {e}", score=80)
