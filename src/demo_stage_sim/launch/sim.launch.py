from launch import LaunchDescription
from launch_ros.actions import Node

# 封装终端指令相关
# from launch.actions import ExecuteProcess
# from launch.substitutions import FindExecutable

# 参数声明与获取
# from launch.actions import DeclareLaunchArgument
# from launch.substitutions import LaunchConfiguration

# 文件包含相关
# from launch.actions import IncludeLaunchDescription
# from launch.launch_description_sources import PythonLaunchDescriptionSource

# 分组相关
# from launch_ros.actions import PushRosNamespace
# from launch.actions import GroupAction

# 事件相关
# from launch.event_handlers import OnProcessStart, OnProcessExit
# from launch.actions import RegisterEventHandler, LogInfo

# 获取功能包下share目录路径
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    rviz_path=os.path.join(get_package_share_directory("mycar_navigation2"),"rviz","nav2.rviz")
    return LaunchDescription([
        Node(package="stage_ros2",
             executable="stage_ros2",
             parameters=[{
                 "world_file": os.path.join(
                     get_package_share_directory("demo_stage_sim"), "world/sim.world"
                 ),
                 "one_tf_tree": True
             }])])
        
        # Node(package="rviz2",executable="rviz2",arguments=["-d",rviz_path])    
    
                             
        #remappings=[("/base_scan","scan")])])
