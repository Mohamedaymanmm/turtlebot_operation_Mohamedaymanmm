# turtlebot_operation_Mohamedaymanmm

A ROS 2 project for an obstacle-avoiding TurtleBot3 with manual override capability. The robot autonomously navigates around obstacles using LiDAR, and an operator can override its movement at any time through a ROS 2 service call.

## Overview

This repository contains two ROS 2 packages that work together:

- **obstacle_direction_interfaces** — Defines the custom `SetDirection.srv` service used for the manual override system.
- **obstacle_direction_controller** — Python node that reads LiDAR data from `/scan`, publishes velocity commands to `/cmd_vel`, and exposes a `/set_direction` service so an operator can override the robot's direction.

## Prerequisites

- ROS 2 Jazzy
- TurtleBot3 packages
- Gazebo simulator with a TurtleBot3 world

## 1. Setup Instructions

Create a workspace and clone this repository into the `src/` folder:

```bash
mkdir -p ~/obstacle_ws/src
cd ~/obstacle_ws/src
git clone https://github.com/Mohamedaymanmm/turtlebot_operation_Mohamedaymanmm.git
```

Build the workspace:

```bash
cd ~/obstacle_ws
colcon build
source install/setup.bash
```

Launch a TurtleBot3 world in the simulator (e.g. `turtlebot3_world`), then run the autopilot node.

## 2. ROS 2 Commands Used

| Command | What it does |
|---|---|
| `ros2 pkg create <name> --build-type ament_python --dependencies ...` | Creates a new Python ROS 2 package with the given dependencies. |
| `ros2 pkg create <name> --build-type ament_cmake --dependencies rosidl_default_generators` | Creates a CMake package used for defining custom message/service interfaces. |
| `colcon build` | Builds all packages in the workspace. |
| `colcon build --packages-select <pkg>` | Builds only one specific package. |
| `source install/setup.bash` | Makes the newly built packages available in the current terminal. |
| `ros2 interface show <pkg>/srv/<name>` | Displays the request/response structure of a service. |
| `ros2 run <pkg> <executable>` | Runs a node from a specific package. |
| `ros2 topic list` | Lists every topic currently active in the ROS 2 graph. |
| `ros2 topic echo <topic>` | Prints messages being published on a topic in real time. |
| `ros2 topic hz <topic>` | Shows the publishing rate of a topic in Hz. |
| `ros2 service list` | Lists every service currently available. |
| `ros2 service call <service> <type> "<request>"` | Sends a request to a service and prints the response. |
| `ros2 node list` | Lists every node currently running. |
| `ros2 node info <node>` | Shows a node's publishers, subscribers, and services. |

## 3. How to Test the Nodes

**Terminal 1 — launch the simulator:**
Start a TurtleBot3 world in Gazebo.

**Terminal 2 — run the autopilot node:**
```bash
cd ~/obstacle_ws
source install/setup.bash
ros2 run obstacle_direction_controller direction_autopilot
```

**Terminal 3 — verify LiDAR data is being received:**
```bash
ros2 topic echo /scan
```

**Terminal 4 — verify velocity commands are being published:**
```bash
ros2 topic echo /cmd_vel
```

**Terminal 5 — test the manual override service:**

Valid direction:
```bash
ros2 service call /set_direction obstacle_direction_interfaces/srv/SetDirection "{direction: 'reverse'}"
```

Invalid direction:
```bash
ros2 service call /set_direction obstacle_direction_interfaces/srv/SetDirection "{direction: 'diagonal'}"
```

## 4. Expected Output

**Node startup:**
```
[INFO] [direction_autopilot]: Direction Autopilot has been started
```

**When an obstacle is detected in front of the robot:**
```
[INFO] [direction_autopilot]: Obstacle detected! Turning.
```

**When the path becomes clear:**
```
[INFO] [direction_autopilot]: Path clear! Moving forward.
```

**Valid override response:**
```
response:
robot_interfaces.srv.SetDirection_Response(success=True, message='Mode set to reverse')
```

**Invalid override response:**
```
response:
robot_interfaces.srv.SetDirection_Response(success=False, message='Invalid direction. Use forward, reverse, left, or right.')
```

**On `/cmd_vel` (streaming at 10 Hz):**
```
linear:
  x: 0.15
  y: 0.0
  z: 0.0
angular:
  x: 0.0
  y: 0.0
  z: 0.0
```

## 5. Demo

The robot successfully navigates the TurtleBot3 world by moving forward until an obstacle is detected within 0.5 m, then rotating in place until the path is clear (> 1.0 m), and resuming forward motion. When the operator sends a valid direction via `/set_direction`, the robot immediately executes the requested command. Invalid directions are rejected with an explanatory message.

*(Demo video: <ADD YOUR VIDEO LINK HERE>)*

## Author

Mohamed Ayman





