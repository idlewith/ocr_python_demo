import subprocess

from PIL import ImageGrab
from rapidocr import RapidOCR

# Demo Coordinates
left, top, right, bottom = 446, 458, 1063, 1035
screenshot = ImageGrab.grab(bbox=(left, top, right, bottom))

# using models to get text
engine = RapidOCR()
result = engine(screenshot)
text = " ".join(result.txts)
print(text)

# copy text to system clipboard
cmd = "echo " + text + "|clip"
subprocess.run(cmd, shell=True)

# test models visualization result to picture
result.vis("vis_result.jpg")
