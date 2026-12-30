import rclpy
from rclpy.action import ActionClient
from turtlesim.action import RotateAbsolute


def show_feedback(msg):
    print(f'남은 각도: {msg.feedback.remaining:.2f}')


rclpy.init()
node = rclpy.create_node('rotate_client')
client = ActionClient(node, RotateAbsolute, '/turtle1/rotate_absolute')
client.wait_for_server()

# 1. 목표 보내기
rotate_arr = [1.57, 0, -1.57, 3.14]
for theta in rotate_arr:    
    goal = RotateAbsolute.Goal(theta=theta)
    send_future = client.send_goal_async(goal, feedback_callback=show_feedback)
    rclpy.spin_until_future_complete(node, send_future)
    goal_handle = send_future.result()

    # 2. 수락됐으면 끝날 때까지 기다리기
    if goal_handle.accepted:
        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(node, result_future)
        print(f'{theta} 회전 완료')
    else:
        print('목표가 거절됨')

node.destroy_node()
rclpy.shutdown()