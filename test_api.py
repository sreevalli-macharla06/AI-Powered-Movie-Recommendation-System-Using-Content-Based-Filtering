import requests

API_KEY = "f51038f5f4e420f6ff38ea868dcdc2e4"

url = f"https://api.themoviedb.org/3/movie/19995?api_key={API_KEY}"

try:
    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=20
    )

    print("Status:", response.status_code)
    print(response.text[:100])

except Exception as e:
    print("ERROR:", e)