import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/lkdesk/ros-pkg/ros2-robot-launch/install/arduino_bridge'
