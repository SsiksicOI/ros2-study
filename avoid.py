import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose


class Avoid(Node):
    def __init__(self):
        super().__init__('avoid')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.create_subscription(Pose, '/turtle1/pose', self.think, 10)

    def think(self, pose):
        msg = Twist()

        if pose.x < 2 or pose.x > 9 or pose.y < 2 or pose.y > 9:
            # 가운데(5.5, 5.5) 방향과 지금 방향의 차이 계산
            target = math.atan2(5.5 - pose.y, 5.5 - pose.x)
            diff = target - pose.theta
            error = math.atan2(math.sin(diff), math.cos(diff))  # -180~180도로 정리

            msg.linear.x = 1.0
            msg.angular.z = 2.0 * error  # 많이 틀어졌을수록 빨리 회전
        else:
            msg.linear.x = 2.0

        self.pub.publish(msg)


rclpy.init()
rclpy.spin(Avoid())