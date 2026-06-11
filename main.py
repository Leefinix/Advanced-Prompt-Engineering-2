from groq import generate_response

import time

def temperature_prompt_activity():
    print("=" * 70)
    print("ADVANCED PROMPT ENGINEERING: TEMPERATURE + INSTRUCTIONS")
    print("=" * 70)
    
    print("\nPART 1: TEMPERATURE EXPLORATION")
    base = input("Enter a creative prompt: ").strip()

    for t, label in [(0.1, "Low (0.1) - Deterministic"), (0.5, "Medium (0.5) - Balanced"), (1.0, "High (1.0) - Creative")]:
        print(f"\n--- {label} ---")
        print(generate_response(base, temperature=t, max_tokens=512))
        time.sleep(1)

    print("\nPART 2: INSTRUCTION-BASED PROMPTS")
    topic = input("\nChoose a topic (e.g., climate change, space exploration): ").strip()
    prompts = [
        f"Summarize key facts about {topic} in 3-4 sentences.",
        f"Explain the importance of {topic} in simple terms for a 10-year-old.",
        f"Write a pro/con list about {topic} .",
        f"Create a fictional news headline from 2050 about {topic} ."
    ]
    for i, p in enumerate(prompts, 1):
        print(f"\n--- Prompt {i} ---")
        print(generate_response(p, temperature=0.7, max_tokens=512))
        time.sleep(1)

    print("\nPART 3: YOUR OWN INSTRUCTION PROMPT")
    custom = input("\nEnter your own instruction-based prompt: ").strip()
    try:
        temp = float(input("Enter a temperature (0.1 to 1.0): ").strip())
        if not  (0.1 <= temp <= 1.0):
            raise ValueError
    except ValueError:
        print("Invalid temperature. Using default (0.7).")
        temp = 0.7 

    print(f"\n---YOUR PROMPT @ TEMP {temp} ---")
    print(generate_response(custom, temperature=temp, max_tokens=512))

    print("\nREFLECTION:")
    print("1) What changed when prompts became more specific?")
    print("2) What improved when contexts was added?")
    print("3) Which prompt felt most useful and why?")
    print("\nCHALLENGE: Create a prompt chain:")
    print("Generate Content -> Rewrite with constraints -> create a sequel (try different temperatures).")

def pseudo_stream(text, delay=0.013):
    for ch in text:
        print(ch , end='', flush=True)
        time.sleep(delay)
    print()

def bonus_stream():
    choice = input("\nDo you want to see streaming like output? (y/n): ").strip().lower()
    if choice == "y":
        p = input("Enter a prompt: ").strip()
        out = generate_response(p, temperature = 0.7, max_tokens=512)
        pseudo_stream(out)

if __name__ == "__main__":
    temperature_prompt_activity()
    bonus_stream()