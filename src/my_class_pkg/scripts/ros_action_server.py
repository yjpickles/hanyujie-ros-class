#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import rospy
import actionlib
from my_class_pkg.msg import MyActionAction, MyActionGoal, MyActionResult, MyActionFeedback

class MyActionServer(object):
    # 构造函数：缩进4个空格
    def __init__(self, name):
        self._action_name = name
        self._as = actionlib.SimpleActionServer(
            self._action_name, 
            MyActionAction, 
            execute_cb=self.executeCB, 
            auto_start=False
        )
        self._as.start()
        self._feedback = MyActionFeedback()
        self._result = MyActionResult()

    # 执行回调函数：缩进4个空格
    def executeCB(self, goal):
        r = rospy.Rate(1)  # 1Hz，每秒执行一次
        success = True

        # 执行动作：for循环缩进8个空格（属于executeCB函数）
        for i in range(1, 11):
            # 检查是否被取消：缩进12个空格（属于for循环）
            if self._as.is_preempt_requested():
                rospy.loginfo('{}: Preempted'.format(self._action_name))
                self._as.set_preempted()
                success = False
                break  # 退出循环，不再执行后续步骤
            
            # 核心：更新反馈（缩进12个空格，和if同级，不在break内！）
            self._feedback.progress = i * 10
            rospy.loginfo('{}: Executing, progress = {}%'.format(self._action_name, self._feedback.progress))
            self._as.publish_feedback(self._feedback)
            r.sleep()  # 休眠1秒

        # 发送结果：缩进8个空格（for循环结束后执行，和for同级）
        if success:
            self._result.success = True
            rospy.loginfo('{}: Succeeded'.format(self._action_name))
            self._as.set_succeeded(self._result)

# 主程序：无缩进（和class同级）
if __name__ == '__main__':
    rospy.init_node('my_server')
    server = MyActionServer('my_action')
    rospy.loginfo("Action服务端已启动，等待目标请求...")
    rospy.spin()
