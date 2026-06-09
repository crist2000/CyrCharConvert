import widgets as gui
import actions as do
from constants import *

#define buton actions
def doConvert():
    do.clear(txt_cyr)
    do.convert(txt_ltn, txt_cyr)

def doClear():
    do.clear(txt_ltn)
    do.clear(txt_cyr)

#btn_legend: action
btn_actions = {"Convert": doConvert, "Clear": doClear}


#make main window
main_form = gui.make_main(main_window_size, main_window_name, bg_color, False)

#GUI elements
gui.Label(main_form, "y ja jo ju shh ' '' je > ы я ё ю щ ь ъ э", bg_color, start_Xpos, start_Ypos, label_font)

txt_ltn = gui.Text(main_form, bg_color, start_Xpos + txt_Xoffset, start_Ypos + txt_Yoffset[0], text_font)
txt_cyr = gui.Text(main_form, bg_color, start_Xpos + txt_Xoffset, start_Ypos + txt_Yoffset[1], text_font)

count = 0
for btn_legend, action in btn_actions.items():
    gui.Button(main_form, btn_legend, bg_color, start_Xpos + count * btn_Xoffset, start_Ypos + btn_Yoffset, action)
    count += 1

main_form.mainloop()
