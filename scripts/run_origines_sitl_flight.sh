#!/usr/bin/env bash
# ORIGINES — one-command professional ArduPilot SITL / Gazebo flight demo.
set -euo pipefail

ORIGINES_ROOT="/home/eures-eric"
PLUGIN_ROOT="$ORIGINES_ROOT/gz_ws"
ARDUPILOT_ROOT="$ORIGINES_ROOT/ardupilot"
PYTHON_SITL="$ORIGINES_ROOT/venv-ardupilot/bin/python"
SITL_STATE_DIR="$ORIGINES_ROOT/origines_ws/.sitl-origines"
COPTER_DEFAULTS="$ARDUPILOT_ROOT/Tools/autotest/default_params/copter.parm"
IRIS_DEFAULTS="$ARDUPILOT_ROOT/Tools/autotest/default_params/gazebo-iris.parm"
ORIGINES_SITL_DEFAULTS="$ORIGINES_ROOT/origines_ws/scripts/origines_sitl.parm"
ARDUCOPTER_BIN="$ARDUPILOT_ROOT/build/sitl/bin/arducopter"

export GZ_VERSION=jetty
export GZ_PARTITION="origines-sitl-$$"
export GZ_SIM_SYSTEM_PLUGIN_PATH="$PLUGIN_ROOT/build:${GZ_SIM_SYSTEM_PLUGIN_PATH:-}"
export GZ_SIM_RESOURCE_PATH="$PLUGIN_ROOT/src/ardupilot_gazebo/models:$PLUGIN_ROOT/src/ardupilot_gazebo/worlds:${GZ_SIM_RESOURCE_PATH:-}"

stop_session() {
  local process_id="${1:-}"
  [[ -z "$process_id" ]] && return
  kill -INT -- "-$process_id" 2>/dev/null || kill -INT "$process_id" 2>/dev/null || true
  for _ in 1 2 3; do
    kill -0 "$process_id" 2>/dev/null || return
    sleep 1
  done
  kill -TERM -- "-$process_id" 2>/dev/null || kill -TERM "$process_id" 2>/dev/null || true
}

cleanup() {
  printf '\n[ORIGINES · SITL] arrêt de la simulation\n'
  stop_session "${SITL_PID:-}"
  stop_session "${GAZEBO_PID:-}"
}
trap cleanup INT TERM EXIT

if ss -ltnH 'sport = :5760' | grep -q . || ss -lunH 'sport = :9002' | grep -q .; then
  printf '[ORIGINES · SITL] Une ancienne session utilise déjà les ports 5760 ou 9002. Ferme-la avant de relancer.\n' >&2
  exit 2
fi

printf '[ORIGINES · SITL] Gazebo Jetty + plugin officiel ArduPilot\n'
setsid gz sim -r "$PLUGIN_ROOT/src/ardupilot_gazebo/worlds/iris_runway.sdf" > /tmp/origines_gazebo_sitl.log 2>&1 &
GAZEBO_PID=$!

printf '[ORIGINES · SITL] démarrage ArduCopter SITL\n'
mkdir -p "$SITL_STATE_DIR"
(
  cd "$SITL_STATE_DIR"
  exec setsid "$ARDUCOPTER_BIN" \
    -w --model JSON --speedup 1 --slave 0 \
    --defaults "$COPTER_DEFAULTS,$IRIS_DEFAULTS,$ORIGINES_SITL_DEFAULTS" \
    --sim-address=127.0.0.1 -I0
) > /tmp/origines_ardupilot_sitl.log 2>&1 &
SITL_PID=$!

# SITL opens its MAVLink TCP endpoint while Gazebo completes its first frames.
sleep 8
if ! kill -0 "$SITL_PID" 2>/dev/null; then
  printf '[ORIGINES · SITL] ArduCopter n’a pas démarré. Consulte /tmp/origines_ardupilot_sitl.log\n' >&2
  exit 1
fi
"$PYTHON_SITL" "$ORIGINES_ROOT/origines_ws/scripts/origines_sitl_flight.py"

printf '[ORIGINES · SITL] Démo terminée. Gazebo reste ouvert pour la capture. Ctrl+C pour arrêter.\n'
wait "$GAZEBO_PID"
