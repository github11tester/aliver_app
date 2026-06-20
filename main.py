import time

import requests

while True:
    requests.get('https://deploy-test-ocr5.onrender.com/')
    time.sleep(600)