import os
from pathlib import Path
import json
import urllib.request

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class VoiceBridge(Node):

    def __init__(self):
        super().__init__('voice_bridge')

        self.url = 'http://localhost:8123/api/services/tts/speak'
        self.token = (
            Path.home() / '.config/ros2_voice_bridge/token'
        ).read_text().strip()

        self.subscription = self.create_subscription(
            String,
            '/voice_announcement',
            self.announce,
            10
        )

        self.get_logger().info('Voice bridge ready')

    def announce(self, msg):

        text = msg.data.strip()
        if not text:
            return

        payload = {
            'device_id': os.getenv('HA_TTS_DEVICE', 'ba2146246d906faf1d196695145ba358'),
            'media_player_entity_id': os.getenv('HA_SPEAKER', 'media_player.home_max'),
            'cache': True,
            'message': text
        }

        request = urllib.request.Request(
            self.url,
            data=json.dumps(payload).encode('utf-8'),
            headers={
                'Authorization': 'Bearer ' + self.token,
                'Content-Type': 'application/json'
            },
            method='POST'
        )

        try:
            with urllib.request.urlopen(request, timeout=10) as response:
                self.get_logger().info(
                    f'Announcement accepted ({response.status}): {text}'
                )

        except Exception as e:
            self.get_logger().error(f'Announcement failed: {e}')


def main(args=None):
    rclpy.init(args=args)
    node = VoiceBridge()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
