import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2
from vision_msgs.msg import Detection2DArray
from visualization_msgs.msg import Marker, MarkerArray
from std_msgs.msg import String
import numpy as np
import struct
import math
import time

class FusionTracker(Node):
    def __init__(self):
        super().__init__("fusion_tracker")
        self.last_cam = []
        self.last_lidar = []
        self.sub_cam = self.create_subscription(Detection2DArray, "/cam/detections", self.on_cam, 10)
        self.sub_lidar = self.create_subscription(PointCloud2, "/lidar/points", self.on_lidar, 10)
        self.pub_markers = self.create_publisher(MarkerArray, "/fusion/tracks", 10)
        self.pub_states = self.create_publisher(String, "/fusion/states", 10)
        self.get_logger().info("FusionTracker ready")

    def on_cam(self, msg):
        dets=[]
        for d in msg.detections:
            cx=d.bbox.center.x; cy=d.bbox.center.y
            dets.append(np.array([cx, cy]))
        self.last_cam = dets
        self.fuse()

    def on_lidar(self, msg):
        pts=[]
        stride = msg.point_step
        for i in range(msg.width):
            off = i * stride
            try:
                x,y,z,intensity = struct.unpack_from("ffff", msg.data, off)
                pts.append([x,z])
            except:
                continue
        if pts:
            pts=np.array(pts)
            cen=pts.mean(axis=0)
            self.last_lidar=[cen]
        else:
            self.last_lidar=[]
        self.fuse()

    def fuse(self):
        if not self.last_cam or not self.last_lidar:
            return
        cam=self.last_cam[0]
        lid=self.last_lidar[0]
        state={"cam": cam.tolist(), "lidar": lid.tolist(), "stamp": time.time()}
        self.publish_state(state)

    def publish_state(self, s):
        ma=MarkerArray()
        m=Marker()
        m.header.frame_id="map"
        m.id=0
        m.type=Marker.SPHERE
        lx=s["lidar"][0]; lz=s["lidar"][1]
        m.pose.position.x=float(lx)
        m.pose.position.y=0.0
        m.pose.position.z=float(lz)
        m.scale.x=m.scale.y=m.scale.z=0.3
        m.color.g=1.0; m.color.a=1.0
        ma.markers.append(m)
        self.pub_markers.publish(ma)
        self.pub_states.publish(String(data=str(s)))

def main():
    rclpy.init()
    node=FusionTracker()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__=="__main__":
    main()
