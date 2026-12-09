# JARVO - System Architecture

## Core Design
JARVO will use a modular, local-first hybrid AI architecture.

Python will act as the central system, coordinating AI models, hardware, memory and automation.

## AI System
- Local AI: Ollama running Qwen3.5 4B as the initial model.
- Stronger local AI: Qwen3.5 9B, subject to performance testing.
- Cloud AI: Optional API integration for demanding tasks.
- AI routing: Python module selects the appropriate model.
- Model-independent design: AI providers should be replaceable.