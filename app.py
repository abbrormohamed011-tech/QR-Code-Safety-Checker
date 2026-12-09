
import streamlit as st
import cv2
import numpy as np
import re
import ipaddress
from urllib.parse import urlparse

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="QR Code Safety Checker",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 QR Code Safety Checker")
st.write("Scan a QR code and check its URL for suspicious patterns.")

# -------------------------------
# QR CODE DECODER
# -------------------------------

def decode_qr(uploaded_file):

    file_bytes = np.frombuffer(
        uploaded_file.getvalue(),
        np.uint8
    )

    image = cv2.imdecode(
        file_bytes,
        cv2.IMREAD_COLOR
    )

    if image is None:
        return None

    detector = cv2.QRCodeDetector()

    decoded_text, points, _ = detector.detectAndDecode(image)

    if decoded_text:
        return decoded_text

    return None


# -------------------------------
# URL SECURITY CHECKER
# -------------------------------

def check_url(url):

    warnings = []
    score = 0

    # Check URL format
    if not re.match(r"^https?://", url, re.IGNORECASE):
        warnings.append("URL does not use HTTP or HTTPS.")
        score += 1

    # Parse URL
    parsed = urlparse(url)
    hostname = parsed.hostname

    if not hostname:
        return "High", [
            "This QR code does not contain a valid web address."
        ]

    # Check HTTPS
    if parsed.scheme.lower() != "https":
        warnings.append("Website does not use HTTPS.")
        score += 1

    # Check IP address
    try:
        ipaddress.ip_address(hostname)
        warnings.append("Website uses an IP address instead of a domain name.")
        score += 2
    except ValueError:
        pass

    # Check suspicious keywords
    suspicious_words = [
        "login", "verify", "password",
        "banking", "free-gift", "prize",
        "wallet", "account-update"
    ]

    for word in suspicious_words:
        if word in url.lower():
            warnings.append(
                f"Suspicious keyword detected: {word}"
            )
            score += 1

    # Check URL shorteners
    shorteners = [
        "bit.ly", "tinyurl.com",
        "t.co", "is.gd", "cutt.ly"
    ]

    if hostname.lower() in shorteners:
        warnings.append("URL uses a shortening service.")
        score += 2

    # Check unusual URL length
    if len(url) > 150:
        warnings.append("URL is unusually long.")
        score += 1

    # Check username/password in URL
    if parsed.username or parsed.password:
        warnings.append("URL contains embedded login credentials.")
        score += 3

    # Check punycode domains
    if "xn--" in hostname.lower():
        warnings.append("Domain contains a punycode label.")
        score += 2

    # Check unusual port
    try:
        port = parsed.port
        if port is not None and port not in [80, 443]:
            warnings.append("Website uses an unusual port.")
            score += 1
    except ValueError:
        warnings.append("URL contains an invalid port.")
        score += 2

    # Determine risk level
    if score >= 4:
        risk = "High"
    elif score >= 2:
        risk = "Medium"
    else:
        risk = "Low"

    return risk, warnings


# -------------------------------
# MAIN APPLICATION
# -------------------------------

st.subheader("Upload your QR Code")

uploaded_file = st.file_uploader(
    "Choose a QR code image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file:

    st.image(
        uploaded_file,
        caption="Uploaded QR Code",
        width=250
    )

    if st.button("🔍 Scan QR Code"):

        with st.spinner("Scanning QR code..."):

            qr_data = decode_qr(uploaded_file)

        if qr_data is None:

            st.error("No readable QR code found.")

        else:

            st.success("QR Code successfully decoded!")

            st.subheader("Extracted Information")

            st.code(qr_data)

            parsed = urlparse(qr_data)

            if parsed.scheme.lower() not in ["http", "https"]:
                st.warning(
                    "This QR code does not contain a standard web URL. "
                    "Do not open it unless you understand its contents."
                )

            else:

                risk, warnings = check_url(qr_data)

                st.subheader("Security Analysis")

                if risk == "High":
                    st.error("🚨 HIGH RISK INDICATORS")

                elif risk == "Medium":
                    st.warning("⚠️ MEDIUM RISK INDICATORS")

                else:
                    st.success("✅ LOW RISK INDICATORS")

                st.write("Risk Level:", risk)

                if warnings:

                    st.write("### Security Warnings")

                    for warning in warnings:
                        st.write("⚠️", warning)

                else:

                    st.write(
                        "No obvious suspicious URL patterns detected."
                    )

                st.info(
                    "This is a basic heuristic checker. "
                    "It does not verify website reputation, "
                    "detect all phishing attacks, or guarantee safety. "
                    "Do not visit suspicious links."
                )

st.divider()

st.caption(
    "Cybersecurity Mini Project | QR Code Safety Checker"
)

