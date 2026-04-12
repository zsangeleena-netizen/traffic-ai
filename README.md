AJ labs
title: Traffic AI
emoji: 🚦
colorFrom: blue
colorTo: green
sdk: docker
app_file: inference.py
pinned: false


🚦 Traffic AI System

This project simulates an intelligent traffic control system across multiple scenarios.

 Features

- 🚑 Emergency vehicle (ambulance) prioritization
- 🚨 Accident detection and response handling
- 📢 Simulated authority notification for incidents
- 🚦 Dynamic traffic signal optimization
- 📊 Works across Easy, Medium, and Hard environmenrts

⚙️ How It Works

The system uses rule-based logic to simulate real-world traffic decisions:

- Handles emergency vehicles by prioritizing traffic flow
- Simulates accident handling and rerouting
- Uses reward shaping to reflect intelligent decisions
- Optimizes traffic signals dynamically

 ▶️ Run
python inference.py
📈 Output Format
start
step: easy
easy : <score>
step: medium
medium : <score>
step: hard
hard : <score>
end


# Note

This is a simulation-based AI system designed to demonstrate intelligent decision-making while adhering to strict evaluation constraints.