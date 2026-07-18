import requests


base_url = "https://api.neshan.org/v2/reverse"

params = {
    'lat': 34.79799423678742,
    'lng':48.51277755169403, 
}

headers = {
    'Api-Key': 'service.6a874f0656f34e00ba911d3aeca209ec',
}

response = requests.get(base_url, headers=headers, params=params, timeout=10)
address_data = response.json()
print("\n--- پاسخ دریافتی ---")
print(address_data['formatted_address'])