FROM osrf/ros:humble-desktop
RUN apt-get update && apt-get install -y python3-pip python3-colcon-common-extensions && rm -rf /var/lib/apt/lists/*
WORKDIR /ws
COPY . /ws
RUN . /opt/ros/humble/setup.sh && colcon build --symlink-install
CMD bash -c "source /opt/ros/humble/setup.bash && source /ws/install/setup.bash && ros2 launch fusion bringup.launch.py"
