import time
import sys

sys.path.append("../")

from time import sleep
from Common.qarm_interface_wrapper import *

GRIPPER_IMPLEMENTATION = 1
arm = QArmInterface(GRIPPER_IMPLEMENTATION)
scan_barcode = BarcodeScanner.scan_barcode

product_list = [
["sponge", 5],
["bishop",10],
["decahedron",15],
["witch hat",20],
["upsidedown bowl",25]
]

def pack_products(products_list):
    for i in (product_list):
        current_product = (i[0])
        time.sleep(1)
        print(i[0])

        if current_product == "sponge":
            arm.home()
            sleep(1)
            arm.rotate_gripper(-2000)
            sleep(1)
            arm.rotate_wrist(158)
            arm.rotate_gripper(1080)
            sleep(1)
            arm.set_arm_position([0.6576581522200089, 0.2683558926818216, 0.24587987044068113])
            sleep(1)
            arm.set_arm_position([0.679381689098149, 0.2204564120844092, 0.17231295443024297])
            sleep(1)
            arm.rotate_gripper(-1080)
            sleep(1)
            arm.rotate_shoulder(-20)
            sleep(1)
            ##BASKET
            arm.set_arm_position([0.04156868013291818, -0.4338877917384765, 0.4586449691769377])
            sleep(1)
            arm.rotate_gripper(1080)
            sleep(1)
            print("worked")
        elif current_product == "bishop":
            arm.home()
            arm.rotate_gripper(-2000)
            arm.rotate_wrist(-159)
            arm.rotate_gripper(420)
            arm.set_arm_position([0.7032788836876254, 0.057860788542007394, 0.25576849644742444])
            arm.rotate_base(2)
            arm.rotate_shoulder(3)
            arm.rotate_gripper(-480)
            arm.rotate_shoulder(-15)
            arm.set_arm_position([0.04156868013291818, -0.4338877917384765, 0.4586449691769377])
            arm.rotate_base(-5)
            arm.rotate_gripper(1080)
            print("worked")
        elif current_product == "decahedron":
            #run arm movement for decahedron
            print("worked")
        elif current_product == "witch hat":
            #run arm movement for witch hat
            print("worked")
        elif current_product == "upsidedown bowl":
            #run arm movement for decahedron
            print("worked")

        else:
            print("Product destination not found :(")

pack_products(product_list)


