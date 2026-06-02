# ⚔️ Fight Simulator

A turn-based combat game built with Python using Object-Oriented Programming.

---

## 🎮 How to Play

1. Choose your character — Assassin or Fighter
2. Each turn pick your move — Heal, Damage, or Special Attack
3. Enemy attacks back randomly
4. Last one standing wins

---

## 🧠 Characters

| Class | HP | DMG |
|---|---|---|
| Assassin | 80 | 20 |
| Fighter | 120 | 15 |
| Bandit | 50 | 10 |
| Bandit Boss | 150 | 18 |

---

## 🐳 Run with Docker

```bash
docker build -t fight-simulator .
docker run -it --rm fight-simulator
```

## 🐍 Run with Python

```bash
python main.py
```

---

## 👨‍💻 Notes

- All game logic and OOP design was written independently
- AI assistance was only used to improve terminal output formatting
