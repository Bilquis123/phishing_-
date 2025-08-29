def check_url(url):
    if "login" in url or "verify" in url or "update" in url:
        print("?? Suspicious URL:", url)
    else:
        print("? Safe URL")

# Ask user for a URL
user_url = "https://chatgpt.com/c/68b209c9-68ec-832c-8a92-058789e4f38e"
check_url(user_url)
