import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/tomas/ros2_ws/src/firefighter_sim/install/firefighter_sim'
