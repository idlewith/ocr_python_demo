import win32clipboard
import win32con
from PIL import ImageGrab
from rapidocr import RapidOCR

# Demo Coordinates
left, top, right, bottom = 446, 458, 1067, 988
screenshot = ImageGrab.grab(bbox=(left, top, right, bottom))

# using models to get text
engine = RapidOCR()
result = engine(screenshot)
text = " ".join(result.txts)
print(text)

# copy text to system clipboard
win32clipboard.OpenClipboard()
win32clipboard.EmptyClipboard()
win32clipboard.SetClipboardData(win32con.CF_UNICODETEXT, text)  # 使用 Unicode
win32clipboard.CloseClipboard()

# test models visualization result to picture
result.vis("vis_result.jpg")
