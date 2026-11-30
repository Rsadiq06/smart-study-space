# Proposed system design

Current working concept: browser → Flask API → in-memory simulated occupancy. Three desks are initially loaded from JSON. Clicks toggle their occupancy, without real sensors. Data resets on server restart.

Future proposed architecture (not yet built): LD2410 mmWave presence sensor → ESP32 microcontroller → MQTT → Python backend → database → web dashboard.

Core requirements: desk IDs, occupancy display, summary count, readable labels. Later: timestamps, stale sensor warnings, persistent history.

Privacy goal: avoid cameras, names and identifiable student records. Ethical approval must be obtained before any participant-based research as required by the university.
