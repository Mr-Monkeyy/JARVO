# jarvo
## A Local-First AI-Powered Workstation

**Central AI assistant:** jarvo  
**Project type:** Software, AI, electronics and embedded systems  
**Development status:** Planning and initial hardware investigation  
**Developer:** Individual engineering project

---

# 1. Project Overview

jarvo is a personal AI-powered workstation system designed to connect a computer, artificial intelligence, voice interaction, custom electronics, automation and the surrounding workspace into one integrated experience.

At the centre of jarvo is jarvo, an intelligent assistant that can understand natural language, remember useful information, interact with approved computer functions, manage different work environments and communicate with connected hardware.

The goal is to create something much more capable than a conventional chatbot. jarvo should understand what I am working on, help organise my environment, retrieve relevant project information and interact with the physical workstation.

The system will prioritise local processing on my computer to improve privacy, reduce ongoing costs and allow core functions to work without an internet connection. Cloud services can be used selectively for tasks that need additional computing power or external information.

jarvo will be developed as a modular engineering project, combining software development, AI integration, computer vision, electronics, PCB design and embedded programming.

# 2. The Intended Experience

The ultimate goal is for the workstation to feel like one connected intelligent environment.

## 2.1 Arrival and Presence Detection

When I approach my workstation:

- A connected camera or sensor detects my presence.
- The system can identify an enrolled user where technically supported and appropriately secured.
- jarvo becomes available and can greet me.
- The workstation displays its current status.
- The assistant can respond to a wake phrase or voice command.

An Xbox 360 Kinect is planned for initial experimentation with presence detection and computer vision. Secure Windows authentication will remain separate unless a supported integration is established.

## 2.2 Natural Voice Interaction

jarvo should support natural spoken conversations.

Planned capabilities:
- Custom wake phrase.
- Speech-to-text.
- Text-to-speech.
- Custom assistant voice.
- Natural language understanding.
- Tool and function execution.
- Listening, thinking, speaking and idle states.
- Spoken responses and visual feedback.

The assistant should have a consistent personality: professional, capable and slightly witty, without becoming distracting.

## 2.3 Proactive Assistance

jarvo should not only wait for commands. It should be capable of offering useful reminders and suggestions when appropriate.

Examples:
- Reminding me about a scheduled task.
- Notifying me when a planned activity is approaching.
- Offering a reminder if I have enabled a study focus session.
- Showing relevant project updates.
- Providing contextual suggestions.

Proactive features must be configurable. The system should not constantly interrupt, monitor personal activity without permission or become annoying.

## 2.4 Work Modes

jarvo will have several configurable modes. These are different workstation configurations controlled by the same assistant.

### Study Mode
- Opens selected school applications and documents.
- Displays relevant tasks and calendar events.
- Activates focus settings.
- Minimises selected distractions.
- Changes workstation lighting and wallpaper.
- Supports optional study reminders.

### Engineering Mode
- Opens development tools, terminals and engineering applications.
- Displays current engineering projects.
- Provides access to hardware documentation.
- Helps identify electronic components through computer vision.
- Retrieves previous project decisions and notes.

### Business Mode
- Opens business-related applications and documents.
- Displays relevant tasks and reminders.
- Provides access to business project information.

### Gaming Mode
- Opens selected games and launchers.
- Displays PC performance information.
- Changes lighting and workstation settings.

### Personal Mode
- Provides everyday assistant functionality.
- Supports notes, reminders, calendar access and general PC control.

Modes should be editable and configurable rather than hard-coded permanently.

# 3. Artificial Intelligence Core

The AI Core is the central intelligence of jarvo.

It will coordinate the different modules and determine how to respond to commands.

Planned capabilities:
- Natural language processing.
- Understanding user intent.
- Context-aware responses.
- Tool and function calling.
- Access to approved system modules.
- Awareness of the active workstation mode.
- Local AI model integration.
- Optional cloud AI integration.

The system should use local AI models wherever practical. More demanding tasks can use cloud services when necessary.

My current PC specifications are:

- AMD Ryzen 5 5600.
- NVIDIA RTX 4060 with 8 GB VRAM.
- 16 GB DDR4 RAM.

The local model and its performance requirements will need to be tested against this hardware.

# 4. Memory and Knowledge System

jarvo should be able to remember useful information across sessions.

The memory system should support:
- Personal preferences and settings.
- Projects and their progress.
- Engineering notes.
- Previous decisions.
- Tasks and reminders.
- Important documents.
- Searchable conversation and project context.

For example, I should be able to ask:

"What did we change in revision two of the macro pad PCB?"

