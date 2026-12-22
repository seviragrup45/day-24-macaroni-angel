# Day 24: the tree trades its silence for water.
import os

LINE = "Day 24: I'm still holding a macaroni angel, 214 blinking lights, and Dad's secret—he ate Santa's nine cookies at 11:47. Water me, or the kids learn who Santa is."

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as handle:
    handle.write(LINE + '\n')
