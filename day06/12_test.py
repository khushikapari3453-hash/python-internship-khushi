from utils import *

print("CTR:", ctr(50, 1000))
print("CPC:", cpc(500, 50))
print("CPL:", cpl(1000, 20))
print("ROI:", roi(1500, 1000))

print("Slug:", slugify("Python Programming Course"))

keywords = [" Python ", "SEO", "python", " HTML "]
print("Clean Keywords:", clean_keywords(keywords))

print("Meta Title:", meta_title_ok("Learn Python Programming for Beginners and Build Real Projects"))

print("Word Count:", word_count("Python is easy to learn"))