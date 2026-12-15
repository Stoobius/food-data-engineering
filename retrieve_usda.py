import json
response = open("USDA-tofu-readable.json")
raw_data = response.read()
response.close()
parsed_data = json.loads(raw_data)
usda_products_list = parsed_data["foods"]

print("Data source: USDA FoodData Central")
print("Snapshot file: USDA-tofu-readable.json")

for current_product_dict in usda_products_list:
    print("FDC ID:", current_product_dict["fdcId"])
    print("Product:", current_product_dict["description"])
    print("Brand owner:", current_product_dict["brandOwner"])
    print("Barcode:", current_product_dict["gtinUpc"])
    print("publication date:", current_product_dict["publishedDate"])
    print("Serving size:", current_product_dict["servingSize"])
    print("Serving unit:", current_product_dict["servingSizeUnit"])
    print(type(current_product_dict["servingSize"]))
    print("Nutrient count:", len(current_product_dict["foodNutrients"]))
    for current_nutrient_dict in current_product_dict["foodNutrients"]:
        print(current_nutrient_dict["nutrientName"], current_nutrient_dict["value"], current_nutrient_dict["unitName"])
    print("-" * 40)

print("Total products processed:", len(usda_products_list))
print("Total search results:", parsed_data["totalHits"])

