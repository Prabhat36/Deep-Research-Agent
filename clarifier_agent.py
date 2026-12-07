#imports
from pydantic import BaseModel, Field
from agents import Agent, Runner
import os
from dotenv import load_dotenv
import asyncio

load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")
HOW_MANY_Q = int(os.getenv("HOW_MANY_QUESTIONS", 2))

#instruction
INSTRUCTION = f""" You are a research assistant. Given a user's research query, ask {HOW_MANY_Q} short
# clarifying questions that would help produce a more focused, useful report.
# Consider things like: scope, time period, target audience, depth, and what the user
# will use the report for. Do not repeat information already in the query.
etc
"""
#classes for clarifing q (use base model, list, fields)
class ClasifyingQuestion(BaseModel):
    question: list[str] = Field(description="clasifying question to ask user")

#agent 

clarifier_agent = Agent(name="clarifier agent", instructions=INSTRUCTION, model=MODEL_NAME, output_type=ClasifyingQuestion)
#output



















# from pydantic import BaseModel, Field
# from agents import Agent
# import os
# from dotenv import load_dotenv
# load_dotenv(override=True)

# MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")
# HOW_MANY_QUESTIONS = int(os.getenv("HOW_MANY_QUESTIONS", 3))

# INSTRUCTIONS = f"""
# You are a research assistant. Given a user's research query, ask {HOW_MANY_QUESTIONS} short
# clarifying questions that would help produce a more focused, useful report.
# Consider things like: scope, time period, target audience, depth, and what the user
# will use the report for. Do not repeat information already in the query.
# """

# class ClarifyingQuestions(BaseModel):
#     questions: list[str] = Field(description="Clarifying questions to ask the user.")

# clarifier_agent = Agent(
#     name="Clarifier Agent",
#     instructions=INSTRUCTIONS,
#     model=MODEL_NAME,
#     output_type=ClarifyingQuestions,
# )