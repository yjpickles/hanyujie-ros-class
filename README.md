第五周之后的代码在另一个仓库
https://github.com/yjpickles/ros


# 编译（首次编译需执行）
catkin_make

# 加载环境（每个新终端启动节点前必须执行！）
source devel/setup.bash

# （可选）给Python脚本添加可执行权限（仅需执行1次）
chmod +x src/my_class_pkg/scripts/*.py





模块 1：自定义消息发布 & 订阅
# 终端1：启动ROS核心
roscore

# 终端2：启动消息发布者（C++）
rosrun my_class_pkg msg_publisher_node

# 终端3：启动消息订阅者（C++）
rosrun my_class_pkg msg_subscriber_node




模块 2：自定义服务端 & 客户端
# 终端1：启动ROS核心
roscore

# 终端2：启动服务端（Python）
rosrun my_class_pkg ros_server.py

# 终端3：启动客户端（C++）
rosrun my_class_pkg ros_client_node




模块 3：自定义 Action 服务端 & 客户端
# 终端1：启动ROS核心
roscore

# 终端2：启动Action服务端（Python）
rosrun my_class_pkg ros_action_server.py

# 终端3：启动Action客户端（Python）
rosrun my_class_pkg ros_action_client.py