jarvo should retrieve the relevant engineering notes rather than relying on me to remember everything.

A local database such as SQLite is a potential starting point.

# 5. Computer Automation

jarvo should be able to interact with my computer through a controlled automation system.

Potential actions:
- Launch applications.
- Open websites.
- Open specific files and folders.
- Change approved system settings.
- Control media and volume.
- Switch between workstation modes.
- Manage selected windows.
- Launch predefined workflows.
- Display system performance information.

Automation should use defined permissions. Actions that could delete data, overwrite files, close unsaved work or make significant changes should require confirmation.

# 6. Computer Vision and Kinect Integration

The project will experiment with an Xbox 360 Kinect Model 1414 connected to the PC.

Potential uses:
- Presence detection.
- Basic user recognition experiments.
- Gesture detection.
- Motion tracking.
- Camera input.
- Object recognition.

A key experiment is determining whether the Kinect can be connected to the computer and used reliably with the required drivers and software.

For electronic component identification, a separate close-up camera may eventually be needed because a Kinect is not necessarily suitable for inspecting small components.

In Engineering Mode, I want to be able to show jarvo an electronic component and ask questions such as:

"What is this component?"

Or:

"Can you identify the resistor value?"

The vision module should analyse the image and, where appropriate, retrieve additional information or datasheets. Results must be treated as estimates when the image is unclear.

# 7. Custom Electronics and Macro Pad

A major part of jarvo will be developing custom physical hardware.

The first planned electronics project is a custom macro pad.

Potential features:
- Programmable buttons.
- Rotary encoder.
- Small OLED display.
- RGB lighting.
- Mode switching.
- Volume control.
- Custom shortcuts.
- jarvo interaction.
- Hardware status information.

An ESP32 or another suitable microcontroller could handle the firmware and communication with the main computer.

I intend to design a custom PCB rather than relying entirely on prebuilt hardware.

The macro pad should communicate with the central jarvo system so that its functions can change depending on the active mode.

# 8. Smart Workspace and Lighting

jarvo should eventually control parts of the physical workstation.

Planned features:
- Controllable LED strips.
- Custom lighting scenes.
- Mode-specific colours.
- Status indicators.
- Notifications through lighting.
- Integration with the assistant.

For example:
- Study Mode could use a calm lighting scene.
- Engineering Mode could use a different colour.
- Gaming Mode could activate a more dynamic scene.

The lighting system should be controllable through both voice commands and physical controls.

# 9. Animated Assistant Display and Hologram Concept

I want jarvo to have a physical visual presence.

One planned component is a small programmable display that shows an animated robotic face.

Possible animations:
- Idle.
- Listening.
- Thinking.
- Speaking.
- Notifications.

The face should be able to synchronise its mouth animation with jarvo's speech.

A separate experimental project is a small Pepper's Ghost-style display that creates a hologram-like visual effect using a screen and reflective material.

These visual components should connect to the central system but can be developed separately.

# 10. Desktop and Mobile Interface

jarvo will have a central desktop interface.

The dashboard should provide:
- Assistant status.
- Current mode.
- Connected hardware status.
- Tasks and reminders.
- Project information.
- System monitoring.
- Lighting controls.
- Memory and notes.
- Settings.
- Action history.

A companion mobile interface is also planned.

The mobile version should eventually allow:
- Sending commands to jarvo.
- Viewing reminders.
- Accessing selected notes.
- Checking project information.
- Controlling approved workstation functions.
- Receiving optional notifications.

Mobile connectivity must be designed securely. Remote access should not expose the PC or its services unnecessarily.

# 11. External Integrations

jarvo should be able to connect to selected external services.

Potential integrations:
- Google Calendar.
- Web search.
- Image search.
- Cloud AI services.
- Other useful APIs.

The assistant should use external services only when required and make it clear when a task is being processed locally or through a cloud service.

# 12. Security and Privacy

Security is an important design requirement.

No system can honestly be described as completely unhackable. jarvo should instead be designed to minimise unnecessary exposure and protect personal information.

Planned principles:
- Local-first processing.
- Encrypted storage where appropriate.
- Secure authentication.
- Restricted permissions.
- No unnecessary public network exposure.
- Secure mobile communication.
- Protected API keys and credentials.
- Confirmation before sensitive actions.
- Logs of important automated actions.
- Clear control over camera and microphone access.

The assistant should only access the information and functions required for its tasks.

# 13. System Architecture

jarvo will use a modular architecture.

The central jarvo Core will coordinate communication between the different components.

Planned modules:

