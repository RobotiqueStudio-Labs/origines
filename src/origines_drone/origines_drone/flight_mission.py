#!/usr/bin/env python3
"""Autonomous, visible flight sequence for the ORIGINES scout drone.

The mission commands Gazebo's official ``set_pose`` service directly. This is
deliberate for the filmable first flight: every logged state has a visible,
smooth position in Gazebo, independent of flight-controller tuning.
"""
import os
import subprocess

import rclpy
from nav_msgs.msg import Odometry
from rclpy.node import Node
from std_msgs.msg import String


class FlightMission(Node):
    def __init__(self):
        super().__init__('flight_mission')
        self.state_pub = self.create_publisher(String, '/drone/state', 10)
        self.started = self.get_clock().now()
        self.last_phase = None
        self.create_timer(0.20, self.tick)
        self.get_logger().info('ORIGINES FLIGHT TEST armed: autonomous Gazebo trajectory.')

    def set_gazebo_pose(self, x, y, z, yaw):
        """Synchronously set the next keyframe so Gazebo visibly follows it."""
        half_yaw = yaw / 2.0
        request = (
            'name: "origines_drone", '
            f'position: {{x: {x:.3f}, y: {y:.3f}, z: {z:.3f}}}, '
            f'orientation: {{z: {__import__("math").sin(half_yaw):.5f}, '
            f'w: {__import__("math").cos(half_yaw):.5f}}}'
        )
        try:
            subprocess.run(
                ['gz', 'service', '-s', '/world/origines_flight_lab/set_pose',
                 '--reqtype', 'gz.msgs.Pose', '--reptype', 'gz.msgs.Boolean',
                 '--timeout', '300', '--req', request],
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL, timeout=0.6, check=False,
                env=os.environ.copy())
        except (OSError, subprocess.TimeoutExpired) as error:
            self.get_logger().warning(f'Gazebo pose command unavailable: {error}',
                                      throttle_duration_sec=2.0)

    def command_at(self, t):
        """Return phase and a smooth cinematic keyframe (x, y, z, yaw)."""
        def lerp(a, b, amount):
            return a + (b - a) * amount

        if t < 2:
            return 'AUTOTEST_MOTEURS', 0.0, 0.0, 0.85, 0.0
        if t < 6:
            return 'DECOLLAGE_1_8M', 0.0, 0.0, lerp(0.85, 2.45, (t - 2) / 4), 0.0
        if t < 10:
            return 'VOL_STATIONNAIRE', 0.0, 0.0, 2.45, 0.0
        if t < 15:
            p = (t - 10) / 5
            return 'TRANSIT_AVANT', lerp(0.0, 2.3, p), lerp(0.0, 0.8, p), 2.45, lerp(0.0, .25, p)
        if t < 19:
            return 'OBSERVATION_LATERALE', 2.3, 0.8, 2.45, .25
        if t < 24:
            p = (t - 19) / 5
            return 'RETOUR', lerp(2.3, 0.0, p), lerp(.8, 0.0, p), 2.45, lerp(.25, 0.0, p)
        if t < 29:
            return 'ATTERRISSAGE', 0.0, 0.0, lerp(2.45, .85, (t - 24) / 5), 0.0
        return 'MISSION_TERMINEE', 0.0, 0.0, .85, 0.0

    def tick(self):
        t = (self.get_clock().now() - self.started).nanoseconds / 1e9
        phase, x, y, z, yaw = self.command_at(t)
        if phase != self.last_phase:
            self.last_phase = phase
            self.state_pub.publish(String(data=phase))
            self.get_logger().info('Drone: ' + phase)
        self.set_gazebo_pose(x, y, z, yaw)


def main(args=None):
    rclpy.init(args=args)
    node = FlightMission()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
