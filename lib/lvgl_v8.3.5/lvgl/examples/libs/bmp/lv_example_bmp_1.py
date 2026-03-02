#!/opt/bin/lv_micropython -i
import fs_driver
import lvgl as lv

fs_drv = lv.fs_drv_t()
fs_driver.fs_register(fs_drv, "S")

img = lv.img(lv.scr_act())
# The File system is attached to letter 'S'

img.set_src("S:example_32bit.bmp")
img.center()
