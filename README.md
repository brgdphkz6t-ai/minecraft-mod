

***

# Custom Block List Maker Suite

## ⚠️ Intended Use & Disclaimer
This suite of tools is stictly made as an example for **network administrators, IT security professionals, and parents** to generate highly customized domain block lists for firewalls, DNS filters (like Pi-hole), and parental control software. 

Please not this is **NOT** an effective way to block links and you should use something like Smoothwall, also this is full ai coded via Qwen3.7-Plus and should not be used for any company or school. This is only a example, **DO NOT USE FOR ANYTHING BUT YOUR CHILD OR SELF**.

---

## Overview
Creating a highly effective block list often requires finding not just the main domains of unwanted sites, but also their sub-pages and associated mirror sites. This suite automates that process in three distinct phases:

1. **Search Domain Discovery:** Queries search engines to find domains and specific sub-paths related to your target keywords.
2. **Lumen Notice Extractor:** Deep-dives into the Lumen Database (a repository of DMCA and legal takedown notices) to extract the exact URLs targeted in those legal complaints.
3. **Domain Cleaner & Merger:** Combines the data from both tools, strips away unnecessary sub-directories, removes duplicates, and outputs a clean, standardized block list.

---

## Prerequisites
To run these tools, you will need:
* **Python 3.7 or higher**
* **Google Chrome** installed on your machine.
* **Selenium Library**: Install via terminal/command prompt:
  ```bash
  pip install selenium
  ```
  *(Note: Modern Selenium versions automatically manage the ChromeDriver, so you do not need to download it manually).*

---

## Tool 1: Search Domain Discovery Tool
**Script:** `search_domain_discovery.py` (or your chosen filename)

This tool searches Google for your specified keywords. It extracts the domains and their specific sub-directories. To ensure you get comprehensive data on legal takedowns, it is programmed to keep multiple sub-directories for `lumendatabase.org`, while limiting normal domains to one entry to prevent spam.

### How to Use:
1. Run the script.
2. Enter your search queries (one per line) in the top text box (e.g., specific piracy keywords, malware terms, or restricted categories).
3. Set your **Maximum pages** and **Delay between pages** (keep the delay at 2.0 or higher to avoid search engine CAPTCHAs).
4. Click **Start**.
5. **CAPTCHA Handling:** If a CAPTCHA appears, the tool will automatically pause. Solve the CAPTCHA manually in the Chrome window that opens, then click **Resume** in the app.
6. Once finished, click **Export TXT** to save your raw discovered domains.

---

## Tool 2: Lumen Notice Extractor (Phase 2)
**Script:** `lumen_notice_extractor.py`

When the first tool finds links to the Lumen Database (which tracks legal takedown requests for piracy, defamation, etc.), this tool takes over. It reads your exported TXT file, visits every Lumen notice, and extracts the *actual* target URLs that were reported in those legal complaints.

### How to Use:
1. Run the script.
2. Click **Import TXT File** and select the `.txt` file you exported from Tool 1.
3. The tool will automatically scan the file, ignore normal domains, and queue up only the Lumen Database links.
4. Set your **Delay between notices** (3.0 seconds is recommended).
5. Click **Start Extraction**.
6. Export the results as a **CSV** (for detailed viewing with dates and senders) or a **TXT** (for just the raw target URLs).

---

## Tool 3: Domain Cleaner & Merger
**Script:** `domain_cleaner_merger.py`

Your raw data now contains full URLs (e.g., `example.com/bad-page`) and leftover Lumen links. This tool finalizes the data into a format ready for your firewall or DNS blocker.

### How to Use:
1. Run the script.
2. **File 1:** Browse and select the TXT from Tool 1 (Raw Discovery).
3. **File 2:** Browse and select the TXT from Tool 2 (Lumen Target URLs). *(You can leave this blank if you didn't use Tool 2).*
4. Click **Process, Clean & Save Merged File**.
5. The tool will automatically:
   * Strip out all `lumendatabase.org` links.
   * Chop off sub-directories (turning `site.com/page/123` into just `site.com`).
   * Remove `http://`, `https://`, and `www.` prefixes.
   * Remove all duplicates.
   * Sort the list alphabetically.
6. Save the final, clean block list.

---

## Best Practices for Block List Creation
* **Respect Rate Limits:** Always use a delay of at least 2–3 seconds between page loads. Aggressive scraping will result in your IP being temporarily blocked by search engines.
* **Manual CAPTCHA Solving:** When the browser pauses for a CAPTCHA, simply check the "I am not a robot" box or complete the image challenge in the Chrome window, then hit Resume. 
* **Targeted Queries:** The quality of your block list depends on your search queries. Use specific terms related to the exact category you are trying to block (e.g., specific unauthorized streaming site names, known malware distributors, etc.).
* **Regular Updates:** Web domains change frequently. Run this suite periodically to keep your custom block lists up to date.