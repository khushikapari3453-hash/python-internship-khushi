# Day 18 – XML, Sitemap and Robots.txt

## 1. Topics Covered

Today I learned about:

1. XML Basics
2. Sitemap.xml
3. Sitemap Index
4. XML Parsing using ElementTree
5. Robots.txt
6. Robots.txt Directives
7. urllib.robotparser
8. Grouping URLs by First Path Segment
9. Fetching Sitemap URLs
10. Counting URLs by Folder
11. Checking URL Status Codes
12. Checking URL Permissions using Robots.txt

## 2. XML Basics

XML stands for Extensible Markup Language.

It is used to store and transport structured data.

Example:

```xml
<student>
    <name>Khushi</name>
    <course>B.Sc IT</course>
    <semester>6</semester>
</student>
```

Important XML elements:

- Root Tag: Main parent element.
- Child Tag: Element inside another element.
- Text: Data inside an element.
- Attribute: Additional information about an element.

## 3. Sitemap.xml

A sitemap is an XML file that contains important URLs of a website.

Search engines use sitemaps to discover website pages.

Example:

```xml
<urlset>
    <url>
        <loc>https://example.com/about</loc>
        <lastmod>2026-12-31</lastmod>
    </url>
</urlset>
```

Important sitemap tags:

- `<urlset>`: Root element of a normal sitemap.
- `<url>`: Represents one webpage.
- `<loc>`: Contains the webpage URL.
- `<lastmod>`: Shows the last modified date.

## 4. Sitemap Index

A sitemap index contains links to multiple sitemap files.

Important tags:

- `<sitemapindex>`: Root element.
- `<sitemap>`: Represents one sitemap file.
- `<loc>`: Contains the sitemap URL.
- `<lastmod>`: Shows the last modified date of the sitemap.

## 5. XML Parsing using ElementTree

Python provides the `xml.etree.ElementTree` module to read and parse XML files.

Example:

```python
import xml.etree.ElementTree as ET

xml_data = """
<student>
    <name>Khushi</name>
    <course>B.Sc IT</course>
</student>
"""

root = ET.fromstring(xml_data)

print("Root Tag:", root.tag)

for child in root:
    print(child.tag, ":", child.text)
```

## 6. Robots.txt

Robots.txt is a text file that gives crawling instructions to search engine bots.

Example:

```text
User-agent: *
Disallow: /admin/
Allow: /public/
Sitemap: https://example.com/sitemap.xml
```

Important directives:

- User-agent: Specifies which crawler the rule applies to.
- Disallow: Requests crawlers not to crawl a specific path.
- Allow: Allows crawling of a specific path.
- Sitemap: Specifies the sitemap location.

Note: Robots.txt is not a security system and does not protect private information.

## 7. Python robotparser

Python provides the `urllib.robotparser` module to check whether a URL is allowed for a particular crawler.

Important methods:

- `set_url()`: Sets the robots.txt URL.
- `read()`: Reads robots.txt.
- `parse()`: Parses robots.txt content.
- `can_fetch()`: Checks whether a crawler can access a URL.
- `site_maps()`: Returns sitemap locations.

## 8. URL Grouping

I learned how to group website URLs by their first path segment using:

- `urlparse()`
- `strip()`
- `split()`
- Dictionary

This helps organize website URLs into different sections.

## 9. Practical Tasks Completed

### Practical 1: XML Parsing

- Created sample XML data.
- Parsed XML using ElementTree.
- Printed root tag and child elements.

### Practical 2: Read Robots.txt

- Used RobotFileParser.
- Read robots.txt.
- Checked URL permissions.

### Practical 3: Group URLs

- Used urlparse to extract URL paths.
- Grouped URLs by their first path segment.
- Printed grouped URLs.

### Practical 4: Fetch Sitemap URLs

- Fetched sitemap.xml using requests.
- Parsed XML using ElementTree.
- Detected normal sitemap and sitemap index.
- Extracted all webpage URLs.
- Avoided duplicate URLs.
- Handled nested sitemap files.

### Practical 5: Count URLs by Folder

- Extracted the first path segment.
- Counted URLs in each group.
- Displayed the folder-wise URL count.

### Practical 6: Check Sitemap URL Status Codes

- Extracted URLs from sitemap.
- Checked HTTP status codes using requests.
- Identified non-200 URLs.
- Displayed URL, status code and final URL.
- Used timeout and delay between requests.

### Practical 7: Robots.txt Audit

- Read robots.txt.
- Printed Disallow rules.
- Extracted sitemap locations.
- Checked whether a given URL was allowed using robotparser.
- Displayed ALLOWED or BLOCKED results.

## 10. Important Python Modules and Functions

| Module / Function | Purpose |
|---|---|
