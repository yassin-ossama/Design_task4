import cv2
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge


class ImagePublisher(Node):
    def __init__(self):
        super().__init__('image_publisher_video_test')

        # Set the video file path through a ROS parameter
        self.declare_parameter('source', '')
        source = self.get_parameter('source').value

        # Open the video
        self.cap = cv2.VideoCapture(source)

        if not self.cap.isOpened():
            self.get_logger().error('Could not open video file')
            raise RuntimeError('Video file could not be opened')

        # Get the video's FPS (fall back to 30 if it is not reported)
        fps = self.cap.get(cv2.CAP_PROP_FPS)
        if fps <= 1 or fps > 120:
            fps = 30.0
        self.get_logger().info(f'Video FPS: {fps:.1f}')

        self.bridge = CvBridge()

        # Publish images on /image_raw
        self.pub = self.create_publisher(Image, '/image_raw', 10)

        # Publish at the video's own rate so playback speed is correct
        self.create_timer(1.0 / fps, self.timer_callback)

    def timer_callback(self):
        # Read the next video frame
        ok, frame = self.cap.read()

        if not ok:
            # Restart the video when it reaches the end
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            return

        # The video should already be converted to 640x360, so no resize is needed
        # (resize only if a big video is passed, keeping the aspect ratio)
        if frame.shape[1] > 640:
            scale = 640.0 / frame.shape[1]
            frame = cv2.resize(frame, None, fx=scale, fy=scale)

        # Convert the frame to a ROS image message
        msg = self.bridge.cv2_to_imgmsg(frame, 'bgr8')

        # Add the current timestamp
        msg.header.stamp = self.get_clock().now().to_msg()

        # Publish the image
        self.pub.publish(msg)

    def destroy_node(self):
        self.cap.release()
        super().destroy_node()


def main():
    rclpy.init()

    node = ImagePublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()