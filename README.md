# Agentic AI for Autonomous Border Surveillance Mission Planning Using Multi-Agent Collaboration

**An AI-driven mission-planning framework integrating computer vision, agentic AI, multi-agent collaboration, and intelligent pathfinding for simulated autonomous border surveillance.**

## 1. Project Overview

This project presents an intelligent surveillance mission-planning framework that combines object detection, AI-based mission coordination, multi-UAV task allocation, and autonomous path planning.

The system uses YOLO11n to detect objects in aerial imagery and converts the detections into structured surveillance events. An AI coordinator processes mission information, while LangGraph orchestrates the workflow. Deterministic Python validation checks mission decisions and operational constraints before tasks are assigned to simulated UAVs.

The system subsequently uses the A* pathfinding algorithm to calculate routes, avoid obstacles, and support dynamic replanning in a grid-based simulation environment.

The primary objective is to demonstrate how computer vision and agentic AI can work together to support intelligent surveillance mission planning.

## 2. Key Features

- **YOLO11n Object Detection:** Fine-tuned object detection model trained for 30 epochs using the VisDrone2019-DET dataset.
- **Detection-to-Event Conversion:** Transforms object detection outputs into structured surveillance mission events.
- **Agentic AI Coordination:** Uses Gemini 3.5 Flash-Lite for AI-assisted mission coordination.
- **Workflow Orchestration:** Uses LangGraph to coordinate different stages of the mission-planning process.
- **Deterministic Validation:** Applies Python-based validation to check decisions and operational constraints.
- **Multi-UAV Mission Allocation:** Assigns tasks based on UAV availability and battery constraints.
- **A* Pathfinding:** Calculates routes on a 30 × 30 grid.
- **Obstacle Avoidance:** Supports obstacle-aware route planning and dynamic replanning.
- **Mission-State Tracking:** Tracks the progress of missions during simulated execution.
- **Fallback Handling:** Provides fallback mechanisms when AI coordination cannot produce a usable decision.

## 3. System Architecture and Workflow

The project follows a multi-stage workflow:

1. **Input:** Aerial imagery is provided to the object detection module.
2. **Object Detection:** YOLO11n identifies objects in the imagery.
3. **Event Generation:** Detected objects are converted into structured surveillance events.
4. **AI Coordination:** The Gemini-based coordinator processes mission information.
5. **Workflow Orchestration:** LangGraph manages the mission coordination stages.
6. **Validation:** Deterministic Python logic checks mission decisions and constraints.
7. **Mission Allocation:** Tasks are assigned to available simulated UAVs.
8. **Path Planning:** A* calculates routes while considering obstacles.
9. **Dynamic Replanning:** Routes are recalculated when obstacles or route conditions require changes.
10. **Mission Execution:** The simulation tracks mission states and records performance results.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Object Detection | YOLO11n |
| Dataset | VisDrone2019-DET |
| AI Coordination | Gemini 3.5 Flash-Lite |
| Workflow Orchestration | LangGraph |
| Pathfinding | A* Search Algorithm |
| Mission Allocation | Python-based multi-UAV logic |
| Environment | Grid-based simulation |
| Version Control | Git and GitHub |

## 5. Experimental Results

The following results were obtained from the current implementation and simulation experiments.

### 5.1 Object Detection Performance

| Evaluation Metric | Result |
|---|---:|
| Precision | 40.185% |
| Recall | 31.006% |
| mAP@50 | 28.753% |
| mAP@50–95 | 15.883% |

### 5.2 Mission Planning Performance

| Evaluation Metric | Result |
|---|---:|
| Initial Route Distance | 108 |
| Optimized Route Distance | 86.2 |
| Route Distance Reduction | 20.19% |
| Mission Completion | 100% |
| Execution Latency | 8.845 seconds |
| Fallback Rate | 34% |

These figures represent the reported experimental results of the current project implementation. Mission allocation, route planning, and execution are evaluated in a simulated environment and do not represent deployment of physical UAVs.

## 6. Project Structure

```text
Agentic-AI-Border-Surveillance/
│
├── astar_demo/
│   ├── agentic_coordinator.py
│   ├── astar.py
│   ├── config.py
│   ├── environment.py
│   ├── evaluation.py
│   ├── gemini_agent.py
│   ├── integrated_main.py
│   ├── main.py
│   ├── mission_graph.py
│   ├── mission_state.py
│   ├── obstacle_replanning.py
│   ├── replanning_test.py
│   ├── uav.py
│   ├── yolo_integration.py
│   ├── yolo_mission_bridge.py
│   ├── test_*.py
│   ├── best_model.pt
│   ├── evaluation_results.csv
│   ├── evaluation_scenario_results.csv
│   ├── evaluation_scenario_results_10_trials.csv
│   └── performance graphs
│
├── coordinator.py
├── environment.py
├── main.py
├── mission_state.py
├── uav.py
└── .gitignore
```

The `astar_demo` directory contains the main experimental implementation, including detection, coordination, pathfinding, evaluation, and testing modules. The root-level Python files contain additional project modules.

## 7. Getting Started

### Clone the Repository

```bash
git clone https://github.com/Vaibhavimishra23/Agentic-AI-Border-Surveillance.git
```

### Navigate to the Project

```bash
cd Agentic-AI-Border-Surveillance
```

### Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Dependencies and Configuration

Install the Python packages required by the implementation. The dependency list and a verified `requirements.txt` should be maintained alongside the source code.

The Gemini API key must be configured through an environment variable:

```text
GEMINI_API_KEY
```

Do not hardcode API keys or commit secret credentials to the repository.

### Execution

The project contains multiple execution and testing modules. Refer to the relevant module configuration and entry-point requirements before running a particular workflow. A verified end-to-end execution command will be documented after dependency and integration testing.

## 8. Limitations

- The current mission execution environment is simulated.
- Object detection performance depends on the dataset, training configuration, and image quality.
- AI-generated decisions require deterministic validation and may invoke fallback handling.
- The current implementation does not demonstrate real-world physical UAV deployment.
- Real-world operation would require hardware integration, field testing, reliable communication infrastructure, and additional safety validation.

## 9. Future Scope

- Development of an interactive Streamlit-based mission control dashboard.
- Improved object detection performance.
- Enhanced multi-agent coordination and task allocation.
- More advanced UAV resource optimization.
- Real-time aerial video processing.
- Extended dynamic obstacle handling and route optimization.
- Integration with physical UAV platforms in controlled testing environments.

## 10. Team Members

| Name |
|---|
| Abhishek Kumar Sharma |
| Devashish Yadav |
| Vaibhavi Mishra |
| Shreya Srivastav |

**Institution:** IILM University, Greater Noida  
**School:** School of Computer Science & Engineering  
**Programme:** B.Tech.  
**Academic Session:** 2026–2027

## 11. Acknowledgements

We acknowledge the contributors and maintainers of the VisDrone dataset, Ultralytics YOLO framework, Gemini, LangGraph, and the Python open-source ecosystem that supported the development of this project.

---

**Developed as a B.Tech. Major Project**

*An exploration of computer vision, agentic AI, multi-agent collaboration, and intelligent mission planning.*
