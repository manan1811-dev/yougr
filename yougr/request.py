from curl_cffi import requests as re

def request(url):
    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'cache-control': 'no-cache',
        'content-type': 'text/plain;charset=UTF-8',
        'origin': 'https://www.you.gr',
        'pragma': 'no-cache',
        'priority': 'u=1, i',
        'referer': 'https://www.you.gr/',
        'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'no-cors',
        'sec-fetch-site': 'cross-site',
        'sec-fetch-storage-access': 'active',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
        'x-browser-channel': 'stable',
        'x-browser-copyright': 'Copyright 2026 Google LLC. All Rights Reserved.',
        'x-browser-validation': 'iy/IT6OolEaIa3Ez/HnN2UGAbZU=',
        'x-browser-year': '2026',
        'x-client-data': 'CKmdygEIlKHLAQiFoM0BCIPNlDAIls+UMA==',
        'Cookie': '__Secure-3PSID=g.a0009wgelZzskJHROx1TDESJ0gCDBaU2fJhKFSIIH-861Ya_B5YylTpZ6BtmzwmCMmEvJKt3dAACgYKARwSARASFQHGX2Mi9cykgsK-a1NLtmKRbGW6exoVAUF8yKp2MfLDjVqejk9JpwNY9MPd0076; __Secure-3PAPISID=-Ysq7AXc1PTP-3yT/ARTjUi8CCWfIrs6Ch; NID=532=cK7LgRQP_zl7ExNCioJKjv4s0HV9k5Ybf46_MKcsOEXiPR_oVK-Ym2s-uxD0IMFVmwbNLehoHSfLwgMKstnHPo48rD0MUB82mENnWcajxYXIRfIhgSb94x-kUyhQmhz1dbWOgbhqw-6xYgKIjAOZc01RQMC1ApW_oPDD6BfmyzHQmdofTui1yYjgl1WIclRgrE4IlBjA4gk880k7PHxgA-Cwu4gHPGr8SMmfv15Yky1lwXVhiu0hN8rbv8-OU0zT3UxXxg6HKfJ5ldMXmoX0oTVeny0TI5aNQlv9EwU47pTxW0-CvU6uM7jCQzttqLWTbE7wNsz4wqUwT0rYZmSxEVLKvUS7b9X9ESz7OOqE19TUbI-tBHjeVQ; __Secure-3PSIDTS=sidts-CjcByojQUxO_9aRkAXyb1xmi548sphlD5tuTBAGeHQPsN8QN9QeDgy-JOXHjwaBXJ5tkv_oX61h_EAA; __Secure-3PSIDRTS=sidts-CjcByojQUxO_9aRkAXyb1xmi548sphlD5tuTBAGeHQPsN8QN9QeDgy-JOXHjwaBXJ5tkv_oX61h_EAA; __Secure-3PSIDCC=AKEyXzUHes5wyCT2fMHuEW7zGioVMg557-7xK5zsvvRDOPKD7oMeduPkr-NSMXJ7bCPn774qSw'
    }

    response=re.get(url,headers=headers,impersonate='chrome120')
    if response.status_code==200:
        
        return response.text
    else:
        return "Error"
