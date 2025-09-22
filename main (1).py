import json
import re

# === Customize these ===
FILENAME = "BrowserHistory.json"
KEYWORDS = [
    "cybersecurity", "malware", "phishing", "breach", "ransomware",
    "hacker", "exploit", "infosec", "threat", "zero-day", "vpn",
    "encryption", "ddos", "vulnerability", "darkweb", "cyberattack"
]

def is_cybersecurity_related(text, keywords):
    text = text.lower()
    return any(re.search(rf"\b{kw}\b", text) for kw in keywords)

def load_history(filename):
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get("Browser History", [])

def filter_history(entries, keywords):
    filtered = []
    for entry in entries:
        url = entry.get("url", "")
        title = entry.get("title", "")
        if is_cybersecurity_related(url, keywords) or is_cybersecurity_related(title, keywords):
            filtered.append({
                "title": title,
                "url": url,
                "time_usec": entry.get("time_usec")
            })
    return filtered

def main():
    entries = load_history(FILENAME)
    print(f"Loaded {len(entries)} history items.")
    
    filtered = filter_history(entries, KEYWORDS)
    
    print(f"\nFiltered {len(filtered)} cybersecurity-related entries:\n")
    for item in filtered:
        print(f"{item['title']}\n{item['url']}\n")
    
    # Save to file
    with open("cyber_links.txt", "w", encoding="utf-8") as f:
        for item in filtered:
            f.write(f"{item['title']}\n{item['url']}\n\n")
    
    print("Saved results to cyber_links.txt")

if __name__ == "__main__":
    main()
