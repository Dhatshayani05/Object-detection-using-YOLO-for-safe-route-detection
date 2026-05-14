import googlemaps

API_KEY = "AIzaSyCdz5PYe19yCcEouT-Pz99e3MLy8dV2fiw"  # Replace with your actual API key
gmaps = googlemaps.Client(key=API_KEY)

result = gmaps.geocode("Potheri, India")
print(result)
