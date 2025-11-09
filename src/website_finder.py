import requests
from bs4 import BeautifulSoup
import pandas as pd
import time, random, os
from urllib.parse import unquote, urlparse, parse_qs
from tqdm import tqdm

OUTPUT_FILE = "company_websites.xlsx"
MIN_DELAY, MAX_DELAY = 5, 10
MAX_RETRIES = 3

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
    "Mozilla/5.0 (X11; Linux x86_64)",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 15_0 like Mac OS X)",
    "Mozilla/5.0 (iPad; CPU OS 14_0 like Mac OS X)"
]

def clean_duckduckgo_url(url):
    if not url:
        return url
    if "duckduckgo.com/l/?" in url:
        query = parse_qs(urlparse(url).query)
        if "uddg" in query:
            return unquote(query["uddg"][0])
    if url.startswith("//"):
        return clean_duckduckgo_url("https:" + url)
    return url

def find_website(company_name):
    query = f"{company_name} official website"
    url = f"https://duckduckgo.com/html/?q={query}"

    for attempt in range(MAX_RETRIES):
        try:
            headers = {"User-Agent": random.choice(USER_AGENTS)}
            response = requests.get(url, headers=headers, timeout=15)

            if response.status_code != 200:
                time.sleep(random.randint(3, 6))
                continue

            soup = BeautifulSoup(response.text, "html.parser")
            link = soup.find("a", class_="result__a")

            if link and link.get("href"):
                return clean_duckduckgo_url(link.get("href"))
        except Exception:
            time.sleep(random.randint(3, 5))

    return "Not Found"


def main():
    print("📁 Enter Excel file path (e.g., C:\\Users\\You\\Desktop\\companies.xlsx):")
    input_file = input("➡️ File path: ").strip('"')

    if not os.path.exists(input_file):
        print(f"❌ File not found: {input_file}")
        return

    df = pd.read_excel(input_file)

    if "Company Name" not in df.columns:
        print("❌ Excel must contain 'Company Name' column.")
        return

    if os.path.exists(OUTPUT_FILE):
        existing = pd.read_excel(OUTPUT_FILE)
        df = pd.merge(df, existing, on="Company Name", how="left", suffixes=("", "_old"))
        df["Website"] = df["Website"].combine_first(df.get("Website_old"))
        df.drop(columns=[c for c in df.columns if "old" in c], inplace=True)

    print(f"\n🔍 Searching {len(df)} companies...\n")

    found = 0
    for i, row in tqdm(df.iterrows(), total=len(df), desc="Progress", unit="company"):
        name = str(row["Company Name"]).strip()
        site = str(row.get("Website", "")).strip()

        if not name or site not in ["", "Not Found"]:
            continue

        website = find_website(name)
        df.at[i, "Website"] = website
        if website != "Not Found":
            found += 1

        df.to_excel(OUTPUT_FILE, index=False)
        time.sleep(random.randint(MIN_DELAY, MAX_DELAY))

    print(f"\n✅ Done! Found {found} new websites.")
    print(f"💾 Saved to '{OUTPUT_FILE}'")
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
