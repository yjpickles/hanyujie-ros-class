cmake_minimum_required(VERSION 3.0.2)
project(my_class_pkg)

find_package(catkin REQUIRED COMPONENTS
  roscpp
  rospy
  std_msgs
  message_generation  # 已正确添加，保留
  # === Action 新增 ===
  actionlib          # Action 核心功能依赖
  actionlib_msgs     # Action 消息结构依赖
  dynamic_reconfigure
)

generate_dynamic_reconfigure_options(
  cfg/Tutorials.cfg
)
# 配置自定义消息（DIRECTORY msg 可省略，默认就是msg目录，保留也没问题）
add_message_files(
  DIRECTORY msg
  FILES MyMessage.msg
)

add_service_files(
  DIRECTORY srv
  FILES MyServiceMsg.srv
)

# === Action 新增 ===
# 声明自定义 Action 文件（需先创建 action 目录和 MyAction.action 文件）
add_action_files(
  DIRECTORY action  # Action 文件存放目录（手动创建）
  FILES MyAction.action  # 你的 Action 文件名（自定义）
)

# 生成消息/服务/Action（依赖 std_msgs + actionlib_msgs）
generate_messages(
  DEPENDENCIES
  std_msgs
  # === Action 新增 ===
  actionlib_msgs  # Action 生成必须依赖此包
)

# 修复1：catkin_package补全依赖（新增 Action 运行时依赖）
catkin_package(
  CATKIN_DEPENDS 
  roscpp 
  rospy 
  std_msgs 
  message_runtime
  # === Action 新增 ===
  actionlib        # Action 运行时核心依赖
  actionlib_msgs   # Action 消息运行时依赖
)

include_directories(include ${catkin_INCLUDE_DIRS})

# 原有节点配置（保留）
add_executable(ros_publisher_node src/ros_publisher.cpp)
target_link_libraries(ros_publisher_node ${catkin_LIBRARIES})

add_executable(ros_subscriber_node src/ros_subscriber.cpp)
target_link_libraries(ros_subscriber_node ${catkin_LIBRARIES})

add_executable(msg_publisher_node src/msg_publisher.cpp)
target_link_libraries(msg_publisher_node ${catkin_LIBRARIES})

# 修复2：核心！为msg_publisher_node添加消息生成依赖
add_dependencies(msg_publisher_node 
  ${${PROJECT_NAME}_EXPORTED_TARGETS}  # 依赖自定义消息/服务/Action生成目标
  ${catkin_EXPORTED_TARGETS}           
)

# ========== 关键新增：为msg_subscriber_node添加依赖 ==========
add_executable(msg_subscriber_node src/msg_subscriber.cpp)
target_link_libraries(msg_subscriber_node ${catkin_LIBRARIES})
add_dependencies(msg_subscriber_node 
  ${${PROJECT_NAME}_EXPORTED_TARGETS} 
  ${catkin_EXPORTED_TARGETS}
)

# ========== 新增：为服务端/客户端添加依赖（用到MyServiceMsg） ==========
add_executable(ros_server_node src/ros_server.cpp)
target_link_libraries(ros_server_node ${catkin_LIBRARIES})
add_dependencies(ros_server_node 
  ${${PROJECT_NAME}_EXPORTED_TARGETS} 
  ${catkin_EXPORTED_TARGETS}
)

add_executable(ros_client_node src/ros_client.cpp)
target_link_libraries(ros_client_node ${catkin_LIBRARIES})
add_dependencies(ros_client_node 
  ${${PROJECT_NAME}_EXPORTED_TARGETS} 
  ${catkin_EXPORTED_TARGETS}
)
add_executable(ros_action_server src/ros_action_server.cpp)
target_link_libraries(ros_action_server ${catkin_LIBRARIES})
add_executable(ros_action_client src/ros_action_client.cpp)
target_link_libraries(ros_action_client ${catkin_LIBRARIES})
add_executable(ros_bump_node src/ros_bump.cpp)
target_link_libraries(ros_bump_node ${catkin_LIBRARIES})
# 可选：为其他节点添加依赖（如果用到自定义消息/服务）
# add_dependencies(ros_publisher_node ${${PROJECT_NAME}_EXPORTED_TARGETS} ${catkin_EXPORTED_TARGETS})
# add_dependencies(ros_subscriber_node ${${PROJECT_NAME}_EXPORTED_TARGETS} ${catkin_EXPORTED_TARGETS})
add_executable(ros_param src/ros_param.cpp)
target_link_libraries(ros_param ${catkin_LIBRARIES})
add_executable(dynamic_reconfigure_node src/dynamic_reconfigure.cpp)
add_dependencies(dynamic_reconfigure_node ${PROJECT_NAME}_gencfg)
target_link_libraries(dynamic_reconfigure_node ${catkin_LIBRARIES})
add_executable(ros_dynamic_speed_node src/ros_dynamic_speed.cpp)
add_dependencies(ros_dynamic_speed_node my_class_pkg_gencfg)
target_link_libraries(ros_dynamic_speed_node ${catkin_LIBRARIES} ${upros_message_LIBRARIES})

