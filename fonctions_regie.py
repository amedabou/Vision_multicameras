import cv2
import random
from ultralytics import YOLO

# Function to read and loop video frames
def read_video(cap):
    ret, frame = cap.read()
    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # Loop the video
        ret, frame = cap.read()
    return ret, frame

# Function to draw bounding boxes on frames
def draw_boxes(frame, results):
    if results is not None:
        for box in results[0].boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
    return frame

# Function to show one camera based on a condition
def show_one_camera(caps, model, condition):
    for i, cap in enumerate(caps):
        ret, frame = read_video(cap)
        if not ret:
            continue
        results = model(frame)
        if condition(results):
            cv2.imshow(f"Camera {i}", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    cv2.destroyAllWindows()

# Function to show one camera in full screen and another in a small box at the bottom right
def show_full_and_small(caps, model, primary_index,secondary_index):
    while True:
        primary_ret, primary_frame = read_video(caps[primary_index])
        if not primary_ret:
            continue
        primary_results = model(primary_frame)
        primary_frame = draw_boxes(primary_frame, primary_results)
        secondary_ret, secondary_frame = read_video(caps[secondary_index])
        if secondary_ret:
            secondary_results = model(secondary_frame)
            secondary_frame = draw_boxes(secondary_frame, secondary_results)
            small_frame = cv2.resize(secondary_frame, (640, 480))
            primary_frame[primary_frame.shape[0]-480:, primary_frame.shape[1]-640:] = small_frame

        cv2.imshow("Full and Small", primary_frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cv2.destroyAllWindows()

# Function to show four cameras in a 2x2 grid based on a condition
def show_four_cameras(caps, model, condition):
    while True:
        selected_frames = []
        for cap in caps:
            ret, frame = read_video(cap)
            if not ret:
                continue
            results = model(frame)
            if condition(results):
                frame = draw_boxes(frame, results)
                selected_frames.append(frame)
            if len(selected_frames) == 4:
                break

        if len(selected_frames) == 4:
            top_row = cv2.hconcat([selected_frames[0], selected_frames[1]])
            bottom_row = cv2.hconcat([selected_frames[2], selected_frames[3]])
            display_frame = cv2.vconcat([top_row, bottom_row])
            cv2.imshow("Four Cameras", display_frame)
        else:
            cv2.imshow("Four Cameras", cv2.vconcat([cv2.hconcat([selected_frames[0], selected_frames[1]])]))

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cv2.destroyAllWindows()

# Function to read and loop video frames
def read_video(cap):
    ret, frame = cap.read()
    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # Loop the video
        ret, frame = cap.read()
    return ret, frame

# Function to draw bounding boxes on frames
def draw_boxes(frame, results):
    if results is not None:
        for box in results[0].boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
    return frame