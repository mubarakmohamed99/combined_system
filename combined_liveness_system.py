import subprocess
import sys
import os

PYTHON = sys.executable


def run(script_path, description):
    print(f"\n===== RUNNING: {description} =====")
    subprocess.run([PYTHON, script_path])


BASE = os.path.dirname(os.path.abspath(__file__))

# 1. Identity Verification (FaceNet Siamese) - model / utils live in the FaceNet folder
# (You will need to point this to the actual entry script once the repo checkout is complete.)
# Example placeholder (commented out):
# run(
#     os.path.join(
#         BASE,
#         "Facial-Recognition-Using-FaceNet-Siamese-One-Shot-Learning",
#         "main.py",
#     ),
#     "IDENTITY VERIFICATION (FaceNet)",
# )

# 2. Challenge-Response Liveness (Anti-spoofing core pipeline)
# This repo exposes detect_liveness() in f_liveness_detection.py; the main random
# challenge driver (face_anti_spoofing.py) is not present in the shallow clone.
# You can import and call detect_liveness() from your own script as needed.

# 3. Head Pose Estimation (Yaw / Pitch / Roll)
run(
    os.path.join(
        BASE,
        "head-pose-estimation",
        "main.py",
    ),
    "HEAD POSE ESTIMATION (PnP)",
)

# 4. Texture + Blink Detection
# The MehediZ repo in this environment contains notebooks, not liveness_app.py.
# Once you export the notebook to a .py script (e.g., liveness_app.py), you can
# uncomment and point this block to it:
# run(
#     os.path.join(
#         BASE,
#         "face-liveness-detection",
#         "liveness_app.py",
#     ),
#     "TEXTURE + BLINK CNN LIVENESS",
# )
