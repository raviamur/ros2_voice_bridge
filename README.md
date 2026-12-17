# ROS 2 Voice Bridge — v1.0

Generic voice announcement service for ROS 2 systems.

## Architecture

ROS 2 -> Home Assistant REST API -> Google Home

## ROS 2 interface

Topic: /voice_announcement
Type: std_msgs/msg/String

## Example

ros2 topic pub --once /voice_announcement std_msgs/msg/String \
  "{data: 'Destination reached.'}"

## Deployment

Host: Om, Ubuntu 22.04
Home Assistant: Docker container, port 8123
Default speaker: media_player.home_max

Authentication token:
~/.config/ros2_voice_bridge/token

Optional environment overrides:
HA_TTS_DEVICE
HA_SPEAKER

The token must never be committed to Git.

## Service management

systemctl --user start ros2-voice-bridge
systemctl --user stop ros2-voice-bridge
systemctl --user restart ros2-voice-bridge
systemctl --user status ros2-voice-bridge
journalctl --user -u ros2-voice-bridge -f

## Design principle

Independent of robot motion, control and navigation.
Any compatible ROS 2 publisher can request speech.
