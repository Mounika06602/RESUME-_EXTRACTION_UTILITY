import requests

with open("dummy.docx", "wb") as f:
    f.write(b"PK\x03\x04") # fake zip header

url = "http://localhost:8000/api/extract-resume"
files = {'file': ('dummy.docx', open('dummy.docx', 'rb'), 'application/vnd.openxmlformats-officedocument.wordprocessingml.document')}
try:
    response = requests.post(url, files=files)
    print("Status:", response.status_code)
    print("Response:", response.text)
except Exception as e:
    print("Error:", e)
