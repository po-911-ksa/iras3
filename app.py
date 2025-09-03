import streamlit as st
import pandas as pd
from io import StringIO
import matplotlib.pyplot as plt

# ----------------------------------------------------------
# تخزين البيانات داخل الكود
# ----------------------------------------------------------
csv_data = """sepal_length,sepal_width,petal_length,petal_width,species
5.1,3.5,1.4,0.2,Iris-setosa
4.9,3,1.4,0.2,Iris-setosa
4.7,3.2,1.3,0.2,Iris-setosa
4.6,3.1,1.5,0.2,Iris-setosa
5,3.6,1.4,0.2,Iris-setosa
5.4,3.9,1.7,0.4,Iris-setosa
4.6,3.4,1.4,0.3,Iris-setosa
5,3.4,1.5,0.2,Iris-setosa
4.4,2.9,1.4,0.2,Iris-setosa
4.9,3.1,1.5,0.1,Iris-setosa
6.7,3,5.2,2.3,Iris-virginica
6.3,2.5,5,1.9,Iris-virginica
6.5,3,5.2,2,Iris-virginica
6.2,3.4,5.4,2.3,Iris-virginica
5.9,3,5.1,1.8,Iris-virginica
7,3.2,4.7,1.4,Iris-versicolor
6.4,3.2,4.5,1.5,Iris-versicolor
6.9,3.1,4.9,1.5,Iris-versicolor
5.5,2.3,4,1.3,Iris-versicolor
6.5,2.8,4.6,1.5,Iris-versicolor
"""

# ----------------------------------------------------------
# تحويل النص DataFrame
# ----------------------------------------------------------
df = pd.read_csv(StringIO(csv_data))

# ----------------------------------------------------------
# واجهة Streamlit
# ----------------------------------------------------------
st.set_page_config(page_title="🌸 Iris Dataset Explorer", layout="wide")
st.title("🌸 استكشاف بيانات Iris")
st.write("هذه صفحة تفاعلية لعرض وتحليل بيانات أزهار Iris 🌺")

# ----------------------------------------------------------
# قسم 1: عرض البيانات
# ----------------------------------------------------------
st.header("📊 البيانات الخام")
st.dataframe(df, use_container_width=True)

# ----------------------------------------------------------
# قسم 2: البحث
# ----------------------------------------------------------
st.header("🔍 البحث داخل البيانات")
search_term = st.text_input("أدخل كلمة البحث (مثلاً: setosa, virginica, versicolor):")

if search_term:
    results = df[df.apply(lambda row: row.astype(str).str.contains(search_term, case=False).any(), axis=1)]
    if not results.empty:
        st.success(f"تم العثور على {len(results)} صفوف مطابقة ✅")
        st.dataframe(results, use_container_width=True)
    else:
        st.warning("⚠️ لا توجد نتائج مطابقة")

# ----------------------------------------------------------
# قسم 3: إحصائيات وصفية
# ----------------------------------------------------------
st.header("📈 ملخص إحصائي للبيانات")
st.write(df.describe())

# ----------------------------------------------------------
# قسم 4: توزيع الأنواع
# ----------------------------------------------------------
st.header("🌺 توزيع الأنواع")
species_count = df["species"].value_counts()

fig, ax = plt.subplots()
species_count.plot(kind="bar", ax=ax, color=["#FF9999","#66B2FF","#99FF99"])
ax.set_xlabel("النوع")
ax.set_ylabel("عدد العينات")
ax.set_title("توزيع الأنواع")
st.pyplot(fig)

# ----------------------------------------------------------
# قسم 5: Scatter Plot
# ----------------------------------------------------------
st.header("📉 العلاقة بين Sepal Length و Petal Length")
fig2, ax2 = plt.subplots()
for species, data in df.groupby("species"):
    ax2.scatter(data["sepal_length"], data["petal_length"], label=species, s=100)
ax2.set_xlabel("Sepal Length")
ax2.set_ylabel("Petal Length")
ax2.legend()
st.pyplot(fig2)

# ----------------------------------------------------------
# قسم 6: Boxplot باستخدام pandas مباشرة
# ----------------------------------------------------------
st.header("📦 مقارنة Sepal Width بين الأنواع")
fig3, ax3 = plt.subplots()
df.boxplot(column="sepal_width", by="species", ax=ax3, grid=False)
ax3.set_title("Sepal Width حسب النوع")
ax3.set_ylabel("Sepal Width")
st.pyplot(fig3)

# ----------------------------------------------------------
# قسم 7: شرح مبسط
# ----------------------------------------------------------
st.header("📝 شرح البيانات")
st.markdown("""
- **sepal_length**: طول السبلات (أوراق الزهرة الخارجية).  
- **sepal_width**: عرض السبلات.  
- **petal_length**: طول البتلات (الزهور الداخلية).  
- **petal_width**: عرض البتلات.  
- **species**: نوع الزهرة (Setosa 🌸, Versicolor 🌼, Virginica 🌺).  

> هذه البيانات مشهورة في علم البيانات وتستخدم غالبًا في **التعلم الآلي** لتجربة خوارزميات التصنيف.
""")
