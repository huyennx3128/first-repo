<div align="center">

# 🐤 Flappy Bird — Python & Pygame Edition

### A classic Flappy Bird clone rebuilt from scratch in Python using Pygame

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Pygame](https://img.shields.io/badge/Pygame-2.5-green?logo=pygame&logoColor=white)](https://www.pygame.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/<username>/<repo>?style=social)](https://github.com/<username>/<repo>/stargazers)
[![Forks](https://img.shields.io/github/forks/<username>/<repo>?style=social)](https://github.com/<username>/<repo>/network/members)
[![Issues](https://img.shields.io/github/issues/<username>/<repo>)](https://github.com/<username>/<repo>/issues)
[![Last Commit](https://img.shields.io/github/last-commit/<username>/<repo>)](https://github.com/<username>/<repo>/commits)

</div>

---

## 📖 Introduction

This is a Flappy Bird clone written entirely in **Python** using the **Pygame** library. The bird auto-falls due to gravity, and the player must tap to keep it airborne while avoiding pipes to score points — just like the original mobile classic, rebuilt from the ground up as a personal coding project.

---

## 🎬 Demo

<div align="center">

![Gameplay Demo](docs/demo.gif)

*Main gameplay loop — flap, dodge pipes, score points.*

</div>

---

## ✨ Features

- 🎮 Simple one-button control — smooth and responsive
- 🌗 **Right-click to switch weather/background** (day ↔ night)
- 🏆 Real-time scoring with medal rewards (bronze/gold)
- 💾 High score saved persistently to a local `highscore.txt` file
- 💥 Precise collision detection between bird and pipes
- 🔊 Full sound effects (flap, hit, die, point, swoosh)
- 🖼️ Pixel-art style graphics with animated bird flap frames

## 🖼️ More Screens

<div align="center">

| Day Mode | Night Mode | Game Over |
|---|---|---|
| ![Day mode](docs/day.png) | ![Night mode](docs/night.png) | ![Game over](docs/game_over.png) |

</div>

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.x | Core programming language |
| Pygame | Rendering, input handling, sound, and the game loop |

## 📂 Project Structure

```
FlappyBird-Python/
├── assets/
│   ├── audios/
│   │   ├── die.wav
│   │   ├── hit.wav
│   │   ├── point.wav
│   │   ├── swoosh.wav
│   │   └── wing.wav
│   ├── backgrounds/
│   │   ├── background-day.png
│   │   ├── background-night.png
│   │   ├── base.png
│   │   ├── medal_bronze.png
│   │   ├── medal_gold.png
│   │   └── panel_score.png
│   ├── bird_images/
│   │   ├── flappy_bird_icon.png
│   │   ├── yellowbird-downflap.png
│   │   ├── yellowbird-midflap.png
│   │   └── yellowbird-upflap.png
│   ├── messages/
│   │   ├── gameover.png
│   │   ├── message.png
│   │   └── prompt.png
│   ├── number_images/
│   │   ├── 0.png … 9.png
│   │   └── number_small_0.png … number_small_9.png
│   ├── pipes/
│   │   ├── head-pipe1.png
│   │   ├── head-pipe2.png
│   │   ├── pipe-green1.png
│   │   └── pipe-green2.png
│   └── highscore.txt
├── docs/
│   ├── demo.gif
│   ├── day.png
│   ├── night.png
│   └── game_over.png
├── assets_loader.py
├── bird.py
├── entities.py
├── game.py
├── game_config.py
├── LICENSE
└── README.md
```

## ⚙️ Installation & Run

**Step 1 — Clone the repository**
```bash
git clone https://github.com/<username>/<repo>.git
cd <repo>
```

**Step 2 — Install dependencies**
```bash
pip install pygame
```

**Step 3 — Run the game**
```bash
python game.py
```

## 🎮 Controls

| Key / Action | Function |
|---|---|
| `Space` | Flap / jump |
| Right-click | Switch background weather (day ↔ night) |
| `Esc` | Quit the game |

## 🗺️ Roadmap

- [ ] Custom bird colors (multiple skins to choose from)
- [ ] Custom pipe colors/themes
- [ ] More UI themes beyond day/night
- [ ] Global leaderboard instead of local `highscore.txt`
- [ ] Difficulty settings (pipe gap, speed)

---

## 🙏 Acknowledgments

- **Nguyễn Hà Đông** — creator of the original *Flappy Bird*, whose game inspired this entire project.
- **Dũng Lại Lập Trình** — for the programming guidance and mentorship that made this project possible.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

<div align="center">

⭐ If you enjoyed this project, consider giving it a star! ⭐

</div>
