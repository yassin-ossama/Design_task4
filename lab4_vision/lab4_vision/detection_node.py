import cv2
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
# الـ messages اللي عملناها
from lab4_interfaces.msg import BBox, BBoxArray


class DetectionNode(Node):
    def __init__(self):
        super().__init__('detection_node')
        self.bridge = CvBridge()
        # تحميل موديل الوشوش (المسار الأصلي بتاعك)
        self.detector = cv2.CascadeClassifier(
            '/usr/share/opencv4/haarcascades/haarcascade_frontalface_default.xml')
        # هنصغّر الصورة للنص قبل الاكتشاف عشان السرعة
        self.scale = 0.5
        # ناشر الصورة والإحداثيات
        self.image_pub = self.create_publisher(Image, '/image_with_detection', 10)
        self.box_pub = self.create_publisher(BBoxArray, '/raw_detection', 10)
        # استقبال الصور (فريم واحد بس عشان ما يتراكمش تأخير)
        self.create_subscription(Image, '/image_raw', self.callback, 1)

    def callback(self, msg):
        # من رسالة ROS لصورة OpenCV
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        # صغّر الصورة
        small = cv2.resize(frame, None, fx=self.scale, fy=self.scale)
        # الموديل بيشتغل على أبيض وأسود
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
        # اكتشاف الوشوش
        faces = self.detector.detectMultiScale(
            gray, scaleFactor=1.2, minNeighbors=5, minSize=(30, 30))
        result = BBoxArray()
        # نسبة الرجوع للحجم الأصلي
        inv = 1.0 / self.scale
        for (x, y, w, h) in faces:
            x, y, w, h = int(x * inv), int(y * inv), int(w * inv), int(h * inv)
            # رسم مربع أخضر
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            # إضافة الإحداثيات للـ list
            result.boxes.append(
                BBox(x=float(x), y=float(y), w=float(w), h=float(h)))
        # نشر النتيجتين
        self.box_pub.publish(result)
        out = self.bridge.cv2_to_imgmsg(frame, 'bgr8')
        # خلي نفس وقت الصورة الأصلية
        out.header = msg.header
        self.image_pub.publish(out)


def main():
    rclpy.init()
    rclpy.spin(DetectionNode())


if __name__ == '__main__':
    main()