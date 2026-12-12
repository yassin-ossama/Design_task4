# مكتبة OpenCV
import cv2
# مكتبة ROS 2
import rclpy
# الأساس لأي node
from rclpy.node import Node
# نوع رسالة الصورة
from sensor_msgs.msg import Image
# بيحوّل بين OpenCV وROS
from cv_bridge import CvBridge


class ImagePublisher(Node):
    def __init__(self):
        # اسم الـ node
        super().__init__('image_publisher')
        # المصدر: '0' يعني الكاميرا، أو مسار فيديو
        self.declare_parameter('source', '0')
        source = self.get_parameter('source').value
        # لو رقم حوّله لـ int
        if source.isdigit():
            source = int(source)
        # فتح الكاميرا أو الفيديو (زي الكود الأصلي)
        self.cap = cv2.VideoCapture(source)
        # لو الكاميرا: اطلب MJPG و30 فريم (لو مش مدعومة بتتجاهل)
        if isinstance(source, int):
            self.cap.set(cv2.CAP_PROP_FOURCC,
                         cv2.VideoWriter_fourcc(*'MJPG'))
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            self.cap.set(cv2.CAP_PROP_FPS, 30)
        # اطبع الـ FPS اللي الكاميرا بتقول عليه
        self.get_logger().info(
            f'Camera reports {self.cap.get(cv2.CAP_PROP_FPS):.1f} FPS')
        self.bridge = CvBridge()
        # هننشر على /image_raw (QoS عادي زي الأول)
        self.pub = self.create_publisher(Image, '/image_raw', 10)
        # نادي timer_callback حوالي 30 مرة في الثانية
        self.create_timer(1 / 30, self.timer_callback)

    def timer_callback(self):
        # اقرا frame
        ok, frame = self.cap.read()
        if not ok:
            # لو الفيديو خلص ارجع للأول
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            self.get_logger().warn('No frame')
            return
        # حوّل الصورة لرسالة ROS
        msg = self.bridge.cv2_to_imgmsg(frame, 'bgr8')
        # ضيف الوقت
        msg.header.stamp = self.get_clock().now().to_msg()
        # انشر الصورة
        self.pub.publish(msg)


def main():
    # تشغيل ROS
    rclpy.init()
    # خلي الـ node شغالة
    rclpy.spin(ImagePublisher())


if __name__ == '__main__':
    main()