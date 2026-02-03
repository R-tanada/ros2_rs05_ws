# can_rx_node.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray
import can
import struct

class CANRxNode(Node):
    def __init__(self):
        super().__init__('can_rx_node')

        self.bus = can.Bus(interface='socketcan', channel='can0')

        self.pub = self.create_publisher(
            Float32MultiArray,
            'can_rx',
            10
        )

        # 1ms polling
        self.create_timer(0.001, self.rx_timer)

        self.get_logger().info("CAN RX Node started")

    def rx_timer(self):
        msg = self.bus.recv(timeout=0.0)
        if msg is None:
            return

        if msg.arbitration_id == 0x150:
            x, y, theta = struct.unpack('>hhh', msg.data[0:6])
            ros_msg = Float32MultiArray()
            ros_msg.data = [float(x), float(y), float(theta)]
            self.pub.publish(ros_msg)

            self.get_logger().info(
                f"RX 0x150: x={x}, y={y}, theta={theta}"
            )

        elif msg.arbitration_id == 0x360:
            x, y, theta = struct.unpack('>hhh', msg.data[0:6])
            ros_msg = Float32MultiArray()
            ros_msg.data = [float(x), float(y), float(theta)]
            self.pub.publish(ros_msg)

            self.get_logger().info(
                f"RX 0x360: x={x}, y={y}, theta={theta}"
            )

def main():
    rclpy.init()
    node = CANRxNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
