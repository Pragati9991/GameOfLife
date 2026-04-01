# Game of Life (Pygame Edition)

This project is a custom implementation of Conway’s Game of Life built with Python and Pygame, featuring interactive controls, visual effects, and extended rules.

## 🎮 Features
- Interactive simulation (Play/Pause with SPACE)
- Custom reproduction rule (cells can spawn with 3 or 4 neighbors)
- Multiple starting patterns:
  - Random grid
  - Twin Bee pattern
- Save and load full simulation history (JSON format)
- Animated visuals with glow effects and sparkles
- Simple menu interface

## 🕹️ Controls
- `SPACE` → Play / Pause simulation  
- `S` → Save all generations  
- `L` → Load saved generations  

## 🧠 How It Works
The simulation follows a variation of Conway’s Game of Life:
- Cells survive with 2–3 neighbors
- Cells die from under/overpopulation
- New cells are born with 3 **or 4** neighbors (custom rule)

## 📦 Requirements
- Python 3.x
- pygame
- numpy

Install dependencies:
```bash
pip install pygame numpy
```

## ▶️ Run the Game
```
python main.py
```
## 💾 Save System

All generations are stored in:
```
all_generations.json
```
## ✨ Notes

This version focuses on visual feedback and user interaction, making it more dynamic than the classic implementation.