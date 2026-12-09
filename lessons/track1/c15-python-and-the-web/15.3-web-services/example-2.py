import os
import requests

def get_json(url, **params):
    key = os.environ.get("WEATHER_API_KEY", "demo-key")
    try:
        r = requests.get(url, params=params, headers={"Authorization": f"Bearer {key}"}, timeout=2)
        r.raise_for_status()
        return r.json()
    except requests.Timeout:
        return {"error": "the service took too long"}
    except requests.ConnectionError:
        return {"error": "could not reach the service"}
    except requests.HTTPError as e:
        return {"error": f"service answered {e.response.status_code}"}

print(get_json("http://127.0.0.1:9/never-listening", city="Paris"))
print(requests.Request("GET", "https://api.example.com/v1/weather", params={"city": "Saint-Jérôme", "units": "metric"}).prepare().url)