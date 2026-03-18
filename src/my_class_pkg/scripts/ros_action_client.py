#!/usr/bin/env python3
# -*- coding: utf-8 -*-  # 避免中文乱码（可选但推荐）
import rospy
import actionlib
from my_class_pkg.msg import MyActionAction, MyActionGoal, MyActionResult, MyActionFeedback

# 反馈回调函数：缩进4个空格
def feedback_cb(feedback):
    rospy.loginfo('Progress: {}%'.format(feedback.progress))

if __name__ == '__main__':
    # 初始化节点（缩进4个空格）
    rospy.init_node('my_client')
    
    # 创建Action客户端（话题名要和服务端一致：my_action）
    client = actionlib.SimpleActionClient('my_action', MyActionAction)
    rospy.loginfo("Waiting for action server to start...")
    
    # 等待服务端启动（设置超时，避免卡死）
    if not client.wait_for_server(rospy.Duration(10.0)):
        rospy.logerr("Action server not found!")
        exit(1)  # 超时退出
    
    # 修复1：拆分单行多语句（核心语法错误）
    # 创建动作目标
    goal = MyActionGoal()
    # 注意：object_name 必须和你的 MyAction.action 的 Goal 部分字段匹配！
    # 如果你的 MyAction.action 没有 object_name 字段，删除下面这行！
    # goal.object_name = 'world'  
    
    # 发送目标日志（单独一行）
    rospy.loginfo('Sending goal...')
    
    # 发送目标并指定反馈回调
    client.send_goal(goal, feedback_cb=feedback_cb)
    
    # 修复2：添加超时等待结果（避免无限等待）
    finished = client.wait_for_result(rospy.Duration(30.0))
    if not finished:
        rospy.logerr("Action did not finish before timeout!")
        client.cancel_goal()  # 取消未完成的目标
        exit(1)
    
    # 输出结果
    result = client.get_result()
    if result.success:
        rospy.loginfo('Action succeeded')
    else:
        rospy.loginfo('Action failed')
