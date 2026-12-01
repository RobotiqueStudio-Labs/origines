#!/usr/bin/env python3
"""Consumes a scout report and makes the rover's new route observable."""
import rclpy
from geometry_msgs.msg import PoseStamped
from nav_msgs.msg import Path
from rclpy.node import Node
from std_msgs.msg import String

from .planning import plan_route, route_length


class CooperationPlanner(Node):
    def __init__(self):
        super().__init__('cooperation_planner')
        self.path_pub = self.create_publisher(Path, '/rover/replanned_path', 10)
        self.state_pub = self.create_publisher(String, '/rover/cooperation_state', 10)
        self.create_subscription(PoseStamped, '/scout/blocked_zone', self.on_blocked, 10)
        self.get_logger().info('Rover: attente du rapport eclaireur.')

    def on_blocked(self, msg):
        radius = max(0.15, msg.pose.position.z)
        obstacle = (msg.pose.position.x, msg.pose.position.y, radius)
        route = plan_route((-1.5, 0.0), (1.5, 0.0), [obstacle])
        if not route:
            self.state_pub.publish(String(data='REPLANIFICATION_ECHOUEE'))
            self.get_logger().error('Aucun trajet sur disponible.')
            return
        path = Path()
        path.header = msg.header
        path.header.frame_id = 'map'
        for x, y in route:
            pose = PoseStamped()
            pose.header = path.header
            pose.pose.position.x, pose.pose.position.y = x, y
            pose.pose.orientation.w = 1.0
            path.poses.append(pose)
        self.path_pub.publish(path)
        summary = f'REPLANIFIE: {len(route)} points, {route_length(route):.2f} m'
        self.state_pub.publish(String(data=summary))
        self.get_logger().info('Rover: ' + summary)


def main(args=None):
    rclpy.init(args=args)
    node = CooperationPlanner()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
