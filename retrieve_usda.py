import urllib.request
import json
api_url = "https://api.nal.usda.gov/fdc/v1/foods/search?api_key=DEMO_KEY&query=tofu&dataType=Branded&pageSize=2"
response = urllib.request.urlopen(api_url, timeout=30)
raw_data = response.read()
parsed_data = json.loads(raw_data)
usda_products_list = parsed_data["foods"]

first_product_dict = usda_products_list[0]
print(first_product_dict.keys())
print(first_product_dict["gtinUpc"])