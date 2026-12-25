#!/usr/bin/env python3


import rclpy
from rclpy.node import Node

from std_msgs.msg import Int64

topic_sub = '/number'  # Topic to which this node subscribes
topic_pub = '/count'  # Topic to which this node publishes


class Count(Node):
    def __init__(self):
        super().__init__('Count')
        self.sub = self.create_subscription(Int64, topic_sub, self.receive_callback, 100)
        self.pub = self.create_publisher(Int64, topic_pub, 100)
        self.count = 0

    def receive_callback(self, msg):
        number = msg.data
        self.count += 1
        output = Int64()
        output.data = self.count
        self.get_logger().info(
            f"Received from /number = {number}, Publishing to /count = {output.data}")

        self.pub.publish(output)

        if number == self.count:
            self.count = 0  # Resetting it to 0!


def main(args=None):
    rclpy.init(args=args)

    counter = Count()

    try:
        rclpy.spin(counter)
    finally:
        counter.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()
