import json

import requests
url = "https://static2.zotabox.com/api/shopify/73554526463/facebook_chat/data.js"
response = requests.get(url)
print(response.status_code)
data = json.loads(response.text)
print(data)