import os
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

# تحميل المتغيرات من ملف .env
load_dotenv()

# 1. قراءة وتحليل البيانات من ملف sales.csv
df = pd.read_csv("sales.csv")
df["Total"] = df["Quantity"] * df["Price"]

total_revenue = df["Total"].sum()
category_sales = df.groupby("Category")["Total"].sum().to_string()
top_product = df.groupby("Product")["Total"].sum().idxmax()

summary = f"""إجمالي الإيرادات: ${total_revenue}

المبيعات حسب الفئة:
{category_sales}

المنتج الأعلى مبيعاً: {top_product}"""

# 2. الاتصال بـ OpenRouter للحصول على التوصيات
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

prompt = f"""
أنت محلل بيانات خبير. بناءً على ملخص مبيعات المتجر التالي:
{summary}
قدم 3 ملاحظات سريعة وتوصية عملية واحدة لزيادة الأرباح باللغة العربية بشكل مختصر وواضح.
"""

response = client.chat.completions.create(
    model="openrouter/free",
    messages=[{"role": "user", "content": prompt}],
)

ai_recommendations = response.choices[0].message.content

# 3. حفظ التقرير النهائي في ملف report.md
report_content = f"""# تقرير تحليل المبيعات والتوصيات

## ملخص البيانات
{summary}

## توصيات الذكاء الاصطناعي
{ai_recommendations}
"""

with open("report.md", "w", encoding="utf-8") as f:
    f.write(report_content)

print("✅ تم تحليل البيانات وحفظ التقرير بنجاح في ملف report.md")