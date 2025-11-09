# 🚀 Website Finder Tool

Automatically find official company websites from an Excel list using
intelligent web search scraping.

## 🌟 Overview

Website Finder is a Python automation tool designed to extract verified
company websites from an Excel file. It uses web scraping + intelligent
filtering to return the cleanest official URLs.

## ✨ Features

✅ Excel file input\
✅ Intelligent website detection\
✅ Cleans DuckDuckGo redirect URLs\
✅ Handles errors & retries\
✅ Saves progress automatically\
✅ Works on Windows/Linux/Mac\
✅ Can be converted to EXE\
✅ Open-source and extendable

## 🗂 Project Structure

    website-finder/
    │
    ├── src/
    │   └── website_finder.py
    │
    ├── README.md
    ├── requirements.txt
    └── .gitignore

## 🛠 Installation

### Step 1 --- Clone the repository

    git clone https://github.com/yourusername/website-finder.git
    cd website-finder

### Step 2 --- Install dependencies

    pip install -r requirements.txt

## ▶️ Usage

### Run the tool

    python src/website_finder.py

You will be asked:

    Enter the input file path:
    C:\Users\YourName\Desktop\companies.xlsx

## 📄 Input File Format

Your Excel file must contain this column:

  Company Name
  --------------
  Google
  Tata Group
  Infosys

## 📤 Output

Tool generates:

    company_websites.xlsx

Example output:

  Company Name   Website
  -------------- ---------------------
  Google         https://google.com
  Infosys        https://infosys.com

## 🧩 Behind the Scenes

-   Random user agents\
-   Intelligent URL filtering\
-   Retry + delay system\
-   Progress bar\
-   Continuous saving

## 🧱 Dependencies

    requests
    beautifulsoup4
    pandas
    tqdm
    openpyxl

## 🔧 Build EXE

    pyinstaller --onefile src/website_finder.py

Output EXE will be created in:

    dist/

## 🤝 Contributing

1.  Fork the repo\
2.  Create a new branch\
3.  Commit your changes\
4.  Open a pull request

## 📄 License

Distributed under MIT License.
