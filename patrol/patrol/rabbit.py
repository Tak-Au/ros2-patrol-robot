import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from ros_gz_interfaces.srv import SetEntityPose
import random
from geometry_msgs.msg import PoseStamped
from tf2_ros import Buffer, TransformException, TransformListener
import tf2_geometry_msgs
import math


places = [(1.45,0.0), (1.1,-1.35), (2.55,-0.05), (3.6, 1.3), (1.4,2.4)]

class Rabbit(Node):
    def __init__(self):
        super().__init__('rabbit')
        self.declare_parameter('hop_every',8.0)
        hop_every = self.get_parameter('hop_every').value
        self.timer = self.create_timer(hop_every, self.hop)
        self.client = self.create_client(SetEntityPose, '/world/default/set_pose')
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

    def hop(self):
        request = SetEntityPose.Request()
        request.entity.name = 'rabbit'
        request.entity.type = 2          # 2 means "model"
        x,y = random.choice(places)
        spot = PoseStamped()
        spot.header.frame_id = 'map'
        spot.pose.position.x = x
        spot.pose.position.y = y
        try:
            in_world = self.tf_buffer.transform(spot, 'world')
            in_robot = self.tf_buffer.transform(spot, 'base_link')
        except TransformException as error:
            print(f'Rabbit is waiting: {error}')
            return
        distance = math.hypot(in_robot.pose.position.x,in_robot.pose.position.y)
        if distance < 0.50:
            print(f'Too close to the robot ({distance:.2f} m), skipping this hop')

        else:
            request.pose = in_world.pose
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

