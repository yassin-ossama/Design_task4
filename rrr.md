# Lab 4 – Computer Vision with ROS 2

## Overview

This project uses ROS 2, OpenCV, and a webcam or video file to detect faces in images.

The system:
- Captures images from a webcam or video file.
- Detects faces and draws bounding boxes around them.
- Publishes the detected bounding boxes.
- Estimates the approximate 3D position of the largest detected face (bonus).

## Packages

- `lab4_vision`: Contains the image publishers, face detection node, pose estimation node, and launch files.
- `lab4_interfaces`: Contains the custom messages used to publish face bounding boxes.

## Topics

| Topic | Message type | Purpose |
|---|---|---|
| `/image_raw` | `sensor_msgs/msg/Image` | Original camera or video image |
| `/image_with_detection` | `sensor_msgs/msg/Image` | Image with detected faces marked |
| `/raw_detection` | `lab4_interfaces/msg/BBoxArray` | Detected face bounding boxes |
| `/face_pose` | `geometry_msgs/msg/Pose` | Estimated 3D position of the largest detected face |

## Build the Workspace

Before running either test, open a terminal and build the workspace:

```bash
cd <workspace_directory>
colcon build
source install/setup.bash
```

---

## 1. Webcam Testing

This test uses your computer's webcam.

### Step 1: Start the webcam system

Open a terminal and run:

```bash
cd <workspace_directory>
source install/setup.bash
ros2 launch lab4_vision lab4.launch.py
```

This launch file starts:
1. `image_publisher`: Captures images from the webcam.
2. `detection_node`: Detects faces and publishes the annotated images and bounding boxes.
3. `pose_estimate`: Estimates the 3D position of the largest detected face.

### Step 2: View the camera output

Open a second terminal and run:

```bash
cd <workspace_directory>
source install/setup.bash
ros2 run rqt_image_view rqt_image_view
```

In RQT:
1. Open the **Plugins** menu.
2. Select **Visualization → Image View**.
3. Choose `/image_raw` to see the original webcam image.
4. Choose `/image_with_detection` to see the face detection result.

### Step 3: Check the detection

Move your face in front of the camera. You should see a green rectangle around the detected face.

---

## 2. Video File Testing

This test uses an MP4 video instead of the webcam. The original webcam publisher remains unchanged.

### Step 1: Prepare the video

Create a folder named `videos` in your workspace directory and put your video inside it.

The video file must be named:

```text
video_test.mp4
```

Your workspace should look like this:

```text
<workspace_directory>/
├── src/
├── videos/
│   └── video_test.mp4
├── build/
├── install/
└── log/
```

### Step 2: Build the video test package

Open a terminal and run:

```bash
cd <workspace_directory>
colcon build --packages-select lab4_vision
source install/setup.bash
```

### Step 3: Start the video test

Run:

```bash
ros2 launch lab4_vision lab4_video_test.launch.py
```

This launch file starts:
1. `image_publisher_video_test`: Reads frames from `video_test.mp4` and publishes them to `/image_raw`.
2. `detection_node`: Detects faces and publishes the results.
3. `pose_estimate`: Estimates the 3D position of the largest detected face.

### Step 4: View the video output

Open a second terminal and run:

```bash
cd <workspace_directory>
source install/setup.bash
ros2 run rqt_image_view rqt_image_view
```

In RQT:
1. Open **Plugins → Visualization → Image View**.
2. Select `/image_with_detection` to see the video with green face-detection rectangles.
3. Select `/image_raw` to see the original video without detection.

The video restarts automatically when it reaches the end.

---

## 3. Check the Bonus: 3D Face Position

The `pose_estimate` node publishes its estimated face position on `/face_pose`.

Open another terminal:

```bash
cd <workspace_directory>
source install/setup.bash
```

Check the topic type:

```bash
ros2 topic type /face_pose
```

Expected output:

```text
geometry_msgs/msg/Pose
```

Display the estimated position:

```bash
ros2 topic echo /face_pose
```

Move your face left, right, up, down, and closer to or farther from the camera. You should see the `position.x`, `position.y`, and `position.z` values change.

- `x`: Horizontal position (positive to the right).
- `y`: Vertical position (positive downward).
- `z`: Distance in front of the camera (positive forward).

The orientation is set to an identity quaternion, so it remains unchanged. The node estimates position only; it does not estimate the face's orientation.

## 4. How the Bonus Works

The node selects the largest detected face and estimates its position using a simple pinhole-camera model:

```text
fx = W / (2 * tan(FOV / 2))
Z  = (fx * real_face_width) / detected_face_width
X  = (u - cx) * Z / fx
Y  = (v - cy) * Z / fy
```

Where:
- `W`: Image width.
- `FOV`: Assumed horizontal camera field of view.
- `fx`, `fy`: Camera focal lengths in pixels.
- `u`, `v`: Center of the detected face.
- `cx`, `cy`: Image center.
- `Z`: Estimated distance from the camera.
- `X`, `Y`: Estimated horizontal and vertical position.

The estimate uses assumed camera and face dimensions, so it is approximate and not a calibrated measurement.

## Requirements

- ROS 2 Jazzy
- OpenCV
- `cv_bridge`
- A working webcam for webcam testing
- An MP4 video file for video testing
