#!/usr/bin/env python3
"""ORIGINES — Mission de vol SITL ArduPilot, sans commandes manuelles.

The script connects to ArduPilot's MAVLink endpoint after SITL starts. It does
not move a Gazebo model: ArduPilot calculates the motor outputs and the
official ArduPilot Gazebo plugin applies them to the physical Iris model.
"""
import argparse
import sys
import time

from pymavlink import mavutil


TAKEOFF_ALTITUDE_M = 5.0
OUTBOUND_NORTH_M = 8.0
POSITION_ONLY = 0b0000111111111000
ARM_COMMAND = mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM


def line(message):
    print(f'[ORIGINES · SITL] {message}', flush=True)


def text_from(message):
    """Return MAVLink STATUSTEXT safely across pymavlink versions."""
    value = message.text
    if isinstance(value, bytes):
        return value.decode('utf-8', errors='replace').rstrip('\0')
    return str(value).rstrip('\0')


def mav_result_name(result):
    enum = mavutil.mavlink.enums['MAV_RESULT'].get(result)
    return enum.name if enum else str(result)


def report_controller_message(message, seen_status):
    """Expose the controller's own decision in the recording terminal."""
    message_type = message.get_type()
    if message_type == 'STATUSTEXT':
        status = text_from(message)
        if status and status not in seen_status:
            seen_status.add(status)
            line(f'ArduPilot · {status}')
    elif message_type == 'COMMAND_ACK':
        command = getattr(message, 'command', None)
        if command in (ARM_COMMAND, mavutil.mavlink.MAV_CMD_NAV_TAKEOFF):
            line(f'ArduPilot · accusé de réception commande {command}: '
                 f'{mav_result_name(message.result)}')


def wait_message(vehicle, accepted, timeout, label):
    deadline = time.monotonic() + timeout
    last_telemetry = 0.0
    seen_status = set()
    while time.monotonic() < deadline:
        message = vehicle.recv_match(blocking=True, timeout=0.5)
        if message is None:
            continue
        report_controller_message(message, seen_status)
        now = time.monotonic()
        if message.get_type() == 'GLOBAL_POSITION_INT' and now - last_telemetry >= 1.0:
            line(f'télémétrie: altitude relative {message.relative_alt / 1000:.2f} m '
                 f'· mode {vehicle.flightmode}')
            last_telemetry = now
        if accepted(message):
            return message
    raise TimeoutError(f'expiration: {label}')


def command_takeoff(vehicle, altitude):
    vehicle.mav.command_long_send(
        vehicle.target_system, vehicle.target_component,
        mavutil.mavlink.MAV_CMD_NAV_TAKEOFF, 0,
        0, 0, 0, 0, 0, 0, altitude)


def goto_local(vehicle, north, east, altitude):
    """Fly to a local-NED position while ArduPilot remains in GUIDED."""
    vehicle.mav.set_position_target_local_ned_send(
        0, vehicle.target_system, vehicle.target_component,
        mavutil.mavlink.MAV_FRAME_LOCAL_NED, POSITION_ONLY,
        north, east, -altitude, 0, 0, 0, 0, 0, 0, 0, 0)


def arm(vehicle):
    """Request a normal, safety-checked ArduPilot arm and prove the result."""
    vehicle.mav.command_long_send(
        vehicle.target_system, vehicle.target_component,
        ARM_COMMAND, 0,
        1, 0, 0, 0, 0, 0, 0)
    wait_message(vehicle, lambda _message: vehicle.motors_armed(), 35, 'armement')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--connect', default='tcp:127.0.0.1:5760')
    args = parser.parse_args()

    line('connexion au contrôleur de vol ArduPilot…')
    vehicle = mavutil.mavlink_connection(args.connect, autoreconnect=True)
    vehicle.wait_heartbeat(timeout=45)
    line(f'SITL connecté · système {vehicle.target_system} · composant {vehicle.target_component}')
    vehicle.mav.request_data_stream_send(
        vehicle.target_system, vehicle.target_component,
        mavutil.mavlink.MAV_DATA_STREAM_ALL, 10, 1)

    line('ÉTAT 1/6 · attente du verrou GPS et de l’estimation de position…')
    wait_message(
        vehicle,
        lambda m: m.get_type() == 'GPS_RAW_INT' and m.fix_type >= 3,
        60, 'verrou GPS')
    line('GPS verrouillé · stabilisation de l’estimateur (8 s)')
    time.sleep(8)
    line('ÉTAT 2/6 · passage en GUIDED')
    vehicle.set_mode('GUIDED')
    wait_message(
        vehicle,
        lambda m: m.get_type() == 'HEARTBEAT' and vehicle.flightmode == 'GUIDED',
        15, 'mode GUIDED')

    line('ÉTAT 3/6 · contrôles pré-vol validés · demande d’armement')
    arm(vehicle)
    line('MOTEURS ARMÉS · propulsion sous contrôle ArduPilot')

    line(f'ÉTAT 4/6 · DÉCOLLAGE · cible {TAKEOFF_ALTITUDE_M:.1f} m')
    command_takeoff(vehicle, TAKEOFF_ALTITUDE_M)
    wait_message(
        vehicle,
        lambda m: m.get_type() == 'GLOBAL_POSITION_INT'
        and m.relative_alt >= int((TAKEOFF_ALTITUDE_M - 0.5) * 1000),
        45, 'montée')
    line('VOL STATIONNAIRE · hauteur atteinte')
    time.sleep(4)

    line(f'ÉTAT 5/6 · TRANSIT · point d’observation à {OUTBOUND_NORTH_M:.1f} m')
    goto_local(vehicle, OUTBOUND_NORTH_M, 0.0, TAKEOFF_ALTITUDE_M)
    wait_message(
        vehicle,
        lambda m: m.get_type() == 'LOCAL_POSITION_NED'
        and abs(m.x - OUTBOUND_NORTH_M) < 1.0 and abs(m.y) < 1.0,
        50, 'point d’observation')
    line('OBSERVATION · maintien en position')
    time.sleep(4)

    line('RETOUR · point de décollage')
    goto_local(vehicle, 0.0, 0.0, TAKEOFF_ALTITUDE_M)
    wait_message(
        vehicle,
        lambda m: m.get_type() == 'LOCAL_POSITION_NED'
        and abs(m.x) < 1.0 and abs(m.y) < 1.0,
        50, 'retour')

    line('ÉTAT 6/6 · ATTERRISSAGE · mode LAND')
    vehicle.set_mode('LAND')
    wait_message(
        vehicle,
        lambda _m: not vehicle.motors_armed(),
        60, 'atterrissage')
    line('MISSION TERMINÉE · drone au sol · 0 commande humaine')


if __name__ == '__main__':
    try:
        main()
    except (TimeoutError, KeyboardInterrupt) as error:
        line(f'MISSION ARRÊTÉE · {error}')
        sys.exit(1)
