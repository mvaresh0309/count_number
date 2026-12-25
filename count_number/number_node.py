#!/usr/bin/env python3


import rclpy
from rclpy.node import Node
from std_msgs.msg import Int64


topic_sub = '/count'
topic_pub = '/number'


class Number(Node):
    def __init__(self):
        super().__init__('Number')
        self.sub = self.create_subscription(Int64, topic_sub, self.receive_callback, 100)
        self.pub = self.create_publisher(Int64, topic_pub, 100)
        self.number = 1
        self.init_timer = self.create_timer(1.0, self.init_msg)

    def receive_callback(self, msg):
        count = msg.data
        output = Int64()
        if count < self.number:
            self.number = self.number
        elif count == self.number:
            self.number += 1
        output.data = self.number
        self.get_logger().info(
            f"Received from /count = {count}, Publishing to /number = {self.number}")
        self.pub.publish(output)

    def init_msg(self):
        if self.pub.get_subscription_count() > 0:
            msg = Int64()
            msg.data = 1
            self.get_logger().info("Subscriber detected! Publishing initial /number = 0")
            self.pub.publish(msg)
            self.init_timer.cancel()
            self.destroy_timer(self.init_timer)


def main(args=None):
    rclpy.init(args=args)

    number = Number()

    try:
        rclpy.spin(number)
    finally:
        number.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
