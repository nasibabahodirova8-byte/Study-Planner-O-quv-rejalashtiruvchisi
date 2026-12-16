
import json
import os
from datetime import datetime, date

FAYL = "vazifalar.json"


# Vazifalarni fayldan yuklash
def vazifalarni_yuklash():
    if os.path.exists(FAYL):
        try:
            with open(FAYL, "r", encoding="utf-8") as fayl:
                return json.load(fayl)
        except json.JSONDecodeError:
            return []
    return []


# Vazifalarni faylga saqlash
def saqlash():
    with open(FAYL, "w", encoding="utf-8") as fayl:
        json.dump(vazifalar, fayl, ensure_ascii=False, indent=4)


vazifalar = vazifalarni_yuklash()


# Yangi vazifa qo'shish
def vazifa_qoshish():
    nom = input("Vazifa nomini kiriting: ").strip()

    if not nom:
        print("Vazifa nomi bo'sh bo'lmasligi kerak!")
        return

    muddat = input("Muddatni kiriting (YYYY-MM-DD): ")

    try:
        datetime.strptime(muddat, "%Y-%m-%d")
    except ValueError:
        print("Sana noto'g'ri formatda kiritildi!")
        return

    yangi_vazifa = {
        "id": max([v["id"] for v in vazifalar], default=0) + 1,
        "nom": nom,
        "muddat": muddat,
        "bajarildi": False
    }

    vazifalar.append(yangi_vazifa)
    saqlash()

    print("Vazifa muvaffaqiyatli qo'shildi!")


# Barcha vazifalarni ko'rish
def vazifalarni_korish():
    if not vazifalar:
        print("Hozircha vazifalar mavjud emas.")
        return

    print("\n===== VAZIFALAR RO'YXATI =====")

    for v in vazifalar:
        holat = "Bajarildi" if v["bajarildi"] else "Bajarilmadi"

        if not v["bajarildi"] and v["muddat"] < str(date.today()):
            holat = "Muddati o'tgan"

        print(f"""
ID: {v['id']}
Vazifa: {v['nom']}
Muddat: {v['muddat']}
Holat: {holat}
--------------------------""")


# Vazifani bajarilgan deb belgilash
def vazifani_bajarish():
    vazifalarni_korish()

    try:
        raqam = int(input("Bajarilgan vazifa ID sini kiriting: "))
    except ValueError:
        print("Raqam kiriting!")
        return

    for v in vazifalar:
        if v["id"] == raqam:
            v["bajarildi"] = True
            saqlash()
            print("Vazifa bajarilgan deb belgilandi!")
            return

    print("Bunday ID topilmadi!")


# Vazifani o'chirish
def vazifani_ochirish():
    vazifalarni_korish()

    try:
        raqam = int(input("O'chiriladigan vazifa ID sini kiriting: "))
    except ValueError:
        print("Raqam kiriting!")
        return

    for v in vazifalar:
        if v["id"] == raqam:
            vazifalar.remove(v)
            saqlash()
            print("Vazifa o'chirildi!")
            return

    print("Bunday ID topilmadi!")


# O'quv jarayoni statistikasini ko'rish
def statistika():
    jami = len(vazifalar)
    bajarilgan = sum(1 for v in vazifalar if v["bajarildi"])
    bajarilmagan = jami - bajarilgan

    foiz = (bajarilgan / jami * 100) if jami > 0 else 0

    print("\n===== STATISTIKA =====")
    print("Jami vazifalar:", jami)
    print("Bajarilgan:", bajarilgan)
    print("Bajarilmagan:", bajarilmagan)
    print("Bajarilish foizi:", round(foiz, 1), "%")


# ASOSIY MENYU
while True:
    print("""
====== STUDY PLANNER ======

1. Yangi vazifa qo'shish
2. Vazifalarni ko'rish
3. Vazifani bajarilgan deb belgilash
4. Vazifani o'chirish
5. Statistikani ko'rish
0. Dasturdan chiqish
""")

    tanlov = input("Tanlovingizni kiriting: ")

    if tanlov == "1":
        vazifa_qoshish()

    elif tanlov == "2":
        vazifalarni_korish()

    elif tanlov == "3":
        vazifani_bajarish()

    elif tanlov == "4":
        vazifani_ochirish()

    elif tanlov == "5":
        statistika()

    elif tanlov == "0":
        print("Dastur yakunlandi. Omad!")
        break

    else:
        print("Noto'g'ri tanlov! Qayta urinib ko'ring.")



