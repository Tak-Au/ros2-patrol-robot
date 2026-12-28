import rclpy
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import math


SPOTS = [(0.13, 1.12, 0), (2.09, -1.40, 1.57), (3.68, -0.13, 3.14), (2.71, 2.41,-1.57)]


def make_goal(x, y,ang):
    goal = PoseStamped()
    goal.header.frame_id = 'map'
    goal.pose.position.x = x
    goal.pose.position.y = y
    goal.pose.orientation.w = math.cos(ang/2.0) #cosine(half of angle)
    goal.pose.orientation.z = math.sin(ang/2.0) #sine(half of angle)
    return goal


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)
    nav = BasicNavigator()
    
    try:
        nav.setInitialPose(make_goal(0.0,0.0,0.0))
        nav.waitUntilNav2Active()
        while True:
            for number, (x, y,ang) in enumerate(SPOTS, start=1):
                print(f'Going to spot {number}')
                task = nav.goToPose(make_goal(x, y,ang))
                if task is None:
                    print(f'Spot {number} was rejected, skipping')
                    continue
                while not nav.isTaskComplete(task=task):
                    pass
                if nav.getResult() == TaskResult.SUCCEEDED:
                    print(f'Reached spot {number}')
                else:
                    print(f'Could not reach spot {number}, skipping')
    except KeyboardInterrupt:
        print('Stopping the patrol')
        nav.cancelTask()


if __name__ == '__main__':
    main()
