import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import math
import time

class WhipMotion(Node):
    def __init__(self):
        super().__init__('joint_whip_motion')
        self.publisher_ = self.create_publisher(JointState, 'joint_states', 10)
        self.joint_names = ['joint1', 'joint2', 'joint3']

    def run(self):
        msg = JointState()
        msg.name = self.joint_names
        t = 0.0
        while rclpy.ok():
            msg.header.stamp = self.get_clock().now().to_msg()
            if t < 2.0:
                positions = [math.pi/2, math.pi/2, math.pi/2]
            elif t < 6.0:
                positions = [
                    math.pi/2 * math.cos((t-2)*2),   # joint1
                    math.pi/2 * math.sin((t-2)*1.5), # joint2
                    math.pi/2 * math.sin((t-2)*1.0)  # joint3
                ]
            else:
                positions = [0.0, 0.0, math.pi/2]

            msg.position = positions
            self.publisher_.publish(msg)

            t += 0.05
            time.sleep(0.05)

def main():
    rclpy.init()
    node = WhipMotion()
    try:
        node.run()
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()