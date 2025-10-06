from math import sqrt
#1
# kun = input("kun nomini kiriting: ")
#
# o = 47
# s = 22000
#
# d = ["shanba", "yakshanba"]
#
# if kun in d :
#     st = o * 1.5
# else:
#     st = o
#
# d = int(st * s)
#
# print(f"{kun.capitalize()} kuni daromat: {d}som.")
#2
# qadamlar_soni = 8200
# qadam_uzunligi = 0.7  # metr
# masofa_metrda = qadamlar_soni * qadam_uzunligi
# masofa_km = masofa_metrda / 1000
# print(f"{masofa_km:.2f} km")
#3
# chiroq_soni = 4
# quvvat_vatt = 60
# ish_vaqti_soat = 6
#
# energiya_kvt_soat = (chiroq_soni * quvvat_vatt * ish_vaqti_soat) / 1000
# print(f"{energiya_kvt_soat:.2f} kVt·soat")
#4
# # Bitta to'rt uchun ingredientlar
# un = 450  # gramm
# tuxum = 5  # dona
# shakar = 250  # gramm
#
# # Tayyorlanadigan to'rtlar soni
# tort_soni = 3
#
# # Umumiy hisob
# jami_un = un * tort_soni
# jami_tuxum = tuxum * tort_soni
# jami_shakar = shakar * tort_soni
#
# # Natijani chiqarish
# print(f"Un: {jami_un} gramm")
# print(f"Tuxum: {jami_tuxum} dona")
# print(f"Shakar: {jami_shakar} gramm")
#5
# # Foydalanuvchidan ma'lumotlarni olish
# boi = float(input("Bo'yingizni metrlarda kiriting (masalan: 1.75): "))
# vazn = float(input("Vazningizni kilogrammlarda kiriting (masalan: 68): "))
#
# # BMI ni hisoblash
# bmi = vazn / (boi ** 2)
#
# # BMI ni 2 xona aniqlikda chiqarish
# print(f"Sizning BMI: {bmi:.2f}")
#
# # BMI asosida sog'liq toifasini aniqlash
# if bmi < 18.5:
#     print("Toifa: Ozg'in")
# elif 18.5 <= bmi < 25:
#     print("Toifa: Normal vazn")
# elif 25 <= bmi < 30:
#     print("Toifa: Ortiqcha vazn")
# else:
#     print("Toifa: Semizlik muammosi")
#6
# boshlangich_suv = 1200
# kunlik_qoldiq = 0.988
# kunlar_soni = 10
#
# oxirgi_suv = boshlangich_suv * (kunlik_qoldiq ** kunlar_soni)
# print(f"{oxirgi_suv:.1f} litr")
#7
# import math
#
# kitob_bet = 480
# kunlik_oqish_faiz = 0.12
# minimal_qolgan = 1 / kitob_bet
#
# t = math.log(minimal_qolgan) / math.log(1 - kunlik_oqish_faiz)
# t = math.ceil(t)  # Yuqoriga qarab yaxlitlash
#
# print(f"Kitobni tugatish uchun kerak bo'ladigan kunlar soni: {t} kun")
#8
# # Boshlang'ich yo'nalish (shimol)
# boshlangich_burchak = 0
#
# # Birinchi burilish: g'arbga 30° ostida (g'arb 270° ga teng, lekin berilgan 30° ni to'g'ridan-to'g'ri qo'shamiz)
# burilish1 = 270 + 30  # Agar g'arbni 270 deb olsak, lekin masalada 30° deb berilgan. Lekin masala shunday: "g'arb tomoniga 30° burchak ostida burildi", bu noto'g'ri tushunilishi mumkin.
#
#
# # Shunday qilib:
# burilish1 = 330
# burilish2 = 75
#
# # Yakuniy burchakni hisoblash:
# yakuniy_burchak = (boshlangich_burchak + burilish1 + burilish2) % 360
#
# print(f"Robotning yakuniy burchagi: {yakuniy_burchak}°")
#9
# import math
#
# # Pitsa radiusi (santimetrda)
# r = 20
#
# # Do'stlar soni
# n = 8
#
# # Pitsa yuzasi
# S = math.pi * r**2
#
# # Har bir do'stga tushadigan yuzani hisoblash
# har_bir_do'st_yuzasi = S / n
#
# print(f"Har bir do'stga tushadigan pitsa yuza: {har_bir_do'st_yuzasi:.2f} kvadrat santimetr")
#10
# # Mahsulotlar narxlari
# mahsulot1 = 12000
# mahsulot2 = 25000
# mahsulot3 = 9000
#
# # Umumiy summa
# umumiy_summa = mahsulot1 + mahsulot2 + mahsulot3
#
# # Chegirma foizi
# chegirma_foizi = 0.10
#
# if umumiy_summa > 40000:
#     chegirma = umumiy_summa * chegirma_foizi
#     yakuniy_summa = umumiy_summa - chegirma
#     print(f"Chegirma qo'llanildi! Yakuniy to'lov: {yakuniy_summa} so'm")
# else:
#     print(f"Chegirma qo'llanilmadi. To'lov summasi: {umumiy_summa} so'm")
#11
# # Foydalanuvchidan tomon uzunligini olish
# a = float(input("Kub tomonining uzunligini kiriting (sm): "))
#
# # Dastlabki hajm
# V1 = a ** 3
#
# # Hajmning 0.8% kengayishi
# V2 = V1 * (1 + 0.008)
#
# print(f"Yangi haroratdagi muz hajmi: {V2:.3f} kub santimetr")
#12
# # Haftaning ish kunlari va soatlari
# hafta_kunlari = {
#     "Dushanba": 7.5,
#     "Seshanba": 7.5,
#     "Chorshanba": 7.5,
#     "Payshanba": 7.5,
#     "Juma": 3.75,
#     "Shanba": 0,
#     "Yakshanba": 0
# }
#
# # Haftalik jami ish soatini hisoblash
# jami_soat = sum(hafta_kunlari.values())
#
# print(f"Anvar bir haftada jami {jami_soat} soat ishlaydi.")
#13
# # Masofani foydalanuvchidan olish
# masofa = float(input("Masofani (km) kiriting: "))
#
# # Tariflarni belgilash
# minimal_masofa = 2
# minimal_tolov = 10000
# qo'shimcha_km_tolovi = 4000
#
# # To'lovni hisoblash
# if masofa <= minimal_masofa:
#     umumiy_tolov = minimal_tolov
# else:
#     qo'shimcha_km = masofa - minimal_masofa
#     umumiy_tolov = minimal_tolov + qo'shimcha_km * qo'shimcha_km_tolovi
#
# print(f"Umumiy to'lov: {int(umumiy_tolov)} so'm")
#14
# # Berilgan ma'lumotlar
# gramm_oltin = 8.3
# oltin_narxi_gramm = 780000
# ustaning_foizi = 0.02  # 2%
#
# # Oltinning narxi
# oltin_narxi = gramm_oltin * oltin_narxi_gramm
#
# # Ustaga to'lov
# usta_tolovi = oltin_narxi * ustaning_foizi
#
# # Yakuniy narx
# yakuniy_narx = oltin_narxi + usta_tolovi
#
# print(f"Uzukning yakuniy narxi: {int(yakuniy_narx)} so'm")
#15
#
# r = 6371
# h = 550
# d = sqrt(2 * r * h + h**2)
# print(d)
#16
# u = 800*12
# f = (u * 5)/ 1000
# print(f)
#17
# a = 3
# b = 4
# d = sqrt(a**2 + b**2)
# print(d)
#18
# P = 10000000 # aljak pling
# a = 10000000/100 # 1foizi  tapamiz
# s = a * 2 # chiqan javobi kopzytiramiz
# b = s * 12 #12oya kopaytiramiz
# v = P + b #algan pla qashamiz
# print(v) # qaytaradigan pling
#19