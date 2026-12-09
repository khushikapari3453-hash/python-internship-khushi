#1. Extra spaces દૂર કરવા.
#2. બધા keywords lowercase કરવા.
#3. Duplicate keywords દૂર કરવા.
#4. Alphabetical order માં sort કરવા.
#5. કેટલા keywords remove થયા તે Print કરવા.

keywords = [
    " Python ", "SEO", " digital marketing ", "Python","WEB DEVELOPMENT", "seo ", 
    " Content Writing"," social media ", "HTML", "CSS", " html ","Instagram Marketing", 
    "FACEBOOK ADS", "Google Ads","python", "Email Marketing ", "SEO"," website design ", 
    "PHP", "WordPress"," content writing", "GRAPHIC DESIGN", "Canva"," YouTube Marketing ",
    "google ads", "Blog Writing","Affiliate Marketing", "CSS ", "php","Online Marketing", 
    " E-commerce ", "wordpress","Keyword Research", "keyword research ","PPC Advertising", 
    "Google Analytics"," email marketing", "Web Development","Social Media", "facebook ads", 
    "Mobile Marketing","canva ", "Blog Writing ", "Data Analysis"," data analysis ", 
    "SEO Tools", "HTML","Marketing Strategy", "marketing strategy","Python ", "Graphic Design"
]
#1 count of original keyword
original_count=len(keywords)

#2 cleaned keywords
cleaned=[]

for word in keywords:
    word=word.strip().lower()

    if word!="" and word not in cleaned:
        cleaned.append(word)

#3 sort keywords
cleaned.sort()

#longest keyword
longest=max(cleaned,key=len)

#shortest keyword
shortest=min(cleaned,key=len)

#longtail key word

long_tail=[]

for word in cleaned:
    if len(word.split())>=2:
        long_tail.append(word)

#4 count removed result
removed=original_count-len(cleaned)

print(f"original keyword:{original_count}")

print(f"cleaned keyword:{cleaned}")
print(f"longest word:{longest}")
print(f"shortest word:{shortest}")

print("\nlong tail keywords:")
for word in long_tail:
    print(word)

print("\ncleaned keyword:")
for word in cleaned:
    print(word)

print("\nTotal Cleaned Keywords:", len(cleaned))
print("Keywords Removed:", removed)
