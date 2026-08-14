from fastapi import FastAPI, Query, HTTPException
from typing import Annotated

app = FastAPI()

MAHSULOTLAR = [
    {"artikul": "UZ-1001-AB", "nom": "quloqchin", "kategoriya": "elektronika", "tannarx": 85000, "narx": 129000,
     "ombor": 14, "sotuv": 132, "sana": "2026-01-12"},
    {"artikul": "UZ-1002-CD", "nom": "Telefon", "kategoriya": "aksessuar", "tannarx": 12000, "narx": 25000,
     "ombor": 0, "sotuv": 410, "sana": "2026-02-03"},
    {"artikul": "UZ-1003-EF", "nom": "Quvvat banki 10000mAh", "kategoriya": "elektronika", "tannarx": 95000,
     "narx": 145000, "ombor": 7, "sotuv": 88, "sana": "2026-01-28"},
    {"artikul": "UZ-1004-GH", "nom": "Elektr choynak", "kategoriya": "maishiy", "tannarx": 110000, "narx": 168000,
     "ombor": 22, "sotuv": 55, "sana": "2026-03-10"},
    {"artikul": "UZ-1005-IJ", "nom": "USB-C kabel 2m", "kategoriya": "aksessuar", "tannarx": 8000, "narx": 19000,
     "ombor": 130, "sotuv": 620, "sana": "2026-02-17"},
    {"artikul": "UZ-1006-KL", "nom": "Simsiz sichqoncha", "kategoriya": "elektronika", "tannarx": 45000, "narx": 72000,
     "ombor": 0, "sotuv": 240, "sana": "2026-01-05"},
    {"artikul": "UZ-1007-MN", "nom": "Termos 750ml", "kategoriya": "maishiy", "tannarx": 55000, "narx": 89000,
     "ombor": 18, "sotuv": 97, "sana": "2026-03-22"},
    {"artikul": "UZ-1008-OP", "nom": "Sport futbolka", "kategoriya": "kiyim", "tannarx": 38000, "narx": 65000,
     "ombor": 41, "sotuv": 175, "sana": "2026-02-28"},
    {"artikul": "UZ-1009-QR", "nom": "Noutbuk sumkasi", "kategoriya": "aksessuar", "tannarx": 62000, "narx": 98000,
     "ombor": 9, "sotuv": 63, "sana": "2026-04-02"},
    {"artikul": "UZ-1010-ST", "nom": "Mexanik klaviatura", "kategoriya": "elektronika", "tannarx": 210000,
     "narx": 315000, "ombor": 4, "sotuv": 29, "sana": "2026-03-15"},
    {"artikul": "UZ-1011-UV", "nom": "Qishki qalpoq", "kategoriya": "kiyim", "tannarx": 22000, "narx": 39000,
     "ombor": 0, "sotuv": 310, "sana": "2026-01-19"},
    {"artikul": "UZ-1012-WX", "nom": "Kofe qaynatgich", "kategoriya": "maishiy", "tannarx": 175000, "narx": 265000,
     "ombor": 6, "sotuv": 41, "sana": "2026-04-11"},
]


@app.get('/product')
async def search(product: Annotated[str, Query(min_length=2, max_length=50)]):
    for i in MAHSULOTLAR:
        if i['nom'] == product:
           return i

        raise HTTPException(
                detail='no information',
                status_code=404,
            )

@app.get('/all')
async def get_all():
    return MAHSULOTLAR
@app.get('/category')
async def categorying(categories:Annotated[list[str],Query()]):
    a=[]
    for i in MAHSULOTLAR:
            for k in categories:
             if  i['kategoriya']==k:
               a.append(i)
    return a
def main(paths:list):
 for i in range(len(paths)):
     if paths[i] == int or paths[i] == str:
         return paths
     else:
         for j in paths[i]:
             if str(j) in paths[-1]:
               return j[i]


