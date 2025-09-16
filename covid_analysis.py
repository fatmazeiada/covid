import pandas as pd
import matplotlib.pyplot as plt
import os

CSV_FILE = "covid_data.csv"

# 1. قراءة الملف
if not os.path.exists(CSV_FILE):
    print(f"❌ الملف '{CSV_FILE}' مش موجود في نفس الفولدر!\nتأكدي إنك نزلتيه وحطيتيه جنب covid_analysis.py")
    exit()

df = pd.read_csv(CSV_FILE)
print("✅ تم تحميل البيانات بنجاح\n")

# 2. تأكد الأعمدة المطلوبة
required_cols = {"Country", "Confirmed", "Deaths", "Recovered"}
if not required_cols.issubset(set(df.columns)):
    print("⚠️ الملف لازم يحتوي الأعمدة التالية: Country, Confirmed, Deaths, Recovered")
    print("الأعمدة الموجودة حالياً:", list(df.columns))
    exit()

# 3. تنظيف بسيط (حذف الصفوف الناقصة)
df = df.dropna(subset=["Country", "Confirmed", "Deaths", "Recovered"])

# 4. حساب نسبة الوفيات (DeathRate) ونسبة الشفاء (RecoveryRate)
df["DeathRate"] = (df["Deaths"] / df["Confirmed"]) * 100
df["RecoveryRate"] = (df["Recovered"] / df["Confirmed"]) * 100

# 5. طباعة لمحة سريعة
print("📊 أول 10 صفوف:")
print(df.head(10).to_string(index=False))
print("\n🔍 إحصائيات سريعة:")
print(df[["Confirmed", "Deaths", "Recovered", "DeathRate", "RecoveryRate"]].describe().to_string())

# 6. Top lists
top_confirmed = df.sort_values("Confirmed", ascending=False).head(10)
top_deathrate = df.sort_values("DeathRate", ascending=False).head(10)

print("\n🧾 أعلى 10 دول من حيث الحالات المؤكدة:")
print(top_confirmed[["Country", "Confirmed"]].to_string(index=False))

print("\n🧾 أعلى 10 دول من حيث نسبة الوفيات:")
print(top_deathrate[["Country", "DeathRate", "Deaths", "Confirmed"]].to_string(index=False))

# 7. عمل مجلد outputs لحفظ الصور والـ CSV الجديد
out_dir = "outputs"
os.makedirs(out_dir, exist_ok=True)

# 8. رسم: أعلى 10 دول من حيث الإصابات (Bar)
plt.figure(figsize=(10,6))
plt.bar(top_confirmed["Country"], top_confirmed["Confirmed"])
plt.xticks(rotation=45, ha="right")
plt.title("Top 10 Countries by Confirmed Cases")
plt.ylabel("Confirmed Cases")
plt.tight_layout()
plt.savefig(os.path.join(out_dir, "top10_confirmed.png"))
plt.close()
print(f"\n📁 تم حفظ صورة: {os.path.join(out_dir, 'top10_confirmed.png')}")

# 9. رسم: أعلى 10 دول من حيث نسبة الوفيات (Line)
plt.figure(figsize=(10,6))
plt.plot(top_deathrate["Country"], top_deathrate["DeathRate"], marker="o")
plt.xticks(rotation=45, ha="right")
plt.title("Top 10 Countries by Death Rate (%)")
plt.ylabel("Death Rate (%)")
plt.tight_layout()
plt.savefig(os.path.join(out_dir, "top10_deathrate.png"))
plt.close()
print(f"📁 تم حفظ صورة: {os.path.join(out_dir, 'top10_deathrate.png')}")

# 10. حفظ ملف CSV جديد مع الأعمدة المحسوبة
out_csv = os.path.join(out_dir, "covid_data_with_rates.csv")
df.to_csv(out_csv, index=False)
print(f"📁 تم حفظ CSV جديد: {out_csv}")

print("\n✅ انتهى التحليل. افتحي ملف الصور داخل فولدر 'outputs' أو ابص على 'covid_data_with_rates.csv' للمراجعة.")
