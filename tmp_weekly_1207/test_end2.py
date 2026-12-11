import sys,json,glob
sys.path.insert(0,"/workspace/hiroyuki-youtube")
from scripts.build_short import render_end_line, H, SERIES_LINE
from scripts import build_short as bs
import inspect
src=inspect.getsource(bs.build)
import re
print([l for l in src.splitlines() if "render_end_line" in l or "question" in l][:8])
