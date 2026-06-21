import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
#把项目根目录 d:\python\auto_test_pt 加入 sys.path，让所有测试文件能 from lib.website import * 找到 website.py。必须保留。