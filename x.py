import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Simulating what a Self-Driving Car's perception system "sees"
def simulate_car_vision():
    fig, ax = plt.subplots(figsize=(8, 5))
    
    # Draw a simulated road
    ax.fill_between([0, 10], 0, 10, color='gray', alpha=0.4, label='Road Area')
    ax.plot([5, 5], [0, 10], 'w--', linewidth=2, label='Lane Marker')
    
    # Simulate detected objects with bounding boxes (Pedestrian and Car)
    objects = [
        {"name": "Pedestrian", "bbox": [2, 6, 1, 2], "color": "red"},
        {"name": "Car", "bbox": [6, 3, 2.5, 3], "color": "blue"}
    ]
    
    for obj in objects:
        x, y, w, h = obj["bbox"]
        # Create a bounding box patch
        rect = patches.Rectangle((x, y), w, h, linewidth=2, edgecolor=obj["color"], facecolor='none')
        ax.add_patch(rect)
        ax.text(x, y + h + 0.2, f"{obj['name']} [Conf: 98%]", color=obj["color"], fontweight='bold')
        
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_title("Mock Autonomous Vehicle Camera Perception Grid (Object Detection)")
    ax.axis('off')
    plt.legend(loc='upper right')
    plt.show()

simulate_car_vision()