1. AI Core.
2. Voice System.
3. Memory System.
4. Computer Automation.
5. Work Modes.
6. Computer Vision.
7. Hardware Communication.
8. Smart Lighting.
9. Desktop Dashboard.
10. Mobile Interface.
11. Animated Assistant Display.
12. Calendar and External Integrations.
13. Security and Permissions.

Modules should communicate through defined interfaces, APIs or events rather than being tightly coupled.

This will allow individual components to be developed, tested and improved without rewriting the entire system.

# 14. Potential Technology Stack

These are initial candidates, not final decisions.

| Area | Potential technology |
|---|---|
| Main backend | Python |
| Local AI | Ollama / llama.cpp |
| Database | SQLite |
| Desktop interface | Web technologies |
| Mobile interface | Responsive web app initially |
| Speech recognition | Local speech-to-text |
| Voice output | Local text-to-speech |
| Computer vision | OpenCV and suitable vision models |
| Hardware firmware | C/C++ |
| Microcontroller | ESP32 |
| PCB design | KiCad |
| Version control | Git and GitHub |
| External integrations | APIs |

Technology choices will be made after testing compatibility, performance, cost and practical requirements.

# 15. Development Roadmap

## Phase 1 — Foundation
- Create GitHub repository.
- Establish project documentation.
- Set up development environment.
- Design the central architecture.
- Create the initial jarvo Core.
- Test local AI models.
- Establish basic communication between modules.

## Phase 2 — Voice and AI
- Implement speech recognition.
- Implement text-to-speech.
- Add wake phrase support.
- Connect the AI Core to approved functions.
- Add permissions and action logging.

## Phase 3 — Memory and Work Modes
- Implement persistent memory.
- Add project and task storage.
- Create Study, Engineering, Business, Gaming and Personal modes.
- Add configurable application workflows.

## Phase 4 — Computer Automation
- Implement application launching.
- Add file and website access.
- Add approved system controls.
- Build safe automation workflows.

## Phase 5 — Kinect and Vision
- Obtain the appropriate Kinect connection hardware.
- Test connectivity and drivers.
- Experiment with camera input.
- Test presence and gesture detection.
- Explore component identification.

## Phase 6 — Custom Electronics
- Design the macro pad.
- Select a microcontroller.
- Develop firmware.
- Create the PCB.
- Assemble and test the hardware.
- Connect it to jarvo.

## Phase 7 — Smart Workspace
- Integrate controllable lighting.
- Develop lighting scenes.
- Connect lighting to workstation modes.
- Build the animated assistant display.

## Phase 8 — Desktop and Mobile
- Develop the main dashboard.
- Add system status and settings.
- Add mobile connectivity.
- Integrate Google Calendar.
- Implement optional notifications.

## Phase 9 — Testing and Refinement
- Test offline operation.
- Measure response times.
- Test hardware reconnection.
- Test automation reliability.
- Review security.
- Improve documentation.
- Record completed features and known limitations.

# 16. Engineering Documentation

The project will be documented on GitHub.

Planned repository structure:

- README.md — Project overview and setup.
- ARCHITECTURE.md — System design.
- ROADMAP.md — Development stages.
- ENGINEERING_LOG.md — Work sessions and progress.
- HARDWARE.md — Components and hardware information.
- SOFTWARE.md — Software modules and dependencies.
- DECISIONS.md — Important technical decisions.
- TESTING.md — Experiments and results.
- /software — Main application source code.
- /firmware — Microcontroller firmware.
- /hardware — Schematics, PCB files and hardware designs.
- /assets — Project photos, diagrams and demonstrations.

Every development session should be recorded with:
- Date.
- Actual time spent.
- What was attempted.
- What was completed.
- Problems encountered.
- Test results.
- Photos, code commits or other evidence.
- Next steps.

The documentation will record genuine progress, including unsuccessful experiments and changes in direction.

# 17. Learning Objectives

Through jarvo, I want to gain practical experience in:

- Python programming.
- Software architecture.
- AI and local language models.
- API integration.
- Speech recognition and synthesis.
- Computer vision.
- Operating system automation.
- Electronics.
- PCB design.
- Microcontroller programming.
- Hardware communication.
- Database design.
- Cybersecurity.
- Technical documentation.
- Testing and debugging.

# 18. Final Vision

The final goal is to build a working, integrated AI workstation that connects software intelligence with physical hardware.

jarvo should feel like one coherent system rather than a collection of disconnected gadgets.

jarvo will act as the central assistant, while the computer, custom electronics, lighting, camera, display and mobile interface work together through a shared architecture.

This project is intended to be developed incrementally, with each subsystem designed, implemented, tested and documented as genuine engineering work.
