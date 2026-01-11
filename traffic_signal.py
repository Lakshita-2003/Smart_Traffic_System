import cv2
import numpy as np
import time

# -----------------------------
# VIDEO INPUT
# -----------------------------
cap = cv2.VideoCapture("traffic.mp4", cv2.CAP_FFMPEG)

bg_subtractor = cv2.createBackgroundSubtractorMOG2(history=300, varThreshold=60)

RED_TIME = 5
YELLOW_TIME = 3

lanes = ["NORTH", "SOUTH", "EAST", "WEST"]
current_lane = 0

# -----------------------------
# VEHICLE COUNT + EMERGENCY DETECTION
# -----------------------------
def analyze_lanes(frame):
    fg_mask = bg_subtractor.apply(frame)

    kernel = np.ones((5,5), np.uint8)
    fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_OPEN, kernel)

    contours, _ = cv2.findContours(fg_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    h, w, _ = frame.shape
    mid_x = w // 2
    mid_y = h // 2

    counts = {"NORTH":0, "SOUTH":0, "EAST":0, "WEST":0}
    emergency_lane = None

    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 700:
            x,y,wc,hc = cv2.boundingRect(cnt)
            cx = x + wc // 2
            cy = y + hc // 2

            roi = frame[y:y+hc, x:x+wc]

            # Emergency detection (RED color)
            hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
            lower_red = np.array([0,120,70])
            upper_red = np.array([10,255,255])
            mask_red = cv2.inRange(hsv, lower_red, upper_red)

            red_pixels = cv2.countNonZero(mask_red)

            if cy < mid_y and cx < mid_x:
                lane = "NORTH"
            elif cy >= mid_y and cx < mid_x:
                lane = "SOUTH"
            elif cy < mid_y and cx >= mid_x:
                lane = "EAST"
            else:
                lane = "WEST"

            counts[lane] += 1

            if red_pixels > 150:
                emergency_lane = lane

            cv2.rectangle(frame, (x,y), (x+wc, y+hc), (0,255,0), 2)

    # Draw lane lines
    cv2.line(frame, (mid_x,0), (mid_x,h), (255,255,255), 2)
    cv2.line(frame, (0,mid_y), (w,mid_y), (255,255,255), 2)

    return counts, emergency_lane, frame

# -----------------------------
# GREEN TIME LOGIC
# -----------------------------
def green_time(vehicle_count):
    if vehicle_count > 15:
        return 15
    elif vehicle_count > 8:
        return 10
    else:
        return 5

# -----------------------------
# MAIN LOOP
# -----------------------------
signal_state = "RED"
signal_timer = RED_TIME
last_switch = time.time()

while True:
    ret, frame = cap.read()

    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    frame = cv2.resize(frame, (800, 600))

    counts, emergency_lane, output = analyze_lanes(frame)

    current_time = time.time()

    # 🚑 Emergency Priority
    if emergency_lane:
        active_lane = emergency_lane
        signal_state = "GREEN"
        signal_timer = 20
        last_switch = current_time
    else:
        if current_time - last_switch >= signal_timer:
            if signal_state == "RED":
                signal_state = "GREEN"
                active_lane = lanes[current_lane]
                signal_timer = green_time(counts[active_lane])
            elif signal_state == "GREEN":
                signal_state = "YELLOW"
                signal_timer = YELLOW_TIME
            else:
                signal_state = "RED"
                signal_timer = RED_TIME
                current_lane = (current_lane + 1) % 4

            last_switch = current_time
        active_lane = lanes[current_lane]

    # Signal color
    color = (0,255,0) if signal_state=="GREEN" else (0,255,255) if signal_state=="YELLOW" else (0,0,255)

    cv2.circle(output, (50,50), 20, color, -1)

    y = 40
    for lane in lanes:
        cv2.putText(output, f"{lane}: {counts[lane]}",
                    (600, y), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)
        y += 35

    cv2.putText(output, f"ACTIVE: {active_lane}",
                (50,120), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    if emergency_lane:
        cv2.putText(output, "EMERGENCY VEHICLE DETECTED!",
                    (180, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)

    cv2.imshow("Smart Traffic Signal - 4 Lane System", output)

    if cv2.waitKey(30) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
