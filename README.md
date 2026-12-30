# ros2-patrol-robot
A ROS 2 robot that patrols waypoints on its own using Nav2

https://github.com/user-attachments/assets/654ad7f3-8ec2-4085-b000-18b5353e2a73

## What it does

A simulated TurtleBot3 patrols four waypoints in a loop, and faces a different
direction at each one. It finds itself on a saved map using its laser scanner,
and plans its own path around the pillars.

## How it works

- `patrol/config/route.yaml` holds the waypoints: x, y and the angle to face
- Each angle is converted to a quaternion, the format ROS 2 uses for direction
- Nav2's Simple Commander sends the robot to each waypoint in turn
- If a waypoint is rejected or can't be reached, the robot skips it and carries on
- TF2 converts the rabbit's position from the `map` frame to Gazebo's `world` frame.
  The offset between the two never changes (-2.0 in x, -0.5 in y), so the launch
  file announces it as a static transform. This puts the rabbit in the correct place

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

Start everything with one command:

```bash
ros2 launch patrol patrol.launch.py headless:=False
```

Gazebo and RViz open, and the robot starts its patrol by itself.
`headless:=False` shows the Gazebo window.

To change the route, edit the spots in `patrol/config/route.yaml`, then build
again. Each spot is x, y and the angle to face.

## Controlling the patrol

While the robot is patrolling, open a second terminal.

Pause it:

```bash
ros2 service call /pause_patrol std_srvs/srv/SetBool "{data: true}"
```

Resume, and it goes back to the spot it was heading for:

```bash
ros2 service call /pause_patrol std_srvs/srv/SetBool "{data: false}"
```

Skip the current spot and go to the next one:

```bash
ros2 service call /skip_spot std_srvs/srv/Trigger
```

## Problems I ran into

**Every waypoint was rejected.** I suspected my angle calculation, but the code
was fine. Nav2 was inactive, most likely because it timed out waiting for a
starting position. Restarting and setting the position right away fixed it.

**The robot lost track of where it was.** The laser points didn't line up with
the walls on the map. Resetting the position estimate until they matched fixed it.

## Avoiding a moving obstacle

https://github.com/user-attachments/assets/f1b5054e-7dd2-4a13-89bb-73a0a0a50c52

`rabbit.py` moves a box, the "rabbit", to a random place every 4 seconds while
the robot patrols. The rabbit isn't on the map, so the robot has to see it with
its laser and find a way around it to the next waypoint.

The rabbit is 30 cm tall because the laser looks out about 16 cm above the
floor. Anything shorter would be invisible to the robot.

The launch command starts the rabbit too, so there is nothing extra to run.

## Next steps

- Navigate by GPS
