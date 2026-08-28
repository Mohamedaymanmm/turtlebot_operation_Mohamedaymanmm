import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
from obstacle_direction_interfaces.srv import SetDirection

class DirectionAutopilotNode(Node):
    def __init__(self):
        super().__init__("direction_autopilot")
        self.subscribe_ = self.create_subscription(LaserScan, "/scan", self.callback, 10)
        self.get_logger().info("Direction Autopilot has been started")
        self.publisher_ = self.create_publisher(Twist,"/cmd_vel",10)
        self.timer_ = self.create_timer(0.1,self.control_loop)
        self.mode = "forward"
        self.front_distance = float('inf')
        self.manual_override = False
        self.service_ = self.create_service(SetDirection, "/set_direction", self.set_direction_callback)

    def callback(self, msg):
        self.front_distance = msg.ranges[0]
        
        if self.manual_override:
            return
        
        if self.mode == "forward" and self.front_distance < 0.5:
            self.mode = "turn"
            self.get_logger().info("Obstacle detected! Turning.")
        elif self.mode == "turn" and self.front_distance > 1.0:
            self.mode = "forward"
            self.get_logger().info("Path clear! Moving forward.")

    def control_loop(self):
        msg = Twist()
        if self.mode == "forward":
            msg.linear.x = 0.15
            msg.angular.z = 0.0
        elif self.mode == "reverse":
            msg.linear.x = -0.15
            msg.angular.z = 0.0
        elif self.mode == "left":
            msg.linear.x = 0.0
            msg.angular.z = 0.5
        elif self.mode == "right":
            msg.linear.x = 0.0
            msg.angular.z = -0.5
        elif self.mode == "turn":
            msg.linear.x = 0.0
            msg.angular.z = 0.5
        self.publisher_.publish(msg)

    def set_direction_callback(self,request,response):
        valid_directions = ["forward","reverse", "left","right"]
        if request.direction in valid_directions:
            self.mode = request.direction
            self.manual_override = True
            response.success = True
            response.message = f"Mode set to {request.direction}"
            self.get_logger().info(f"Manual override: mode set to {request.direction}")

        else:
            response.success = False
            response.message = "Can't move"
            self.get_logger().warn(f"Invalid direction received: {request.direction}")
        return response


def main(args=None):
    rclpy.init(args=args)
    node = DirectionAutopilotNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()