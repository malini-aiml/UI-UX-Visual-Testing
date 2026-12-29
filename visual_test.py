
from PIL import Image, ImageChops
import numpy as np

baseline = Image.open(
    "../screenshots/baseline.png"
).convert("RGB")

current = Image.open(
    "../screenshots/current.png"
).convert("RGB")

if baseline.size != current.size:
    raise ValueError("Image sizes do not match")

difference = ImageChops.difference(
    baseline, current
)

difference.save("../screenshots/difference.png")

pixels = np.array(difference)
changed = np.any(pixels > 20, axis=2)

total = changed.size
different = np.count_nonzero(changed)

percentage = (different / total) * 100

print("VISUAL TESTING REPORT")
print("Total pixels:", total)
print("Changed pixels:", different)
print("Difference:", round(percentage, 2), "%")

if different > 0:
    print("VISUAL CHANGES DETECTED")
else:
    print("NO VISUAL CHANGES")
