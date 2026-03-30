import requests
import json

URL = "https://api.frankfurter.dev"

request = requests.get(URL+"/v2/rates?base=GBP&quotes=EUR,USD,AUD")

if request.status_code == 200:
    with open('data.json', 'w') as f:
        json.dump(request.json(), f, indent=4)
else:
    print("bad request")
