from functools import wraps
import logging


import tkinter as tk

def add_position_name(const_position_name:str):
	"декоратор для строковых констант и преобразования результата в словарь"
	def decorator(func):
		@wraps(func) #сейвим ориг атрибуты на всякий акакий 
		def wrapper(*args, **kwargs):
			result = {"position":func(*args, **kwargs), "name":const_position_name} #писал в блокноте соре
			return result
		return wrapper
	return decorator #НЕ ИСПОЛЬЗУЕТСЯ


logger = logging.basicConfig(
	level = logging.INFO,
	format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
	datefmt="%H:%M:%S"
)

logger = logging.getLogger(__name__)



class ScreenGeometry:
	"для позиционирования на мониторе"
	def __init__(self, root):
		self.s_width = root.winfo_screenwidth()
		self.s_height = root.winfo_screenheight()
	
	#НЕ МЕНЯТЬ НАЗВАНИЯ СВОЙСТВ
	
	@property
	def LEFT_UP(self)->tuple:
		
		return (self.s_width*0,self.s_height*0)
	
	@property
	def RIGHT_UP(self)->dict:
		return (self.s_width, self.s_height*0)
	
	@property
	def CENTER_LEFT(self)->dict:
		return (self.s_width*0, self.s_height//2)
	
	@property
	def CENTER(self)->dict:
		return (self.s_width//2, self.s_height//2)
	
	@property
	def CENTER_RIGHT(self)->dict:
		return (self.s_width, self.s_height//2)
	
	@property
	def BOTTOM_LEFT(self)->dict:
		return (self.s_width*0, self.s_height)

	@property
	def BOTTOM_RIGHT(self)->dict:
		return (self.s_width, self.s_height)

def collect_positions(geo:ScreenGeometry)->dict:
	default = {"LEFT_UP":(0,0)}
	if not(isinstance(geo, ScreenGeometry)):
		#отдаем левый угол
		return default

	positions = {}

	for name in dir(geo):
		if not name.isupper():
			continue
		
		attr = getattr(geo, name) #достаем свойства и как следствие их вывод
		
		if callable(attr):
			continue
		if isinstance(attr, tuple):
			is_valid = len(attr) == 2 and all(isinstance(x, int) for x in attr) #проверяем валидность
			if is_valid:
				positions[name]=attr
	return positions
			

class TimerOverlay:
	def __init__(self, seconds: int, positioning:str = "CENTER"):
		
		self.seconds = seconds
		logger.debug(f"Общее количество секунд: {self.seconds}")
		logger.debug(f"Значение positioning: {positioning}")
		self.seconds_left = self.seconds
		logger.debug("Создаю окно")
		self.root = tk.Tk()
		logger.debug("Окно создано")
		self.root.update_idletasks() #дожидаемся загрузки

		self.root.overrideredirect(True) #делаем без рамки шобы было
		self.root.attributes('-topmost', True)#поверх всех окон
		self.root.attributes('-alpha', 0.5) #фулл прозрачное
		self.root.attributes('-transparentcolor', 'black')  # черный — невидим. работает тока на винде
		logger.debug("Атрибуты применены")
		self.root.configure(bg= "black")#если альфа не применица будет черный фон
		
		geo = ScreenGeometry(self.root)
		try:
			POS_ROOT = collect_positions(geo)[positioning]
			logger.debug(f"Значение positioning существует в collect_positions(geo)")
		except KeyError:
			POS_ROOT = (0,0)
			logger.debug("Значние positioning отсуствует в collect_positions(geo)")
		x,y = POS_ROOT
		self.label= tk.Label(
			self.root,
			text = str(seconds),
			font = ("Arial", 48, "bold"),
			fg = "#FFB6C1", #светло-розовый
			bg = "black")

		self.label.pack(padx=10,pady=10)
		logger.debug("Лейбл упакован")
		self.root.update_idletasks()
		logger.debug(f"Размер окна: {self.root.winfo_width()} на {self.root.winfo_height()}")
		self.root.geometry(f"+{x}+{y}")
		logger.debug(f"Расположение:({x} {y})")
	
	def __update_time(self, seconds:int):
	 #одна секунда
		self.label.config(text=str(seconds))

	def __destroy(self):
			self.root.destroy()

	def forTestDestroyWindow(self):
		import sys
		if "pytest" in sys.modules:
			self.root.destroy()
		
	

	def __tick(self, funcAfterTimer, *args):
		logger.debug("Запускается __tick")
		if self.seconds_left>0:
			self.__update_time(self.seconds_left)
			self.seconds_left -=1
			self.root.after(1000, self.__tick, funcAfterTimer, *args)
		else:
			self.seconds_left = self.seconds
			funcAfterTimer(*args)

			self.__destroy()

	
	
	def run(self, funcAfterTimer = lambda: None, *args):
		logger.debug("Запускается run")		
		self.root.after(1000, self.__tick, funcAfterTimer, *args)
		self.root.mainloop()
