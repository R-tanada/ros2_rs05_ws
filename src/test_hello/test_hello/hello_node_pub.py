import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class TestPublisher(Node):
    def __init__(self):
        super().__init__('test_hello_pub')
        self.publisher_ = self.create_publisher(String, 'test_topic', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.cnt = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'hello!:{self.cnt}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'publising:{msg.data}')
        self.cnt += 1

def main():
    rclpy.init()
    test_publisher = TestPublisher()
    try:
        rclpy.spin(test_publisher)
    except KeyboardInterrupt:
        test_publisher.destroy_node()
    rclpy.shutdown()

if __name__  =='__main__':
    main()
