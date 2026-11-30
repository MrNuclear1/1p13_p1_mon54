# !/usr/bin/env python3
# coding: utf-8
# --------------------------------------------------------------------------------

import sys

sys.path.append("../")

from time import sleep
from Common.qarm_interface_wrapper import *

GRIPPER_IMPLEMENTATION = 1
arm = QArmInterface(GRIPPER_IMPLEMENTATION)
scan_barcode = BarcodeScanner.scan_barcode

# --------------------------------------------------------------------------------
# STUDENT CODE BEGINS
# ---------------------------------------------------------------------------------



##[0.04156868013291818, -0.4338877917384765, 0.4586449691769377]
# OVER THE BIN POSITION
arm.home()
time.sleep(1)
arm.rotate_gripper(-2000)
time.sleep(1)
arm.rotate_wrist(158)

arm.rotate_gripper(720)
time.sleep(1)
arm.set_arm_position([0.6576581522200089, 0.2683558926818216, 0.24587987044068113])
time.sleep(1)


arm.set_arm_position([0.6710596987720082, 0.24075344562976414, 0.2121091938853615])
time.sleep(1)

arm.rotate_shoulder(-2)
time.sleep(1)

arm.rotate_base(-8)
time.sleep(1)

arm.rotate_gripper(-1080)
time.sleep(1)

arm.rotate_shoulder(-20)
time.sleep(1)


##BASKET
arm.set_arm_position([0.04156868013291818, -0.4338877917384765, 0.4586449691769377])
time.sleep(1)

arm.rotate_base(5)
time.sleep(1)
arm.rotate_gripper(1080)
time.sleep(1)













# ---------------------------------------------------------------------------------
# STUDENT CODE ENDS
# ---------------------------------------------------------------------------------
#arm.end_arm_connection()
