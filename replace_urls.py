import re


def replace_urls(text):
    pattern = r'https?://[a-zA-Z0-9./]+'
    return re.sub(pattern, '[LINK REMOVED]', text)


text = "Check this site: https://example.com and http://google.com"
print(replace_urls(text))
