"""Simulated study-space availability dashboard; no hardware connected."""
from datetime import datetime, timezone
from pathlib import Path
import json
import threading
from flask import Flask, jsonify, render_template

app = Flask(__name__)
with (Path(__file__).parent / 'data' / 'occupancy.json').open(encoding='utf-8') as file:
    desks = json.load(file)['desks']
lock = threading.Lock()

def summary():
    occupied = sum(desk['occupied'] for desk in desks)
    return {'total': len(desks), 'occupied': occupied, 'available': len(desks)-occupied}

@app.get('/')
def index():
    return render_template('index.html')

@app.get('/api/desks')
def get_desks():
    with lock:
        return jsonify({'desks': desks, 'summary': summary(), 'mode': 'simulation'})

@app.post('/api/desks/<desk_id>/toggle')
def toggle(desk_id):
    with lock:
        desk = next((d for d in desks if d['id'] == desk_id), None)
        if desk is None:
            return jsonify({'error': 'Desk not found'}), 404
        desk['occupied'] = not desk['occupied']
        desk['updated_at'] = datetime.now(timezone.utc).isoformat()
        return jsonify({'desk': desk, 'summary': summary(), 'mode': 'simulation'})

if __name__ == '__main__':
    app.run(debug=False)
