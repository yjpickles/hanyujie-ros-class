#include <ros/ros.h>
// 1. 修正头文件路径（生成的TutorialsConfig.h在my_class_pkg下，不是upros_message）
#include <dynamic_reconfigure/server.h>
#include <my_class_pkg/TutorialsConfig.h>  // 关键修正：包名对应你的功能包my_class_pkg
#include <geometry_msgs/Twist.h>
// 2. 引入boost绑定所需头文件（否则boost::bind报错）
#include <boost/bind/bind.hpp>

// 全局变量：存储动态调整的机器人线速度
double robot_speed = 0.0;

// 3. 修正回调函数的参数类型（匹配头文件的命名空间）
void callback(my_class_pkg::TutorialsConfig &config, uint32_t level)
{
    // 打印动态修改后的参数（优化格式，避免中文乱码）
    ROS_INFO("Reconfigure Request: int=%d, double=%.2f, str=%s, bool=%s, size=%d", 
             config.int_param, 
             config.double_param, 
             config.str_param.c_str(), 
             config.bool_param ? "True" : "False", 
             config.size);
    // 将动态参数（double类型）赋值给机器人速度
    robot_speed = config.double_param;
}

int main(int argc, char **argv) 
{
    // 初始化ROS节点，节点名：dynamic_tutorials
    ros::init(argc, argv, "dynamic_tutorials");
    
    // 4. 修正NodeHandle声明语法（原代码少分号，且变量名写错）
    ros::NodeHandle nh;  // 关键修正：原代码是ros::NodeHandle(nh)，语法错误
    
    // 5. 创建动态参数服务器（修正命名空间，匹配头文件）
    dynamic_reconfigure::Server<my_class_pkg::TutorialsConfig> server;
    dynamic_reconfigure::Server<my_class_pkg::TutorialsConfig>::CallbackType f;

    // 创建发布者：发布/turtle1/cmd_vel话题，消息类型Twist，队列大小10
    ros::Publisher cmd_pub_ = nh.advertise<geometry_msgs::Twist>("/cmd_vel", 10);
    
    // 绑定回调函数：_1和_2分别对应回调函数的两个参数（config和level）
    f = boost::bind(&callback, _1, _2);
    server.setCallback(f);

    ROS_INFO("Dynamic speed node started! Use rqt_reconfigure to adjust speed.");
    
    // 设置循环频率：10Hz（每秒发布10次速度指令）
    ros::Rate rate(10);
    
    // 循环发布速度指令，直到节点关闭
    while(ros::ok())
    {
        // 构造Twist消息（控制海龟移动）
        geometry_msgs::Twist cmd_vel;
        cmd_vel.linear.x = robot_speed;  // 线速度x方向（海龟前进/后退）
        cmd_vel.angular.z = 0.0;         // 角速度z方向（无旋转）
        
        // 发布速度消息
        cmd_pub_.publish(cmd_vel);
        
        // 处理回调（必须调用，否则动态参数修改不生效）
        ros::spinOnce();
        // 按频率休眠
        rate.sleep();
    }
    
    return 0;
}
