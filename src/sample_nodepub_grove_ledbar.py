#!/usr/bin/env python
from re import I
import rospy
from rospy.topics import Publisher
from std_msgs.msg import Int32MultiArray

if __name__ == '__main__':
    rospy.init_node('msg_ledbar')
    pub = rospy.Publisher('msg_ledbar', Int32MultiArray, queue_size=1)

    i = 1
    j = 1

    state_ledbar=Int32MultiArray()

    rate = rospy.Rate(1)
    while not rospy.is_shutdown():
        state_ledbar.data = [i, j]
        pub.publish(state_ledbar)

        i=i+1

        if i==10:
            i=1
            if j==0:
                j=1
            else:
                j=0

        rate.sleep()