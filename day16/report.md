# Day 16 – Python Internship Report

## Topics Covered

1. Looping Over Multiple URLs
2. Handling Errors Using Try-Except
3. Adding Delay Between Requests
4. Writing Results to CSV
5. SEO Audit Rules
6. Counting Words on a Web Page
7. Identifying SEO Issues
8. HTTP Status Codes (4xx and 5xx)

---

## 1. Looping Over Multiple URLs

- Created a list of website URLs.
- Used a `for` loop to process multiple URLs.
- Used the Requests library to fetch website pages.
- Used BeautifulSoup to parse HTML content.

Example:

```python
for url in urls:
    response = requests.get(url, timeout=10)
```

## 2. Handling Errors

- Used `try-except` to handle request errors.
- Handled failed URLs without stopping the complete script.
- Used timeout to avoid waiting too long for a response.
- Stored error messages in the CSV report.

Example:

```python
try:
    response = requests.get(url, timeout=10)

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.RequestException as e:
    print("Error:", e)
```

## 3. Adding Delay Between Requests

Used `time.sleep(2)` to wait 2 seconds between requests.

```python
time.sleep(2)
```

This helps reduce server load and avoids sending too many requests in a short time.

## 4. Writing Results to CSV

Used Python's built-in `csv` module and `csv.DictWriter` to save SEO audit results.

Example:

```python
with open("seo_audit.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(results)
```

## 5. SEO Audit Rules

Checked the following SEO elements:

- Title length: 30–60 characters.
- Meta description: 70–160 characters.
- H1 tag: One main H1 tag.
- Images: Important images should have meaningful alt text.

These are general SEO guidelines.

## 6. Counting Words on a Web Page

Used BeautifulSoup to extract page text and Python's `split()` and `len()` functions to count words.

```python
page_text = soup.get_text(separator=" ", strip=True)

word_count = len(page_text.split())
```

Removed script, style and noscript elements before counting.

## 7. Identifying SEO Issues

Created an `issues` list to store SEO problems.

Checked for:

- Missing Title
- Title too long
- Title too short
- Missing Meta Description
- Meta Description too long
- Meta Description too short
- Missing H1
- Multiple H1 tags
- Images missing alt text

Converted the issues list into a string:

```python
issues_text = "; ".join(issues)
```

## 8. HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 301 | Moved Permanently |
| 400 | Bad Request |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

- 4xx: Client-side errors.
- 5xx: Server-side errors.

---

## Practical Task – SEO Audit Report Generator

### Objective

Create a Python program to audit multiple website URLs and save SEO information in a CSV file.

### Input File

`url.csv`

Contains 20 website URLs.

### Output File

`seo_audit.csv`

### Information Collected

1. URL
2. Status Code
3. Page Title
4. Title Length
5. Meta Description
6. Description Length
7. H1 Count
8. Images Missing Alt
9. Word Count
10. Issues

### Libraries Used

- Requests
- BeautifulSoup
- CSV
- Time
- OS

### Project Files

```text
day16/
│
├── 01_main.py
├── url.csv
├── seo_audit.csv
└── report.md
```

---

## Questions & Answers

**Q1. Why add a delay between requests?**

Answer: We add a delay between requests to avoid sending too many requests in a short time. It reduces server load and helps prevent our IP from being blocked.

**Q2. How do you handle a URL that times out?**

Answer: We use try-except and set a timeout value in `requests.get()`. If a URL takes too long to respond, Python catches the timeout error and continues with the next URL.

**Q3. How do you count words on a page?**

Answer: We use BeautifulSoup to extract text from an HTML page. Then we use `split()` to separate words and `len()` to count the total words.

**Q4. What is a 4xx vs 5xx error?**

Answer:
- 4xx errors indicate client-side request problems, such as 400 Bad Request and 404 Not Found.
- 5xx errors indicate server-side problems, such as 500 Internal Server Error and 503 Service Unavailable.

---

## Conclusion

On Day 16, I learned how to audit multiple website URLs using Python, Requests and BeautifulSoup. I practiced handling errors, adding delays between requests, counting words, checking SEO issues and saving results into a CSV file.

I also created an SEO Audit Report Generator that processes multiple URLs and records failed URL errors without stopping the complete script.