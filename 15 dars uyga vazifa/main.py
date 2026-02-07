"""Uyga vazifa, darsda Foydalanuvchi (Users) ma'lumotlarini Json formatida requests
yordamida sitedan oldik, endi siz Posts dan ma'lumotlarni alohida filega darsdagidek chiqarishingiz va file natijasi
 va kodini 1 ta filera platformaga yuklashingiz kerak !

Ma'lumotni olish uchun manba:
https://jsonplaceholder.typicode.com/posts"""
import requests
import json
from dotenv import load_dotenv
import os

load_dotenv()

url = os.getenv("URL")

r = requests.get(url)

if r.status_code == 200:
    posts = r.json()

    with open("posts.json", "w", encoding="utf-8") as file:
        json.dump(posts, file, indent=4)

    print("posts.json muvaffaqiyatli yaratildi")

else:
    print("Server xato qaytardi ", r.status_code)




