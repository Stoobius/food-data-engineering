import urllib.request
import json
api_url = "https://api.nal.usda.gov/fdc/v1/foods/search?api_key=DEMO_KEY&query=tofu&dataType=Branded&pageSize=2"
response = urllib.request.urlopen(api_url, timeout=30)
raw_data = response.read()
parsed_data = json.loads(raw_data)
usda_products_list = parsed_data["foods"]

for current_product_dict in usda_products_list:
    print(current_product_dict["fdcId"])
    print(current_product_dict["description"])
    print(current_product_dict["brandOwner"])
    print(current_product_dict["gtinUpc"])
    print(current_product_dict["publishedDate"])
    print(current_product_dict["servingSize"])
    print(current_product_dict["servingSizeUnit"])
    print(type(current_product_dict["servingSize"]))
    print(len(current_product_dict["foodNutrients"]))
    for current_nutrient_dict in current_product_dict["foodNutrients"]:
        print(current_nutrient_dict["nutrientName"])

print(parsed_data.keys())
     

    
    
    