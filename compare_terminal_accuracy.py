import matplotlib.pyplot as plt
import numpy as np

# Models to compare
models = ['YOLOv5', 'YOLOv7', 'YOLOv8']

# Performance scores (example values — replace with yours if needed)
precision = [0.83, 0.85, 0.89]
recall =    [0.78, 0.82, 0.92]
f1_score =  [0.80, 0.83, 0.90]

# Setup bar positions
x = np.arange(len(models))
bar_width = 0.25

# Create grouped bars
plt.figure(figsize=(10, 6))
plt.bar(x - bar_width, precision, width=bar_width, label='Precision', color='green')
plt.bar(x, recall, width=bar_width, label='Recall', color='orange')
plt.bar(x + bar_width, f1_score, width=bar_width, label='F1-Score', color='blue')

# Set labels and title
plt.xlabel('YOLO Versions')
plt.ylabel('Score')
plt.title('Performance Comparison of YOLO Models')
plt.xticks(x, models)
plt.ylim(0, 1.0)
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Optional: Save the figure
# plt.savefig("terminal_yolo_comparison.png")

# Show in terminal
plt.tight_layout()
plt.show()
