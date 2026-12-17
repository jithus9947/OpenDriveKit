import rclpy
from rclpy.node import Node
from std_msgs.msg import Int64MultiArray, Float64
from .core import Speed


def main():
    rclpy.init()
    node = Node("wheelcal")
    try:
        def param(name, default):
            return node.declare_parameter(name, default).value
        scales = (param("left_scale", 0.0), param("right_scale", 0.0))
        window = param("window", 0.25)
        estimator = Speed(*scales, window)
        output = node.create_publisher(Float64, "wheel_speed_mps", 10)

        def receive(msg):
            nonlocal estimator
            if len(msg.data) != 3:
                node.get_logger().warning("Expected [timestamp_ns, left, right]")
                return
            ns, left, right = msg.data
            try:
                value = estimator.update(ns * 1e-9, left, right)
            except ValueError:
                node.get_logger().warning("Clock discontinuity. Resetting history.")
                estimator = Speed(*scales, window)
                return
            if value is not None:
                output.publish(Float64(data=value))

        node.create_subscription(Int64MultiArray, "wheel_ticks", receive, 10)
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
