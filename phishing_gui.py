import tkinter as tk
from tkinter import messagebox
import re
from urllib.parse import urlparse

# Phishing Detection
def detect_phishing(url):

    score = 0

    suspicious_words = [
        "login", "verify", "banking",
        "secure", "update", "free",
        "signin", "account", "password"
    ]

    parsed_url = urlparse(url)

    # Check HTTPS
    if parsed_url.scheme != "https":
        score += 1

    # Suspicious keywords
    for word in suspicious_words:
        if word in url.lower():
            score += 1

    # Check @ symbol
    if "@" in url:
        score += 2

    # Check IP address
    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        score += 2

    # URL length
    if len(url) > 75:
        score += 1

    return score


# Scan Button Function
def scan_url():

    url = url_entry.get().strip()

    if not url:
        messagebox.showwarning("Warning", "Please enter a URL!")
        return

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    score = detect_phishing(url)

    if score >= 4:
        result_label.config(
            text="🚨 PHISHING / SUSPICIOUS URL",
            fg="#ff4d4d"
        )

    elif score >= 2:
        result_label.config(
            text="⚠️ POTENTIALLY RISKY URL",
            fg="#ffaa00"
        )

    else:
        result_label.config(
            text="✅ NO OBVIOUS THREATS DETECTED",
            fg="#00ff99"
        )

    score_label.config(
        text=f"RISK SCORE: {score}"
    )


# Clear Button
def clear_text():

    url_entry.delete(0, tk.END)

    result_label.config(
        text="RESULT WILL APPEAR HERE",
        fg="white"
    )

    score_label.config(text="RISK SCORE: --")


# Main Window
root = tk.Tk()

root.title("CyberShield - Phishing Detector")
root.geometry("700x500")
root.configure(bg="#0b0f19")

# Heading
title_label = tk.Label(
    root,
    text="🛡️ CYBERSHIELD",
    font=("Arial", 28, "bold"),
    fg="#00ffff",
    bg="#0b0f19"
)

title_label.pack(pady=20)

# Subtitle
subtitle = tk.Label(
    root,
    text="AI-INSPIRED PHISHING URL DETECTOR",
    font=("Arial", 12),
    fg="white",
    bg="#0b0f19"
)

subtitle.pack()

# URL Entry
url_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=45,
    bg="#1c2333",
    fg="white",
    insertbackground="white",
    relief="flat"
)

url_entry.pack(pady=30, ipady=10)

url_entry.insert(0, "Enter URL here...")


# Scan Button
scan_button = tk.Button(
    root,
    text="🔍 SCAN URL",
    font=("Arial", 14, "bold"),
    bg="#00cccc",
    fg="black",
    width=20,
    command=scan_url
)

scan_button.pack(pady=10)


# Clear Button
clear_button = tk.Button(
    root,
    text="CLEAR",
    font=("Arial", 11),
    bg="#333333",
    fg="white",
    width=15,
    command=clear_text
)

clear_button.pack(pady=5)


# Result
result_label = tk.Label(
    root,
    text="RESULT WILL APPEAR HERE",
    font=("Arial", 14, "bold"),
    fg="white",
    bg="#0b0f19"
)

result_label.pack(pady=25)


# Risk Score
score_label = tk.Label(
    root,
    text="RISK SCORE: --",
    font=("Arial", 16, "bold"),
    fg="#00ffff",
    bg="#0b0f19"
)

score_label.pack()


# Footer
footer = tk.Label(
    root,
    text="Cybersecurity Project | Python & Tkinter",
    font=("Arial", 10),
    fg="gray",
    bg="#0b0f19"
)

footer.pack(side="bottom", pady=15)


# Run Application
root.mainloop()