# can_tx_node.py
import rclpy
from rclpy.node import Node
import can
import struct


class CANTxNode(Node):
    def __init__(self):
        super().__init__('can_tx_node')

        # SocketCAN
        self.bus = can.Bus(interface='socketcan', channel='can0')

        # 送信する固定データ
        self.vx = 100
        self.vy = 0
        self.omega = 0
        self.action = 1

        # 1秒周期タイマー
        self.timer = self.create_timer(1.0, self.timer_callback)

        self.get_logger().info("CAN TX Node started (1Hz, fixed data)")

    def timer_callback(self):
        # 0x160
        data_160 = struct.pack('>hhh', self.vx, self.vy, self.omega)
        msg_160 = can.Message(
            arbitration_id=0x160,
            data=data_160,
            is_extended_id=False
        )

        # 0x161
        data_161 = struct.pack('>B', self.action)
        msg_161 = can.Message(
            arbitration_id=0x161,
            data=data_161,
            is_extended_id=False
        )

        try:
            self.bus.send(msg_160)
            self.bus.send(msg_161)
            self.get_logger().info(
                f"TX(1Hz): vx={self.vx}, vy={self.vy}, omega={self.omega}, action={self.action}"
            )
        except can.CanError as e:
            self.get_logger().error(f"CAN send failed: {e}")


def main():
    rclpy.init()
    node = CANTxNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
