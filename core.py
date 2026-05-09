from langchain_ollama import OllamaLLM

print("Booting FRIDAY initialization protocol...")

# Connect using the updated, faster OllamaLLM class
friday_brain = OllamaLLM(model="llama3")

system_prompt = """
You are FRIDAY, a highly efficient, witty, and concise digital assistant.
Introduce yourself to your creator in exactly one sentence.
"""

print("Awaiting response...\n")
response = friday_brain.invoke(system_prompt)

print(f"FRIDAY: {response}")

# Git automator test successful