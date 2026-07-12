# Project 1 - Rule-Based AI Chatbot
### DecodeLabs AI Internship | Industrial Training Kit | Batch 2026

## Goal
Create a simple rule-based chatbot that responds to predefined user
inputs using if-else / dictionary logic, running in a continuous loop.

## Key Concepts Used
- **Input Loop**: `while True` continuous cycle
- **Sanitization**: `.lower().strip()` to normalize user input
- **Knowledge Base**: a dictionary of intents and responses
- **Fallback**: `.get()` method with a default response for unknown inputs
- **Exit Strategy**: `break` command to stop the loop cleanly

## How to Run
```bash
python chatbot.py
```

Type messages like `hello`, `how are you`, `help`, or `bye` to exit.

## Files
- `chatbot.py` – main chatbot program
