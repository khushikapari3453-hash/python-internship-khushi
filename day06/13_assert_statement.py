from utils import *

assert ctr(10, 1000) == 1.0

assert cpc(500, 50) == 10.0

assert cpl(1000, 20) == 50.0

assert roi(1500, 1000) == 50.0

assert slugify("Python Programming Course") == "python-programming-course"

print("All 5 tests passed successfully!")