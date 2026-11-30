# Smart Study-Space Availability System

Early-stage, **AI-assisted simulated** desk-occupancy dashboard for a Level 6 Computer Science Production Project. Not a physical IoT system yet.

## Current features

- Flask web backend with JSON desk API
- Three simulated desk states and automatic available/occupied counts
- Responsive HTML/CSS/JavaScript dashboard
- Click-to-toggle sample occupancy and basic tests

## Running the project

Requires Python 3.10 or later.

```bash
python -m venv .venv
```

On Windows PowerShell: `.venv\Scripts\Activate.ps1`; on macOS/Linux: `source .venv/bin/activate`.

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. Click any desk to simulate arriving/leaving. Restarting the server resets the states to `data/occupancy.json`.

Run tests: `python -m unittest discover -s tests`.

## Next development steps

Research and select ESP32 and LD2410 hardware; complete required ethics process; add MQTT sensor communication, database persistence, reliability checks and evaluation.

## AI acknowledgement

The initial code scaffold and documentation were generated with assistance from ChatGPT on 30 November 2026. These files do not represent independently completed student development hours or tested real sensors. Review, test, develop and document your own work, and follow university AI-use rules.
