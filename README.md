# 🏍️ Super Bike Champion - Hand Gesture Control  

This project allows you to play the **Super Bike Champion** browser game using **hand gestures** instead of a keyboard.  
It leverages **OpenCV**, **MediaPipe**, and **PyAutoGUI** to track your hand movements in real-time and convert them into game controls.  

---

## ✨ Features
- 🎮 Control acceleration, braking, and turning using only hand gestures.  
- ✋ Uses **MediaPipe Hands** for robust real-time hand tracking.  
- 📷 Lightweight performance with reduced resolution and FPS for smoother gameplay.  
- 🌐 Automatically opens the game in your browser (`poki.com`).  

---

## 🎮 Controls (Gestures to Actions)
| Gesture / Distance | Action |
|---------------------|---------|
| **Index–Middle Finger Base Far from Wrist** | 🏎️ Accelerate (Up Arrow) |
| **Index–Middle Finger Base Close to Wrist** | 🛑 Brake (Down Arrow) |
| **Index & Middle Finger Distance > Threshold** | ⬅️ Turn Left (Left Arrow) |
| **Ring & Pinky Finger Distance > Threshold** | ➡️ Turn Right (Right Arrow) |

---

## 🛠️ Tech Stack
- **Python 3**  
- **OpenCV** → For camera capture and frame processing  
- **MediaPipe** → Hand tracking & landmarks detection  
- **PyAutoGUI** → Simulating keyboard inputs  
- **Webbrowser** → Opens the bike game automatically  

---

## 🚀 Installation
1. Clone the repository:  
   ```bash
   git clone <repository-url>
   cd Super-Bike-Gesture-Control

2. Install the required dependencies:  
   ```bash
   pip install -r requirements.txt

3. Run the script:  
   ```bash
   python Super_Bike_Gesture_Control.py

---

## 📷 Demo

## 📷 Demo  

<p align="center">
  <img src="image1.png" alt="Demo 1" width="300"/>
  <img src="image2.png" alt="Demo 2" width="300"/>
</p>

<p align="center">
  <img src="image3.png" alt="Demo 3" width="300"/>
  <img src="image4.png" alt="Demo 4" width="300"/>
</p>


## 👨‍💻 Author  

Developed by **Uttam Kumar**  

- 🔗 GitHub: [Uttamkumar](https://github.com/Uttamkumar05072023)  
- 💼 LinkedIn: [Uttam Kumar](https://www.linkedin.com/in/uttam-kumar-88b7a9288/)
