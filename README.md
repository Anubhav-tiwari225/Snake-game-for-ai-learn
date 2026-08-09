# 🐍 Snake Game for AI Learning (Reinforcement Learning)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" />
  <img src="https://img.shields.io/badge/Pygame-1C1C1C?style=for-the-badge&logo=python&logoColor=white" alt="Pygame" />
  <img src="https://img.shields.io/badge/Algorithm-Deep_Q_Learning-blueviolet?style=for-the-badge" alt="DQN" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License" />
</p>

<p align="center">
  An autonomous AI agent trained to master the classic <b>Snake Game</b> using <b>Deep Q-Learning (DQN)</b> and <b>Reinforcement Learning</b> algorithms in PyTorch.
</p>

---

## 📑 Table of Contents
- [🧠 Project Overview](#-project-overview)
- [🎯 How the AI Learns (Reinforcement Learning)](#-how-the-ai-learns-reinforcement-learning)
- [✨ Key Features](#-key-features)
- [🛠️ Tech Stack](#-tech-stack)
- [📁 Project Structure](#-project-structure)
- [🚀 Quick Start & Installation](#-quick-start--installation)
- [📊 Reward Mechanics](#-reward-mechanics)
- [🤝 Contributing](#-contributing)

---

## 🧠 Project Overview

This repository demonstrates the practical implementation of **Deep Q-Networks (DQN)** to teach an AI agent how to play the classic Snake Game from scratch. 

Using trial and error, the AI evaluates its current environment state, predicts the optimal next move (Straight, Right, or Left), and optimizes its strategy over consecutive iterations to maximize its high score without colliding into walls or itself.

---

## 🎯 How the AI Learns (Reinforcement Learning)

The model relies on the standard **Markov Decision Process (MDP)** framework:

1. **State Space (11 Boolean Variables):**
   - **Danger:** Straight, Right, Left
   - **Direction:** Moving Up, Down, Left, Right
   - **Food Location:** Food Left, Food Right, Food Up, Food Down
2. **Action Space:** `[1, 0, 0]` (Straight), `[0, 1, 0]` (Right Turn), `[0, 0, 1]` (Left Turn)
3. **Deep Q-Network (Linear QNet):** Predicts Q-values for actions given the current state.
4. **Experience Replay & Trainer:** Stores past experiences `(State, Action, Reward, Next_State, Done)` and trains the neural network on both short-term and long-term memory.

---

## ✨ Key Features

- **Autonomous Learning:** The agent starts with zero knowledge and gradually develops advanced survival strategies.
- **Real-Time Visualization:** Live rendering of the training process using Pygame.
- **Performance Plotting:** Dynamic real-time graphs showing game scores and mean average scores per iteration.
- **Model Checkpointing:** Automatically saves the best-performing PyTorch model weights (`model.pth`).

---

## 🛠️ Tech Stack

- **Core Language:** Python 3.8+
- **Machine Learning / AI:** PyTorch, NumPy
- **Game Engine:** Pygame
- **Data Visualization:** Matplotlib

---

## 📁 Project Structure

```text
├── agent.py          # RL Agent logic, memory storage, and training loops
├── game.py           # Pygame environment & Snake game mechanics
├── model.py          # PyTorch Linear Q-Net architecture & QTrainer
├── helper.py         # Matplotlib utility script for live plotting
├── model/            # Directory storing saved PyTorch weights (.pth)
└── README.md         # Project documentation
