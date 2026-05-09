import os
import subprocess
import re
from langchain_ollama import OllamaLLM
from dev_tool import execute_git_workflow

print("Booting FRIDAY Command & Control Protocol...\n")
friday_brain = OllamaLLM(model="llama3")

# Upgraded System Prompt# Upgraded System Prompt with Windows Context
chat_history = """System: You are FRIDAY, an expert AI assistant helping build the ARKA infrastructure project. 
You are operating on a Windows machine. ALWAYS provide standard Windows cmd commands (e.g., use 'dir' instead of 'ls', 'type' instead of 'cat', etc.).
If the user asks you to perform an action that requires a terminal command, provide a brief explanation, and then output the EXACT command wrapped in triple backticks on its own line.
Example: 
```dir```
Be concise and highly capable.
"""

IGNORE_DIRS = ['.git', '.venv', 'node_modules', '__pycache__', '.next']

def map_architecture(path):
    structure = []
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        level = root.replace(path, '').count(os.sep)
        indent = ' ' * 4 * (level)
        structure.append(f"{indent}{os.path.basename(root)}/")
        subindent = ' ' * 4 * (level + 1)
        for f in files:
            if not f.endswith(('.pyc', '.png', '.jpg', '.ico')): 
                structure.append(f"{subindent}{f}")
    return "\n".join(structure[:150]) 

print("FRIDAY is online. Type 'exit' to shut down.")
print("-" * 50)
while True:
    user_input = input("\nYou: ")
    
    # 1. Check for shutdown
    if user_input.lower() in ['quit', 'exit', 'exit()']:
        print("FRIDAY: Shutting down. Keep up the momentum on ARKA, sir.")
        break
        
    # --- NEW MULTI-REPO GIT TRIGGER ---
    elif "push arka" in user_input.lower():
        print("FRIDAY: On it. Accessing the ARKA infrastructure repository...")
        result = execute_git_workflow("arka", friday_brain) 
        print(f"FRIDAY: {result}")
        continue 
        
    elif "push friday" in user_input.lower() or "update your code" in user_input.lower():
        print("FRIDAY: Understood. Updating my own core protocols...")
        result = execute_git_workflow("friday", friday_brain)
        print(f"FRIDAY: {result}")
        continue 
    # ----------------------------------
        
    # 3. Standard Chat fallback
    else:
        # Pass the prompt to Llama 3
        print("FRIDAY is thinking...")
        full_prompt = chat_history + f"\nUser: {user_input}\nFRIDAY:"
        response = friday_brain.invoke(full_prompt)
        print(f"\nFRIDAY: {response.strip()}")
while True:
    user_input = input("\nYou: ")
    
    if user_input.lower() in ['exit', 'quit']:
        print("FRIDAY: Shutting down. Keep up the momentum on ARKA, sir.")
        break
    
    # 1. Directory Scanner
    if os.path.isdir(user_input):
        print(f"FRIDAY: [Scanning directory tree: {user_input} ...]")
        folder_map = map_architecture(user_input)
        prompt = f"{chat_history}\nUser wants an architectural review of this structure:\n{folder_map}\nFRIDAY:"
    
    # 2. File Reader
    elif os.path.isfile(user_input):
        print(f"FRIDAY: [Reading file: {user_input}...]")
        with open(user_input, 'r', encoding='utf-8', errors='ignore') as file:
            content = file.read()
        prompt = f"{chat_history}\nUser wants you to review this specific file:\n{content}\nFRIDAY:"
        
    # 3. Normal Chat / Command Request
    else:
        prompt = f"{chat_history}\nUser: {user_input}\nFRIDAY:"
    
    # Get response from FRIDAY
    response = friday_brain.invoke(prompt)
    print(f"\nFRIDAY: {response}")
    
    # Save to history
    chat_history += f"\nUser: {user_input}\nFRIDAY: {response}"

    # 4. Command Execution Engine (The "Hands")
    # Use regex to find any code blocks wrapped in triple backticks
    commands = re.findall(r'```(.*?)```', response, re.DOTALL)
    
    for cmd in commands:
        cmd = cmd.strip()
        # The Human-in-the-Loop check
        confirm = input(f"\n[SYSTEM: Allow FRIDAY to execute `{cmd}`? (y/n)]: ")
        if confirm.lower() == 'y':
            print(f"FRIDAY: Executing...\n")
            try:
                # Run the command and print the output
                result = subprocess.run(cmd, shell=True, text=True, capture_output=True)
                if result.stdout:
                    print(result.stdout)
                if result.stderr:
                    print(result.stderr)
                
                # Tell FRIDAY what happened so she knows the result
                chat_history += f"\nSystem: Command `{cmd}` executed successfully."
            except Exception as e:
                print(f"Error executing command: {e}")
        else:
            print("FRIDAY: Command execution aborted.")
