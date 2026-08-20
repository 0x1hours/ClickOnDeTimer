#https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-mouse_event

#в моем случае - нужна правая кнопка мыши

import ctypes
from time import sleep


from tkinter_module.drawTimer import TimerOverlay #функция

user32 = ctypes.windll.user32 #длл для работы с виндовс функциями

MOUSERIGHT_CLICK = 0x0008
MOUSERIGHT_RELEASE = 0x0010 #флаги кнопки мыши в виде 0x 

CLICK = 0
RELEASE = 1
HOLD = 2


SETTINGS = {
	"ButtonEvents":[MOUSERIGHT_CLICK, MOUSERIGHT_RELEASE, 0],
	"Timer":6, #секунды
}

def click_release():
	user32.mouse_event(SETTINGS["ButtonEvents"][CLICK])
	sleep(SETTINGS["ButtonEvents"][HOLD])
	user32.mouse_event(SETTINGS["ButtonEvents"][RELEASE])


def main():
	tkTimer = TimerOverlay(SETTINGS["Timer"], positioning="CENTER")
	tkTimer.run(click_release)

if __name__=="__main__":
	main()