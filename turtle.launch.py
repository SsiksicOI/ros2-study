from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        # 1. 거북이 창
        Node(package='turtlesim', executable='turtlesim_node'),
        # 2. 내가 만든 벽 피하기 코드
        ExecuteProcess(cmd=['python', 'avoid.py'], output='screen'),
    ])