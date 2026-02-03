import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/ryohei/ドキュメント/GitHub/ros2_rs05_ws/install/test_hello'
