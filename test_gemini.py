
from gemini_service import generate_answer

context = """
Artificial Intelligence is a branch of computer science.
It focuses on creating machines that can perform tasks
that normally require human intelligence.
"""

question = "What is Artificial Intelligence?"

answer = generate_answer(question, context)

print("\nGemini Answer:")
print(answer)
