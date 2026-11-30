import datetime as dt
import time as ti

date = dt.datetime.now()
seconds = ti.time()

print("Seconds since January 1, 1970: ", f"{seconds:,} or \
"f"{seconds:.2e} in scientific notation")
print(date.strftime("%b %d %Y"))
