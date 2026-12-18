
#!/usr/bin/env python3

import sys
from datetime import datetime
from zoneinfo import ZoneInfo

name = sys.argv[1] if len(sys.argv) > 1 else "Guest"

current_time = datetime.now(ZoneInfo("Asia/Kolkata"))

print(f"Hello {name}, right now the time is {current_time.strftime('%Y-%m-%d %H:%M:%S %Z')}")
