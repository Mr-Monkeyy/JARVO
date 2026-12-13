
# JARVO Engineering Log

A record of development sessions, experiments, testing and engineering decisions.

## 9 December 2026 — Project Setup

**Work completed:**
- Created the JARVO GitHub repository.
- Set up Python, Git and VS Code.
- Connected the local project to GitHub.
- Created the initial project folder structure.
- Roughly figured out local ai model stuff

JARVO — AI stack
Component	Decision
Main local AI	Qwen3.5 4B
Stronger local AI	Qwen3.5 9B, experimental
Local AI runtime	Ollama
Cloud AI	API-based, provider independent
Speech recognition	Whisper
Voice generation	Piper or alternative
Computer vision	OpenCV + vision models
Memory	SQLite
Main programming language	Python
AI routing	Custom Python module

## 9 December 2026 — Local AI Setup

**Work completed:**
- Created `documentation/ARCHITECTURE.md` to document JARVO's planned system architecture.
- Installed Ollama on Windows.
- Downloaded and configured Qwen 3.5 4B.
- Successfully tested local AI conversation through Ollama.
- Confirmed that the local model runs on the PC without requiring a cloud API.

**Outcome:**
JARVO now has a working local AI model available. The next milestone is connecting Ollama to the Python application through its local API.

**Next session:**
- Connect Python to Ollama.
- Integrate the model into JARVO's existing `main.py`.
- Test AI responses through JARVO's own interface.