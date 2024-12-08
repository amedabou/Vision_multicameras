from ultralytics import YOLO

# Step 1: Load the YOLOv8 model
model = YOLO('yolo11n.pt')  # You can specify the weights file here

import os
# Step 2: Train the model
results = model.train(
    data='/data.yaml', # Path to your dataset YAML file
    epochs=10,
    batch=16,
    imgsz=640,
    project="yolov11_training",
    name="experiment1",
    pretrained=True,
)

# Step 4: Save the trained weights
# The best model will already be saved in the project folder in 'runs/train/experiment1/weights/best.pt'.
print(f"Training complete. Best model saved to: {results['save_dir']}/weights/best.pt")