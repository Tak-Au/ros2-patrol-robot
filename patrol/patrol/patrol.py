import rclpy
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import math
from std_srvs.srv import SetBool, Trigger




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
    nav.declare_parameter('spots',[0.0,0.0,0.0])
    values = nav.get_parameter('spots').value
    SPOTS = list(zip(values[0::3], values[1::3], values[2::3]))
    nav.paused = False
    nav.skip = False


    def on_pause(request,response):
        nav.paused = request.data
        response.success = True
        response.message = 'Paused' if nav.paused else 'Resumed'
        print (response.message)
        return response

    def on_skip(request, response):
        nav.skip = True
        response.success = True
        response.message = 'Skipping' 
        print (response.message)
        return response

    nav.create_service (SetBool, 'pause_patrol', on_pause)
    nav.create_service (Trigger, 'skip_spot', on_skip)


    
    try:
        nav.setInitialPose(make_goal(0.0,0.0,0.0))
        nav.waitUntilNav2Active()
        while True:
            for number, (x, y,ang) in enumerate(SPOTS, start=1):
                while True:
                    print(f'Going to spot {number}')
                    while nav.paused:
                        rclpy.spin_once(nav)
                    task = nav.goToPose(make_goal(x, y,ang))
                    if task is None:
                        print(f'Spot {number} was rejected, skipping')
                        break
                    while not nav.isTaskComplete(task=task):
                        if nav.paused or nav.skip:
                            nav.cancelTask()
                    if nav.getResult() == TaskResult.SUCCEEDED:
                        print(f'Reached spot {number}')
                        break
                    elif(nav.getResult() == TaskResult.FAILED):
                        print(f'Could not reach spot {number}, skipping')
                        break
                    else:
                        if nav.skip:
                            nav.skip = False
                            break
                        print (f'User cancelled')
    except KeyboardInterrupt:
        print('Stopping the patrol')
        nav.cancelTask()


if __name__ == '__main__':
    main()
