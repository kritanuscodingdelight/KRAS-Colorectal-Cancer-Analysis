import requests

url = "https://www.cbioportal.org/api/studies"

r = requests.get(url, timeout=30)
r.raise_for_status()

studies = r.json()

print(f'Available studies: {len(studies)}')