import requests

url = "https://www.cbioportal.org/api/studies"

r = requests.get(url, timeout=30)
r.raise_for_status()

for study in r.json():
    if 'colorectal' in study['name'].lower():
        print(study["studyId"], "|", study['name'])