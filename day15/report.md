# Day 15 – HTML, Web Scraping and SEO Audit

## 1. HTML Fundamentals

Learned basic HTML structure and important HTML tags.

Topics covered:
- HTML document structure
- `<head>` and `<title>` tags
- Meta tags (charset, description, viewport)
- Headings from `<h1>` to `<h6>`
- Anchor links using `<a>` tag
- Images using `<img>` tag
- Image alt attributes
- Browser Inspect tool

## 2. Requests and BeautifulSoup

Learned how to download and parse website HTML using Python.

Topics covered:
- Installing Requests and BeautifulSoup
- `requests.get()` – Send HTTP GET request
- `response.status_code` – Check response status
- `response.text` – Get HTML content
- `raise_for_status()` – Handle HTTP errors
- `BeautifulSoup()` – Parse HTML
- `find()` – Find the first matching element
- `find_all()` – Find all matching elements
- `get_text()` – Extract text from HTML
- `.get()` – Access tag attributes

## 3. Web Scraping Ethics

Learned responsible web scraping practices.

Topics covered:
- `robots.txt` – Crawler instructions
- Terms of Use – Website rules
- Polite delays using `time.sleep()`
- User-Agent header
- Request timeout
- Respect website restrictions and privacy

## 4. SEO Page Details Extractor

Created a Python script to extract SEO information from a webpage.

Extracted:
- Page Title
- Meta Description
- Canonical URL
- Robots Meta Tag

## 5. H1 and H2 Headings Extractor

Created a script to:
- Extract all H1 headings.
- Extract all H2 headings.
- Count the total number of H1 tags.

Functions used:
- `find_all()`
- `get_text()`
- `len()`

## 6. Image Alt Text Checker

Created a script to:
- Count total images on a webpage.
- Find images with missing alt text.
- Find images with empty alt text.
- Display image URLs.
- Count images with missing or empty alt text.

Functions used:
- `find_all("img")`
- `.get("alt")`
- `.get("src")`
- `strip()`
- `urljoin()`

## 7. Internal vs External Links Checker

Created a Python script to identify internal and external links.

**Internal Links:** Links that point to pages on the same website.

**External Links:** Links that point to other websites.

Tasks completed:
- Extract all anchor links using `find_all("a", href=True)`.
- Convert relative URLs into absolute URLs using `urljoin()`.
- Extract domains using `urlparse()`.
- Separate internal and external links.
- Count both types of links.
- Print a clean link audit summary.

Functions used:
- `urlparse()`
- `urljoin()`
- `append()`
- `len()`

## 8. Important Questions and Answers

**Q1. Why should a page have only one H1?**

A page should generally have one main H1 heading because it describes the main topic of the page and helps users and search engines understand its content.

**Q2. What is a canonical tag?**

A canonical tag tells search engines which URL is the preferred version of a webpage when duplicate or similar pages exist.

**Q3. Why does alt text matter?**

Alt text describes images. It helps visually impaired users understand images through screen readers and helps search engines understand image content.

**Q4. What does robots.txt control?**

robots.txt provides instructions to search engine crawlers about which parts of a website they can or cannot crawl.

## 9. Libraries and Modules Used

- Requests
- BeautifulSoup
- urllib.parse
- time

## 10. Conclusion

Completed Day 15 tasks related to HTML fundamentals, Python web scraping, and SEO auditing.

Learned how to extract webpage information, headings, images, alt text, and internal/external links using Python.

**Day 15 Completed Successfully.**