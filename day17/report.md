# Day 17 – HTTP Status Codes & Link Audit

## Topics Covered

1. HTTP Status Codes in SEO
2. Difference between `requests.head()` and `requests.get()`
3. Redirects and Redirect Chains
4. Using `allow_redirects` and `response.history`
5. Using `urllib.parse` – `urljoin()` and `urlparse()`
6. Collecting all links from a webpage
7. Removing duplicate URLs
8. Checking HTTP status codes of links
9. Detecting Broken Links and Long Redirect Chains
10. Saving link audit results into CSV files

## HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 301 | Permanent Redirect |
| 302 | Temporary Redirect |
| 404 | Not Found |
| 410 | Gone |
| 500 | Internal Server Error |
| 502 | Bad Gateway |
| 503 | Service Unavailable |

## Difference Between HEAD and GET

- `requests.head()` retrieves only HTTP headers.
- `requests.get()` retrieves the webpage content and headers.
- HEAD can be useful for checking link status without downloading the full page.
- Some servers do not support HEAD requests properly.

## Redirect Handling

- `allow_redirects=True` follows redirects automatically.
- `response.history` stores previous redirect responses.
- `response.url` gives the final URL.
- `len(response.history)` gives the redirect count.

## URL Parsing

- `urljoin()` converts relative URLs into absolute URLs.
- `urlparse()` separates URL components such as scheme and domain.
- Comparing domains helps identify internal and external links.

## Practical Tasks Completed

- Collected all links from a webpage.
- Converted relative links into absolute URLs.
- Removed duplicate links.
- Checked HTTP status codes of all links.
- Detected broken links (404, 410 and 5xx).
- Detected redirect chains longer than one redirect.
- Displayed a clean link audit report.
- Saved all checked links into `all_links.csv`.
- Saved broken links into `broken_links.csv`.

## CSV Files Created

1. `all_links.csv` – Contains all checked links, status codes, final URLs, redirect counts and issues.
2. `broken_links.csv` – Contains only links with broken HTTP status codes (404, 410 and 5xx).

## Interview Questions

**Q1. Difference between 301 and 302?**

301 is a permanent redirect, whereas 302 is a temporary redirect.

**Q2. Why are redirect chains bad?**

Redirect chains can increase page loading time, waste crawling resources and negatively affect user experience.

**Q3. Why use HEAD sometimes?**

HEAD retrieves only HTTP headers without downloading the complete webpage content.

**Q4. How do you detect an external link?**

We use `urlparse()` to extract the domain and compare it with the website's base domain. If the domains are different, it is an external link.

## Conclusion

In Day 17, I learned how to check HTTP status codes, handle redirects, identify internal and external links, detect broken links and long redirect chains, and save link audit results into CSV files using Python.