our_keywords = {
    "python", "seo", "php", "html", "css",
    "web design", "digital marketing", "content writing",
    "social media", "email marketing", "wordpress",
    "google ads", "facebook ads", "blogging",
    "keyword research", "backlinks", "analytics",
    "web development", "local seo", "canva"
}

competitor_keywords = {
    "python", "seo", "php", "html", "javascript",
    "web design", "digital marketing", "graphic design",
    "social media", "email marketing", "wordpress",
    "google ads", "youtube marketing", "blogging",
    "keyword research", "backlinks", "affiliate marketing",
    "web development", "video editing", "shopify"
}

common = our_keywords & competitor_keywords

gap = competitor_keywords - our_keywords

only_ours = our_keywords - competitor_keywords

print("Common Keywords:", common)
print("Competitor Gap:", gap)
print("Only Our Keywords:", only_ours)