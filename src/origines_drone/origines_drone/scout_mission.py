#!/usr/bin/env python3
"""Deterministic mission state machine for the ORIGINES scout drone."""
from enum import Enum
import os
import subprocess

import rclpy
from geometry_msgs.msg import PoseStamped
from nav_msgs.msg import Odometry
from rclpy.node import Node
from std_msgs.msg import String

from .planning import plan_route, route_length


class Phase(Enum):
    WAITING = 'ATTENTE_SOL'
    TAKEOFF = 'DECOLLAGE'
    TRANSIT = 'TRANSIT_OBSERVATION'
    OBSERVE = 'OBSERVATION'
    REPORT = 'SIGNALEMENT'
    RETURN = 'RETOUR'
    LAND = 'ATTERRISSAGE'
    COMPLETE = 'MISSION_TERMINEE'


class ScoutMission(Node):
    """Runs one accelerated, repeatable Terre-Air mission (no pilot input)."""
    def __init__(self):
        super().__init__('scout_mission')
        self.declare_parameter('time_scale', 2.0)
        self.scale = float(self.get_parameter('time_scale').value)
        self.state_pub = self.create_publisher(String, '/drone/state', 10)
        self.odom_pub = self.create_publisher(Odometry, '/drone/odom', 10)
        self.blocked_pub = self.create_publisher(PoseStamped, '/scout/blocked_zone', 10)
        self.started = self.get_clock().now()
        self.last_phase = None
        self.sent_report = False
        self.last_gazebo_update = -1.0
        # The visual rover route is the same A* route which the cooperation
        # node publishes after the report. It is intentionally held still
        # until the scout has sent its observation.
        self.rover_route = plan_route((-1.5, 0.0), (1.5, 0.0), [(0.5, 0.0, 0.3)])
        self.create_timer(0.1, self.tick)
        self.get_logger().info('Mission Terre-Air armee: 0 commande humaine.')

    def phase_at(self, elapsed):
        schedule = ((2, Phase.WAITING), (5, Phase.TAKEOFF), (9, Phase.TRANSIT),
                    (12, Phase.OBSERVE), (13, Phase.REPORT), (17, Phase.RETURN),
                    (20, Phase.LAND))
        for end, phase in schedule:
            if elapsed < end:
                return phase
        return Phase.COMPLETE

    def pose_at(self, elapsed):
        # Flight path: rover side -> observation point -> landing pad.
        if elapsed < 2:
            return -1.45, -0.55, 0.10
        if elapsed < 5:
            return -1.45, -0.55, 0.10 + 1.4 * (elapsed - 2) / 3
        if elapsed < 9:
            t = (elapsed - 5) / 4
            return -1.45 + 1.75 * t, -0.55 + 0.35 * t, 1.5
        if elapsed < 13:
            return 0.30, -0.20, 1.5
        if elapsed < 17:
            t = (elapsed - 13) / 4
            return 0.30 - 1.75 * t, -0.20 - 0.35 * t, 1.5
        if elapsed < 20:
            return -1.45, -0.55, 1.5 - 1.4 * (elapsed - 17) / 3
        return -1.45, -0.55, 0.10

    def rover_pose_at(self, elapsed):
        """Keep the rover still, then visibly follow the replanned detour."""
        if elapsed < 13 or not self.rover_route:
            return -1.5, 0.0, 0.08
        progress = min(1.0, (elapsed - 13) / 7.0)
        index = min(len(self.rover_route) - 1, int(progress * (len(self.rover_route) - 1)))
        x, y = self.rover_route[index]
        return x, y, 0.08

    def set_gazebo_pose(self, model, x, y, z):
        """Move the visible Gazebo model through its official set_pose service.

        The command is deliberately non-blocking: ROS state publication must
        continue even if a user runs the node without Gazebo.
        """
        request = f'name: "{model}", position: {{x: {x:.3f}, y: {y:.3f}, z: {z:.3f}}}'
        try:
            subprocess.Popen(
                ['gz', 'service', '-s', '/world/origines_terre_air/set_pose',
                 '--reqtype', 'gz.msgs.Pose', '--reptype', 'gz.msgs.Boolean',
                 '--timeout', '100', '--req', request],
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                start_new_session=True, env=os.environ.copy())
        except OSError as error:
            self.get_logger().warning(f'Gazebo pose command unavailable: {error}',
                                      throttle_duration_sec=5.0)

    def tick(self):
        elapsed = (self.get_clock().now() - self.started).nanoseconds / 1e9 * self.scale
        phase = self.phase_at(elapsed)
        if phase != self.last_phase:
            self.last_phase = phase
            self.state_pub.publish(String(data=phase.value))
            self.get_logger().info('Drone: ' + phase.value)
        x, y, z = self.pose_at(elapsed)
        odom = Odometry()
        odom.header.stamp = self.get_clock().now().to_msg()
        odom.header.frame_id = 'map'
        odom.child_frame_id = 'drone_base_link'
        odom.pose.pose.position.x, odom.pose.pose.position.y, odom.pose.pose.position.z = x, y, z
        odom.pose.pose.orientation.w = 1.0
        self.odom_pub.publish(odom)
        # Five updates per simulated second make the ascent, flight and rover
        # detour visibly smooth in Gazebo without blocking the ROS executor.
        if elapsed - self.last_gazebo_update >= 0.2:
            self.set_gazebo_pose('origines_drone', x, y, z)
            rx, ry, rz = self.rover_pose_at(elapsed)
            self.set_gazebo_pose('origines_rover', rx, ry, rz)
            self.last_gazebo_update = elapsed
        if phase == Phase.REPORT and not self.sent_report:
            report = PoseStamped()
            report.header = odom.header
            report.pose.position.x, report.pose.position.y = 0.50, 0.0
            report.pose.position.z = 0.30  # radius (m) encoded for this first topic contract
            report.pose.orientation.w = 0.95  # deterministic detection confidence
            self.blocked_pub.publish(report)
            self.sent_report = True
            self.get_logger().info(
                'Obstacle confirme: (0.50, 0.00), rayon 0.30 m, confiance 0.95 | '
                f'rover: detour {route_length(self.rover_route):.2f} m')


def main(args=None):
    rclpy.init(args=args)
    node = ScoutMission()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
