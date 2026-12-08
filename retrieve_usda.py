import urllib.request
import json
api_url = "https://api.nal.usda.gov/fdc/v1/foods/search?api_key=DEMO_KEY&query=tofu&dataType=Branded&pageSize=2"
response = urllib.request.urlopen(api_url, timeout=30)
raw_data = response.read()
parsed_data = json.loads(raw_data)
usda_products_list = parsed_data["foods"]

print(type(usda_products_list))
print(len(usda_products_list))
print(type(usda_products_list[0]))
