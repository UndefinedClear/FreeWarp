import base64
import datetime
import os
import time
import uuid
import requests

API_URL = "https://api.cloudflareclient.com/v0a1925/reg"

HEADERS = {
    "Content-Type": "application/json; charset=UTF-8",
    "User-Agent": "okhttp/3.12.1"
}

def generate_warp_payload():
    """Генерирует валидный full-payload для Cloudflare"""
    dummy_public_key = base64.b64encode(os.urandom(32)).decode('utf-8')
    current_time = datetime.datetime.now(datetime.timezone.utc)
    tos_timestamp = current_time.isoformat(timespec='milliseconds').replace('+00:00', 'Z')
    
    return {
        "key": dummy_public_key,
        "install_id": str(uuid.uuid4()),
        "fcm_token": "",
        "tos": tos_timestamp,
        "model": "Google Pixel 7",
        "type": "Android",
        "locale": "en_US"
    }

def create_main_account():
    """Создаем личный базовый аккаунт"""
    payload = generate_warp_payload()
    
    try:
        response = requests.post(API_URL, json=payload, headers=HEADERS, timeout=10)
        
        if response.status_code != 200:
            print(f"[-] Сервер вернул ошибку {response.status_code}")
            return None, None, None

        data = response.json()
        account_id = data["id"]
        token = data["token"]
        license_key = data["account"]["license"]

        return account_id, token, license_key
        
    except Exception as error:
        print(f"[-] Не удалось создать аккаунт: {error}")
        return None, None, None

if __name__ == "__main__":
    # Создаем аккаунт
    my_id, my_token, my_key = create_main_account()
    
    if my_id and my_token:
        with open("free_account.warp", "w") as file:
            file.write(f"ID: {my_id}\nToken: {my_token}\nLicense Key: {my_key}\n")

        print("\n" + "="*55)
        print(f"[🎉] Warp Free")
        print(f"[🔑] Key: {my_key}")
        print(f"[ℹ️] Use it as a clean WireGuard/WARP endpoint in 3x-ui.")
        print(f"[ℹ️] Key was saved into: 'free_account.warp'")
        print("="*55)