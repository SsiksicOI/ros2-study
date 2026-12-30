import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose


class PoseReader(Node):
    def __init__(self):
        super().__init__('pose_reader')
        # /turtle1/pose 메시지가 올 때마다 show 실행
        self.create_subscription(Pose, '/turtle1/pose', self.show, 10)

    def show(self, msg):
        self.get_logger().info(
            f'x={msg.x:.2f}, y={msg.y:.2f}',
            throttle_duration_sec=1.0)  # 1초에 한 번만 출력


rclpy.init()
rclpy.spin(PoseReader())