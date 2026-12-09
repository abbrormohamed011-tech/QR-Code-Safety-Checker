# 🔐 QR Code Safety Checker

A beginner-level cybersecurity project built with Python. It scans a QR code image, extracts the embedded URL, checks it for common phishing and malicious patterns, and shows a **LOW**, **MEDIUM** or **HIGH** risk rating with clear security warnings.

## Why this project?

QR codes hide the destination link from the person scanning them. Attackers use this for "quishing" (QR phishing). This tool shows what a QR code really points to and flags suspicious signs before you open it.

## Features

- Upload a QR code image (PNG or JPG)
- Decode the QR code with OpenCV
- Extract the embedded URL
- Detect suspicious patterns:
  - Missing HTTPS (plain HTTP)
  - IP address used instead of a domain name
  - Suspicious keywords (login, verify, update, secure, etc.)
  - URL shorteners (bit.ly and similar)
  - Unusually long URLs
  - Embedded credentials (`user:pass@site`)
  - Punycode / look-alike domains (`xn--`)
  - Unusual port numbers
- Risk classification: **LOW**, **MEDIUM** or **HIGH**
- Simple web interface built with Streamlit

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Main language |
| Streamlit | Web interface |
| OpenCV | QR code decoding |
| NumPy | Image processing |
| qrcode | Generating test QR codes |

## Installation

1. Install [Python 3.12 or 3.13](https://www.python.org/downloads/) (tick "Add python.exe to PATH" if the installer shows it).
2. Clone or download this repository.
3. Open a terminal in the project folder and install the libraries:

```
python -m pip install streamlit opencv-python numpy "qrcode[pil]"
```

## Usage

```
python -m streamlit run app.py
```

The app opens in your browser at `http://localhost:8501`. Upload a QR code image and read the result.

## Test Examples

| URL in QR code | Expected result |
|----------------|-----------------|
| `https://www.wikipedia.org` | LOW |
| `http://bit.ly/3abcXYZ` | MEDIUM |
| `http://192.168.1.1:8080/login?verify=account&secure=update` | HIGH |

## Project Structure

```
QR_Code_Safety_Checker/
├── app.py              # Main application
├── requirements.txt    # Dependencies
└── README.md           # Project documentation
```

## Screenshots

_Add screenshots of the app here (a LOW result and a HIGH result)._

## Limitations

- Checks URL patterns only. It does not look up live threat databases or visit the link.
- A LOW rating does not guarantee a site is safe.
- Results depend on QR image quality.

## Future Improvements

- Integrate Google Safe Browsing or VirusTotal APIs
- Check domain age with WHOIS
- Scan QR codes live from a webcam
- Follow shortened URLs to reveal the final destination

## Disclaimer

This project is for educational purposes. Always be careful before opening links from unknown QR codes.

## Author
JAMAL MOHAMED ABBROR· [LinkedIn](https://www.linkedin.com/) · [GitHub](https://github.com/)
