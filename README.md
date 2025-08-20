## Hand Tracking & Finger Count (OpenCV + MediaPipe)

A minimal project that tracks a hand from your webcam and counts how many fingers are up in real time. Built with OpenCV and MediaPipe. Clean, small, and to the point.

### What it does

- Detects up to 2 hands from your webcam.

- Draws landmarks and hand skeleton on the video.

- Computes how many fingers are raised:

Thumb is checked along the x-axis (sideways).

Other fingers use the y-axis (up/down).

- Displays FPS and the detected count.

### Repo layout

HandTrackingModule.py — reusable detector (handDetector class)

findhands(img, draw=True) → runs MediaPipe and (optionally) draws landmarks

findpostion(img, handNo=0, draw=True) → returns [id, x, y] list for the selected hand

fingerCounter.py — example app that imports the module, runs the webcam, and prints the finger count
out

output.png - sample output from the terminal
