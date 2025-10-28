# SensorFusion-Tracker (Camera + LiDAR + EKF)

A ROS2 Humble–ready **multi-sensor fusion stack** featuring:
- Camera detections (YOLO bounding boxes)
- LiDAR clusters
- Simple data association
- EKF placeholder
- RViz markers

## Quickstart
colcon build --symlink-install
source install/setup.bash
ros2 launch fusion bringup.launch.py
