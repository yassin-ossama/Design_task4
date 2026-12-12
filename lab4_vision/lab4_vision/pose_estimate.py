
# Math library for calculations
import math

# ROS 2 libraries
import rclpy
from rclpy.node import Node

# Message containing detected bounding boxes
from lab4_interfaces.msg import BBoxArray

# Message for 3D position and orientation
from geometry_msgs.msg import Pose


class PoseEstimate(Node):
    def __init__(self):
        super().__init__('pose_estimate')

        # Approximate real width of a face in meters
        self.face_width = 0.16

        # Assumed horizontal camera field of view (60 degrees)
        self.fov = math.radians(60)

        # Subscribe to detected face coordinates
        self.create_subscription(
            BBoxArray,
            '/raw_detection',
            self.callback,
            10
        )

        # Publish the estimated 3D pose
        self.pose_pub = self.create_publisher(
            Pose,
            '/face_pose',
            10
        )

    def callback(self, msg):

        # Check if any faces were detected
        if len(msg.boxes) == 0:
            return

        # Select the largest detected face
        face = max(msg.boxes, key=lambda box: box.w * box.h)

        # Original image dimensions
        image_width = 640
        image_height = 480

        # Calculate camera focal length in pixels
        fx = image_width / (2.0 * math.tan(self.fov / 2.0))
        fy = fx

        # Center of the image
        cx = image_width / 2.0
        cy = image_height / 2.0

        # Center of the detected face
        u = face.x + face.w / 2.0
        v = face.y + face.h / 2.0

        # Estimate distance from the camera
        z = (fx * self.face_width) / face.w

        # Create a Pose message
        pose = Pose()

        # Calculate the estimated 3D position
        pose.position.x = float((u - cx) * z / fx)
        pose.position.y = float((v - cy) * z / fy)
        pose.position.z = float(z)

        # Set orientation to zero rotation
        pose.orientation.x = 0.0
        pose.orientation.y = 0.0
        pose.orientation.z = 0.0
        pose.orientation.w = 1.0

        # Publish the estimated pose
        self.pose_pub.publish(pose)


def main():
    # Initialize ROS 2
    rclpy.init()

    # Create the node
    node = PoseEstimate()

    # Keep the node running
    rclpy.spin(node)

    # Stop the node and shut down ROS 2
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
