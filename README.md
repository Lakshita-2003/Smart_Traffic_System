# 🚦 Smart Traffic Signal Control System

A Smart Traffic Signal Control System that dynamically manages traffic signals based on real-time vehicle density using computer vision techniques. The system aims to reduce traffic congestion, minimize waiting time at intersections, and improve overall road safety.

---

## 📌 Project Overview

Traditional traffic signals operate on fixed time intervals, which often leads to unnecessary delays and congestion. This project replaces fixed-time signals with an **adaptive traffic control system** that analyzes live video input to estimate traffic density and adjust signal timings accordingly.

The system simulates a **4-lane road junction** (North, South, East, West) and allocates green signal duration based on the number of vehicles present in each lane.

---

## 🎯 Objectives

- To monitor real-time traffic using camera/video input  
- To detect and count vehicles using image processing  
- To implement lane-wise traffic density estimation  
- To dynamically adjust traffic signal timings  
- To simulate a smart traffic management system  

---

## 🛠 Technologies Used

- **Programming Language:** Python  
- **Libraries:**  
  - OpenCV  
  - NumPy  
- **Concepts:**  
  - Computer Vision  
  - Background Subtraction  
  - Contour Detection  
  - Automation Logic  

---

## ⚙️ System Features

- Real-time traffic video processing  
- Automatic vehicle detection and counting  
- 4-lane junction simulation (North, South, East, West)  
- Dynamic green signal timing based on vehicle density  
- Continuous video looping  
- Visual display of traffic signals and lane counts  

---

## 🧠 Working Principle

1. The system captures video frames from a camera or video file  
2. Moving vehicles are detected using background subtraction  
3. Vehicles are counted lane-wise using contour analysis  
4. Traffic signal duration is dynamically adjusted based on vehicle count  
5. The process repeats continuously to adapt to traffic changes  

---

## 📁 Project Structure

Smart_Traffic_System/
│
├── traffic_signal.py
├── traffic.mp4
├── README.md

yaml
Copy code

---

## ▶️ How to Run the Project

### Step 1: Install Dependencies
```bash
pip install opencv-python numpy
Step 2: Run the Program
bash
Copy code
python traffic_signal.py
Press ESC to exit the program

Ensure traffic.mp4 is present in the project folder

📊 Output
Displays detected vehicles with bounding boxes

Shows lane-wise vehicle count

Indicates current signal state (RED / YELLOW / GREEN)

Automatically updates signal timings

🎓 Skills Gained
Practical implementation of OpenCV

Real-time video processing

Automation and control systems

Traffic density estimation

Problem-solving using computer vision

🚀 Applications
Smart city traffic management

Urban road intersections

Traffic congestion analysis

Intelligent transportation systems

📌 Future Enhancements
Emergency vehicle prioritization

AI-based vehicle classification

Integration with real-time CCTV cameras

Copy code






