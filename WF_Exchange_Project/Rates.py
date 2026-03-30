import requests
import json

URL = "https://api.frankfurter.dev"

def BaseRates():
    #get request
    request = requests.get(URL+"/v2/rates?base=GBP&quotes=EUR,USD,AUD")

    #get request status, if correct (200) write data to json file
    if request.status_code == 200:
        with open('data.json', 'w') as f:
            json.dump(request.json(), f, indent=4)
    else:
        print("bad request")

BaseRates()