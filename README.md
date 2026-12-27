# ros2-patrol-robot
A ROS 2 robot that patrols waypoints on its own using Nav2

https://github.com/user-attachments/assets/654ad7f3-8ec2-4085-b000-18b5353e2a73

## What it does

A simulated TurtleBot3 patrols four waypoints in a loop, and faces a different
direction at each one. It finds itself on a saved map using its laser scanner,
and plans its own path around the pillars.

## How it works

- `patrol.py` holds a list of waypoints: x, y and the angle to face
- Each angle is converted to a quaternion, the format ROS 2 uses for direction
- Nav2's Simple Commander sends the robot to each waypoint in turn
- If a waypoint is rejected or can't be reached, the robot skips it and carries on

## How to run it

You need Ubuntu 26.04, ROS 2 Lyrical and Nav2 with its TurtleBot3 simulation.

Build it:

```bash
cd ~/ros2_ws/src
git clone https://github.com/Tak-Au/ros2-patrol-robot.git
cd ~/ros2_ws
colcon build --packages-select patrol
source install/setup.bash
```

Start the simulation with your own saved map:

```bash
ros2 launch nav2_bringup tb3_simulation_launch.py slam:=False map:=$HOME/my_map.yaml
```

Set the robot's position with **2D Pose Estimate** in RViz, then wait until
Navigation says "active". In a second terminal:

```bash
source ~/ros2_ws/install/setup.bash
ros2 run patrol patrol
```

The waypoints match my map, so change `SPOTS` in `patrol.py` to suit yours.

## Problems I ran into

**Every waypoint was rejected.** I suspected my angle calculation, but the code
was fine. Nav2 was inactive, most likely because it timed out waiting for a
starting position. Restarting and setting the position right away fixed it.

**The robot lost track of where it was.** The laser points didn't line up with
the walls on the map. Resetting the position estimate until they matched fixed it.

## Next steps

- Avoid a moving obstacle
- Navigate by GPS

## Update
Added a rabbit hopping around to simulate object avoidance.  
Whenever the turtle detects the rabbit, it will try to move around it to go to the next nav point.

https://github.com/user-attachments/assets/f1b5054e-7dd2-4a13-89bb-73a0a0a50c52





