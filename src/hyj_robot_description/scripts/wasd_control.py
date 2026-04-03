#!/usr/bin/env python
import rospy
from geometry_msgs.msg import Twist
import sys, termios, tty

# WASD控制说明
print("=== WASD 控制机器人 ===")
print("W 前进  S 后退")
print("A 左转  D 右转")
print("Q 停止  CTRL+C 退出")

def getKey():
    tty.setraw(sys.stdin.fileno())
    key = sys.st.read(1)
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
    return key

if __name__ == "__main__":
    settings = termios.tcgetattr(sys.stdin)
    rospy.init_node('wasd_robot_control')
    pub = rospy.Publisher('cmd_vel', Twist, queue_size=1)
    
    while not rospy.is_shutdown():
        key = getKey()
        twist = Twist()
        
        if key == 'w':
            twist.linear.x = 0.3   # 前进
        elif key == 's':
            twist.linear.x = -0.3  # 后退
        elif key == 'a':
            twist.angular.z = 0.5  # 左转
        elif key == 'd':
            twist.angular.z = -0.5 # 右转
        elif key == 'q':
            twist.linear.x = 0
            twist.angular.z = 0     # 停止
        
        pub.publish(twist)
