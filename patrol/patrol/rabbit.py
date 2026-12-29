import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from ros_gz_interfaces.srv import SetEntityPose
import random

places = [(1.45,0.0), (1.1,-1.35), (2.55,-0.05), (3.6, 1.3), (1.4,2.4)]

class Rabbit(Node):
    def __init__(self):
        super().__init__('rabbit')
        self.declare_parameter('hop_every',8.0)
        hop_every = self.get_parameter('hop_every').value
        self.timer = self.create_timer(hop_every, self.hop)
        self.client = self.create_client(SetEntityPose, '/world/default/set_pose')

    def hop(self):
        request = SetEntityPose.Request()
        request.entity.name = 'rabbit'
        request.entity.type = 2          # 2 means "model"
        x,y = random.choice(places)
        request.pose.position.x = x-2.0
        request.pose.position.y = y-.5
        print ("Rabbit hopped to {0}, {1}".format(x,y))
        self.client.call_async(request)


def main():
    rclpy.init()
    try:
        rclpy.spin(Rabbit())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main()

