import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster
from turtlesim.msg import Pose


class TurtleTF(Node):
    def __init__(self):
        super().__init__('turtle_tf')
        self.br = TransformBroadcaster(self)
        self.create_subscription(Pose, '/turtle1/pose', self.send, 10)

    def send(self, pose):
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'world'    # 기준: 화면 전체
        t.child_frame_id = 'turtle1'   # 대상: 거북이
        t.transform.translation.x = pose.x
        t.transform.translation.y = pose.y
        t.transform.rotation.z = math.sin(pose.theta / 2)  # 방향
        t.transform.rotation.w = math.cos(pose.theta / 2)
        self.br.sendTransform(t)


rclpy.init()
rclpy.spin(TurtleTF())