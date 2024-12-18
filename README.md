# Project: Multi-Camera Streaming and Detection System

## Overview
This project is a Python-based multi-camera streaming system with object detection capabilities. It leverages the YOLO object detection model to process video streams from multiple cameras, offering three modes of visualization:

1. **Full and Small Mode**: Displays one camera feed in fullscreen with another feed as a small overlay.
2. **One Camera Mode**: Randomly selects and displays a camera feed that detects a specific object (e.g., a person).
3. **Four Cameras Mode**: Displays four camera feeds in a 2x2 grid, filtered by detection conditions.

The system includes functionality to:
- Process frames at a specific frequency (e.g., every 3 frames).
- Record and save the processed video output.

### Modes of Operation
1. **Full and Small Mode**
   - Primary feed is displayed in fullscreen.
   - A secondary feed is overlaid as a small frame at the bottom-right corner.

2. **One Camera Mode**
   - Randomly selects a camera feed that detects a person and displays it.

3. **Four Cameras Mode**
   - Filters and displays four camera feeds based on object detection results, arranged in a 2x2 grid.

### Frame Processing
- Processes one frame every 3 frames to optimize performance.

### Video Recording
- Saves the processed video output to a file for later analysis.

## Usage

### Main Script
The main script, `main_loop`, switches between the modes every 5 seconds and processes the streams accordingly. It uses the following functions:

- `read_video(cap)`: Reads video frames while skipping frames based on the frequency.
- `show_full_and_small(caps, model, primary_index, secondary_index)`: Displays one primary and one secondary feed.
- `show_one_camera(caps, model, camera_index)`: Displays a random camera feed detecting a person.
- `show_four_cameras(caps, model, condition)`: Displays four feeds based on detection conditions.

### Configuration
- Adjust the frequency of frame processing by modifying the `read_video` function.
- Configure the detection condition (e.g., detecting a person) by modifying the `show_one_camera` function.

## Example Workflow
1. Set up your camera feeds and ensure the paths are correctly configured in the script.
2. Launch the main script.
3. Use the `main_loop` function to switch between modes every 5 seconds.
4. Review the saved video outputs for detection results.

## Future Improvements
- Add a GUI to allow users to dynamically select modes.
- Enhance detection accuracy by fine-tuning the YOLO model.
- Implement asynchronous frame processing for better performance.