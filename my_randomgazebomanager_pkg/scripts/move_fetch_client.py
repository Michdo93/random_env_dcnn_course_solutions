#!/usr/bin/env python
import os
import rospy
import sys
from geometry_msgs.msg import Pose
from move_fetch import MoveFetch
import copy
from rviz_markers import MarkerBasicsArray
from rviz_markers import MarkerBasics
import yaml
import rospkg
import random

class MoveFetchClient(object):
    
    def __init__(self):
        rospy.logwarn("Creating MoveFetchObject")
        self.move_fetch_object = MoveFetch()
        
        

    def move_endeffector(self, position_XYZ, orientation_XYZW):
        """
        Move the arm through the EndEffector to the position given, orientation set
        """
        rospy.logwarn("START Move ENd Effector")
        
        pose_requested = Pose()
        pose_requested.position.x = position_XYZ[0]
        pose_requested.position.y = position_XYZ[1]
        pose_requested.position.z = position_XYZ[2]
        
        pose_requested.orientation.x = orientation_XYZW[0]
        pose_requested.orientation.y = orientation_XYZW[1]
        pose_requested.orientation.z = orientation_XYZW[2]
        pose_requested.orientation.w = orientation_XYZW[3]
        
        joints_array_requested = [0.0] * 7
        
        movement_type_name = "TCP"
        
        self.move_fetch_object.move_center( pose_requested=pose_requested,
                                            joints_array_requested=joints_array_requested,
                                            movement_type_requested=movement_type_name)
        
        rospy.logwarn("END Move End Effector")
        
        return True
        
    def move_joints(self, joints_config):
        """
        Move the arm joints to the specified configuration.
        """
        rospy.logwarn("START Move Joints")
        
        pose_requested = Pose()
        movement_type_name = "JOINTS"
        
        self.move_fetch_object.move_center( pose_requested=pose_requested,
                                            joints_array_requested=joints_config,
                                            movement_type_requested=movement_type_name)
        
        rospy.logwarn("END Move Joints")
        
        return True
        
    def move_torso(self,torso_height):
        """
        Move torso
        """
        rospy.logwarn("START Move Torso")
        
        pose_requested = Pose()
        joints_array_requested = [torso_height]
        movement_type_name = "TORSO"
        
        self.move_fetch_object.move_center( pose_requested=pose_requested,
                                            joints_array_requested=joints_array_requested,
                                            movement_type_requested=movement_type_name)
        
        return True
        
    def move_gripper(self,gripper_x, max_effort):
        
        rospy.logwarn("START Move Gripper")
        
        pose_requested = Pose()
        joints_array_requested = [gripper_x,max_effort]
        movement_type_name = "GRIPPER"
        
        self.move_fetch_object.move_center( pose_requested=pose_requested,
                                            joints_array_requested=joints_array_requested,
                                            movement_type_requested=movement_type_name)
        
        return True
        
    def go_to_safe_arm_pose(self):
        """
        Moves arm to sage position
        """
        print ("Going to Sage Grasp Init Pose...")
        init_joints_config  = [-1.57, -0.9, 0, 0.9, 0.0, 1.57, 0.0]
        self.move_joints(init_joints_config)
        
    def move_tcp_to_random_pose(self,x_range,y_range,z_range, orientation_XYZW):
        """
        Moves TCP to a random pose inside the range given
        """
        x_random = random.uniform(x_range[0], x_range[1])
        y_random = random.uniform(y_range[0], y_range[1])
        z_random = random.uniform(z_range[0], z_range[1])
        position_XYZ = [x_random,y_random,z_random]
        
        self.move_endeffector(position_XYZ, orientation_XYZW)
        


if __name__ == '__main__':
    rospy.init_node('fetch_move_client_node', anonymous=True, log_level=rospy.INFO)
    
    
    #test_grasp()
    test_range_world_movements()