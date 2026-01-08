import streamlit as st

# -------------------------
# تنظیمات صفحه
# -------------------------
st.set_page_config(page_title="آموزش جبر مجرد", layout="centered")

# -------------------------
# عنوان
# -------------------------
#<h2 style='text-align: right; direction: rtl;'>
   # ابزار آموزشی جبر مجرد
    #</h2>

#st.markdown(
#    """
#    <h4 style='text-align: right; direction: rtl;'>
#    قدم اول: نمایش اعضای گروه ℤₙ
#    </h4>
#    """,
#    unsafe_allow_html=True
#)

import streamlit as st
with st.expander("معرفی گروه هم نهشتی"):

    st.markdown(
    """
    <div style='background-color:#f4f6f7; padding:18px; border-radius:12px; border-right:6px solid #2c3e50;'>

    <h3 style="text-align:right; direction:rtl; color:#1f2d3d;">
    گام نخست: معرفی گروه هم‌نهشتی ℤ<sub>n</sub> و ساختار آن
    </h3>

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    در قدم نخست، مفهوم هم‌نهشتی اعداد صحیح به پیمانه‌ی یک عدد صحیح مثبت
    <b>n</b> را معرفی می‌کنیم.
    دو عدد صحیح <b>a</b> و <b>b</b> را هم‌نهشت به پیمانه‌ی <b>n</b> می‌نامیم،
    هرگاه اختلاف آن‌ها بر <b>n</b> بخش‌پذیر باشد؛ یعنی:
    </p>

    <p style="text-align:center; font-size:16px; direction:ltr; color:#1f2d3d;">
    a ≡ b (mod n)
    </p>

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    برای مثال، در پیمانه‌ی 5 داریم:
    7 ≡ 2 (mod 5) زیرا 7 − 2 = 5 و بر 5 بخش‌پذیر است.
    </p>

    <hr style="border-color:#ccc;">

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    این رابطه، مجموعه‌ی اعداد صحیح را به دسته‌هایی تقسیم می‌کند که به آن‌ها
    <b>کلاس‌های هم‌نهشتی</b> یا <b>دسته‌های هم‌ارزی</b> گفته می‌شود.
    هر کلاس هم‌نهشتی شامل تمام اعدادی است که نسبت به یکدیگر هم‌نهشت‌اند.
    نوشتن اعداد به‌صورت کلاس به این معناست که مجموعه‌ی اعداد صحیح
    <b>افراز</b> می‌شود؛ یعنی هر عدد صحیح دقیقاً در یکی از این دسته‌ها قرار می‌گیرد.
    </p>

    <p style="text-align:center; font-size:16px; direction:ltr; color:#1f2d3d;">
    [2] = { ... , -8 , -3 , 2 , 7 , 12 , ... }
    </p>

    <hr style="border-color:#ccc;">

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    رابطه‌ی هم‌نهشتی یک <b>رابطه‌ی هم‌ارزی</b> است؛ زیرا سه خاصیت بازتابی،
    تقارنی و تعدی را ارضا می‌کند. مثال: اگر a ≡ b (mod n) و b ≡ c (mod n)
    باشد، آنگاه a ≡ c (mod n) نیز برقرار است.
    </p>

    <hr style="border-color:#ccc;">

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    در گروه هم‌نهشتی ℤ<sub>n</sub>، هر عضو از گروه یک کلاس هم‌نهشتی است و
    عمل دوتایی این گروه، <b>جمع دو عضو به پیمانه n</b> می‌باشد.
    به عبارت دیگر، اگر a و b دو عضو از ℤ<sub>n</sub> باشند، حاصل جمع آنها در گروه
    به صورت زیر تعریف می‌شود:
    </p>

    <p style="text-align:center; font-size:16px; direction:ltr; color:#1f2d3d;">
    a ⊕ b = (a + b) mod n
    </p>

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    برای مثال، در ℤ<sub>8</sub> داریم:
    </p>

    <p style="text-align:center; font-size:16px; direction:ltr; color:#1f2d3d;">
    3 ⊕ 5 = (3 + 5) mod 8 = 8 mod 8 = 0
    </p>

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    بنابراین عمل گروهی در ℤ<sub>8</sub>، جمع به پیمانه 8 است و همواره یک عضو دیگر از گروه را تولید می‌کند.
    این عمل ویژگی‌های گروه (بسته بودن، وجود عنصر واحد، وجود معکوس و خاصیت هم‌ترازی) را ارضا می‌کند.
    </p>
 
 
    <hr style="border-color:#ccc;">
    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    یکی از انواع مهم زیرگروه‌ها در گروه‌های چرخه‌ای، <b>گروه‌های دوری</b> یا <b>چرخه‌ای</b> هستند.
    یک زیرگروه H از ℤ<sub>n</sub> را دوری می‌نامیم اگر بتوان تمام اعضای آن را
    تنها با تکرار عمل دوتایی یک عنصر خاص تولید کرد. 
    این عنصر را <b>مولد زیرگروه</b> می‌نامیم.
    </p>

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    به عبارت دیگر، اگر g یک مولد H باشد، داریم:
    </p>

    <p style="text-align:center; font-size:16px; direction:ltr; color:#1f2d3d;">
    H = ⟨g⟩ = { 0, g, 2g, 3g, …, (k-1)g } mod n
    </p>

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    برای مثال، در ℤ<sub>12</sub>، زیرگروه تولیدشده توسط 4 برابر است با:
    </p>

    <p style="text-align:center; font-size:16px; direction:ltr; color:#1f2d3d;">
    ⟨4⟩ = { 0, 4, 8 }
    </p>

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    در این مثال، عنصر 4 مولد زیرگروه ⟨4⟩ است و با جمع تکراری آن، تمام اعضای زیرگروه به دست می‌آید.
    چنین زیرگروه‌هایی چرخه‌ای هستند و ساختار ساده و قابل فهمی دارند.
    </p>
    
    <hr style="border-color:#ccc;">

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    در گروه‌های دوری متناهی، یک زیرگروه یا حتی کل گروه ممکن است
    دارای <b>چند مولد متفاوت</b> باشد. این مولدها عناصر مختلفی هستند
    که با تکرار عمل دوتایی، یک زیرگروه یا کل گروه را تولید می‌کنند.
    </p>

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    اگر H یک گروه دوری با اندازه k باشد، تمام مولدهای H عبارتند از عناصر
    g که:
    </p>

    <p style="text-align:center; font-size:16px; direction:ltr; color:#1f2d3d;">
    G(H) = { g ∈ H | gcd(order(H), g) = 1 }
    </p>

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    به عبارت ساده، یک عنصر از H مولد زیرگروه است اگر و تنها اگر
    با اندازه زیرگروه نسبت اول باشد.
    </p>

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    برای مثال، در ℤ<sub>8</sub>، کل گروه یک گروه دوری با اندازه 8 است.
    مولدهای آن عناصری هستند که با 8 نسبت اول داشته باشند:
    </p>

    <p style="text-align:center; font-size:16px; direction:ltr; color:#1f2d3d;">
    G(ℤ<sub>8</sub>) = { 1, 3, 5, 7 }
    </p>

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    بنابراین داریم:
    </p>

    <p style="text-align:center; font-size:17px; font-weight:600; direction:ltr; color:#1f2d3d;">
    ⟨1⟩ = ⟨3⟩ = ⟨5⟩ = ⟨7⟩ = ℤ<sub>8</sub>
    </p>

    <p style="text-align:right; direction:rtl; font-size:15px; color:#1f2d3d;">
    این مثال نشان می‌دهد که یک زیرگروه یا گروه دوری ممکن است
    چندین مولد متفاوت داشته باشد و هر کدام با تکرار عمل دوتایی
    تمام اعضای گروه را تولید می‌کنند.
    </p>
    
    </div>
    """,
    unsafe_allow_html=True
)





# -------------------------
# ورودی کاربر
# -------------------------
#n = st.number_input(
#    "پیمانه هم نهشتی را وارد",
#    min_value=1,
#    step=1
#)




import streamlit as st
from math import gcd
from functools import reduce
import operator

st.set_page_config(page_title="داشبورد ℤₙ", layout="centered")




tab1, tab2, tab3, tab4, tab5 , tab6 , tab7  = st.tabs([
    "ℤₙ",
    "مولدهای ℤₙ",
    "زیرگروه‌ها",
    "مولدهای زیرگروه‌ها",
    "تجزیه دکارتی (≅)",
    "تجزیه به عوامل اول",
    "Z_n همرده های چپ",
   # "همرده های تجزیه دکارتی به عوامل اول"
])

# -------------------------
# نمایش Z_n
# -------------------------
import streamlit as st

# -------------------------
# تنظیمات صفحه
# -------------------------
st.set_page_config(page_title="مجموعه ℤₙ زیبا", layout="centered")

# -------------------------
# ورودی کاربر
# -------------------------
with tab1:
    #n = st.number_input("", min_value=1, value=124, step=1)

    st.markdown(
        """
        <p style="text-align:center; direction:rtl; font-size:18px; font-weight:600;">
        پیمانهٔ هم‌نهشتی مورد نظر خود را وارد کنید
        </p>
        """,
         unsafe_allow_html=True
    )

    n = st.number_input("", min_value=1, value=64, step=1 , key='with_1')


    if n > 0:
        Zn_elements = list(range(n))
    
    # ساخت رشته اعداد با رنگ بندی گرادیانت
    colored_elements = []
    for i, x in enumerate(Zn_elements):
        # انتخاب رنگ بر اساس جایگاه عنصر (گرادیانت آبی)
        color_value = 255 - int(200 * i / (n-1))  # 55 تا 255
        color = f"rgb({color_value}, {100}, 255)"
        colored_elements.append(f'<span style="color:{color};">{x}</span>')

    Zn_string = ", ".join(colored_elements)
    
    # نمایش مجموعه به صورت رسمی
    st.markdown(
        f"""
        <div style="
            text-align:center;
            font-size:20px;
            font-weight:700;
            background: linear-gradient(to right, #0f2027, #203a43, #2c5364);
            padding:15px;
            border-radius:12px;
            overflow-x:auto;
            white-space:nowrap;
            color:white;
        ">
        ℤ<sub>{n}</sub> = &#123; {Zn_string} &#125;
        </div>
        """,
        unsafe_allow_html=True
    )

    # توضیح آموزشی
    st.markdown(
        f"""
        <p style="
            text-align:center;
            font-size:16px;
            color:#ffffff;
            font-weight:500;
            margin-top:15px;
        ">
        هر عنصر نماینده یک کلاس هم‌نهشتی است و عمل گروهی جمع به پیمانه‌ی {n} می‌باشد.
        </p>
        """,
        unsafe_allow_html=True
    )




## قسمت نخست پروژه در بالا بود




# -------------------------
# محاسبه مولدهای Z_n
# -------------------------

from math import gcd
import streamlit as st

# -------------------------
# محاسبه مولدهای Z_n
# -------------------------

def generators_Zn(n):
    return [g for g in range(1, n) if gcd(g, n) == 1]

with tab2:
    if n > 1:
        gens = generators_Zn(n)

    # عنوان بخش اصلاح‌شده
    st.markdown(
        f"""
        <div style="
            text-align:center;
            font-size:20px;
            font-weight:600;
            color:#ffffff;
            margin-top:20px;
        ">
        ℤ<sub>{n}</sub> = مولدهای گروه هم‌نهشتی
        </div>
        """,
        unsafe_allow_html=True
    )

    # توضیح مختصر درباره مولد
    st.markdown(
        f"""
        <p style="
            text-align:right;
            direction:rtl;
            font-size:15px;
            color:#e0e0e0;
            margin-top:10px;
        ">
        عنصری از گروه ℤ<sub>{n}</sub> «مولد» است اگر با تکرار عمل جمع پیمانه‌ای
        بتوان تمام عناصر گروه را تولید کرد. در این صورت، ℤ<sub>{n}</sub> یک گروه دوری است.
        </p>
        """,
        unsafe_allow_html=True
    )

    if gens:
        # ساخت رشته رنگی ملایم برای مولدها
        colored_gens = []
        for i, g in enumerate(gens):
            # رنگ ملایم آبی به سبز
            r = 50
            g_col = int(120 + 100 * i / (len(gens)-1)) if len(gens) > 1 else 120
            b = 200
            color = f"rgb({r},{g_col},{b})"
            colored_gens.append(f"&lt;<span style='color:{color};'>{g}</span>&gt;")

        # بین مولدها علامت مساوی
        gens_string = " = ".join(colored_gens)

        # نمایش وسط‌چین مولدها با پس‌زمینه ملایم
        st.markdown(
            f"""
            <div style="
                text-align:center;
                direction:ltr;
                font-size:20px;
                font-weight:600;
                margin-top:15px;
                background:#1f1f2e;
                padding:10px 8px;
                border-radius:10px;
                overflow-x:auto;
                white-space:nowrap;
            ">
            ℤ<sub>{n}</sub> = {gens_string}
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"""
            <p style="
                text-align:center;
                direction:rtl;
                font-size:16px;
                font-weight:500;
                color:#ff6b6b;
                margin-top:10px;
            ">
            گروه ℤ<sub>{n}</sub> فاقد مولد است.
            </p>
            """,
            unsafe_allow_html=True
        )



# در قسمت بالا مولد های متفاوت Z_n را بررسی کردیم


# -------------------------
# پیدا کردن زیرگروه‌های Z_n
# -------------------------
with tab3:
    def divisors(n):
        """لیست مقسوم‌علیه‌های n"""
        return [d for d in range(1, n+1) if n % d == 0]

    def subgroup_Zn(n, d):
        """زیرگروه تولیدشده توسط d"""
        return sorted([(k*d) % n for k in range(n // gcd(n, d))])

    if n > 1:

    # سرتیتر
        st.markdown(
        f"""
        <h4 style="
            text-align:center;
            direction:rtl;
            margin-top:25px;
            font-size:22px;
            font-weight:600;
        ">
        زیرگروه‌های گروه هم‌نهشتی ℤ<sub>{n}</sub>
        </h4>
        """,
        unsafe_allow_html=True
    )

    # توضیح مختصر
    st.markdown(
        f"""
        <p style="
            text-align:right;
            direction:rtl;
            font-size:15px;
            margin-top:10px;
        ">
        هر زیرگروه از ℤ<sub>{n}</sub> یک گروه چرخه‌ای است که توسط یک عنصر
        مشخص تولید می‌شود. زیرگروه‌ها همراه با مولدهای متناظرشان به شکل گرافیکی نمایش داده شده‌اند.
        </p>
        """,
        unsafe_allow_html=True
    )

    divs = divisors(n)
    subgroups = []
    for d in divs:
        H = sorted(subgroup_Zn(n, d))
        if H:
            subgroups.append((d, H))

    # گروه‌بندی زیرگروه‌های یکسان
    grouped = {}
    for d, H in subgroups:
        key = tuple(H)
        if key in grouped:
            grouped[key].append(d)
        else:
            grouped[key] = [d]

    # نمایش گرافیکی زیرگروه‌ها
    for members, gens in grouped.items():
        gens_string = " = ".join([f"&lt;{g}&gt;" for g in gens])
        H_string = "{ " + ", ".join(map(str, members)) + " }"

        st.markdown(
            f"""
            <div style="
                text-align:center;
                direction:ltr;
                font-size:18px;
                font-weight:500;
                background: linear-gradient(90deg, #3a6073, #16222a);
                color: #f0f0f0;
                padding:12px 15px;
                margin-top:10px;
                margin-bottom:10px;
                border-radius:12px;
                box-shadow: 2px 2px 8px rgba(0,0,0,0.3);
                overflow-x:auto;
                white-space:nowrap;
            ">
            {gens_string} = {H_string}
            </div>
            """,
            unsafe_allow_html=True
        )







from math import gcd
import streamlit as st

# -------------------------
# محاسبه زیرگروه‌ها و مولدهای متفاوت
# -------------------------
with tab4:
    def divisors(n):
        return [d for d in range(1, n+1) if n % d == 0]

    def subgroup_Zn(n, d):
        return [(k*d) % n for k in range(n // d)]

    def generators_of_subgroup(n, H):
        """یافتن تمام مولدهای H در ℤₙ"""
        gens = []
        for g in range(1, n):
            generated = sorted([(k*g) % n for k in range(n // gcd(g, n))])
            if sorted(H) == generated:
                gens.append(g)
        return gens



    if n > 1:

    # تذکر (راست‌چین)
        st.markdown(
        f"""
        <p style="
            text-align:right;
            direction:rtl;
            font-size:15px;
            margin-top:10px;
        ">
        <b>تذکر:</b> برخی از زیرگروه‌های ℤ<sub>{n}</sub> دارای بیش از یک مولد هستند؛
        به‌ویژه خود گروه ℤ<sub>{n}</sub> که ممکن است توسط چندین عنصر مختلف تولید شود.
        </p>
        """,
        unsafe_allow_html=True
    )

    divs = divisors(n)
    subgroups = []
    for d in divs:
        H = sorted(subgroup_Zn(n, d))
        if H not in subgroups and H != []:
            subgroups.append(H)

    # نمایش گرافیکی زیرگروه‌ها با مولدهای متفاوت
    for H in subgroups:
        gens = generators_of_subgroup(n, H)
        if gens:
            gens_string = " = ".join([f"&lt;{g}&gt;" for g in gens])
            H_string = "{ " + ", ".join(map(str, H)) + " }"

            st.markdown(
                f"""
                <div style="
                    text-align:center;
                    direction:ltr;
                    font-size:18px;
                    font-weight:500;
                    background: linear-gradient(90deg, #00c6ff, #0072ff);
                    color: #ffffff;
                    padding:12px 15px;
                    margin-top:10px;
                    margin-bottom:10px;
                    border-radius:12px;
                    box-shadow: 2px 2px 12px rgba(0,0,0,0.25);
                    overflow-x:auto;
                    white-space:nowrap;
                    transition: transform 0.2s;
                ">
                {gens_string} = {H_string}
                </div>
                """,
                unsafe_allow_html=True
            )






from itertools import combinations, product
from math import gcd
from functools import reduce
import operator

# -------------------------
# تابع کمکی: پیدا کردن تمام تقسیم‌بندی‌های n به ضرب اعداد نسبتاً اول
# -------------------------
def relatively_prime_combinations(n):
    """تمام تجزیه‌های n به ضرب اعداد >1 که دو به دو نسبت به هم اول باشند"""
    divisors = [d for d in range(2, n+1) if n % d == 0]
    results = []

    def backtrack(start, current, product_current):
        if product_current == n:
            results.append(current)
            return

        for i in range(start, len(divisors)):
            d = divisors[i]
            if product_current * d > n:
                continue
            if n % (product_current * d) != 0:
                continue
            if all(gcd(d, x) == 1 for x in current):
                backtrack(i + 1, current + [d], product_current * d)

    backtrack(0, [], 1)
    return results



# -------------------------
# نمایش ضرب‌های دکارتی یکریخت
# -------------------------
# -------------------------
# نمایش گرافیکی ضرب‌های دکارتی یکریخت با ℤₙ
# -------------------------

# -------------------------
# نمایش گرافیکی ضرب‌های دکارتی یکریخت با ℤₙ
# -------------------------

with tab5:
    st.markdown(
    """
    <style>
    @keyframes fadeSlideUp {
        from {
            opacity: 0;
            transform: translateY(15px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    .iso-box {
        animation: fadeSlideUp 0.6s ease-out forwards;
    }
    </style>
    """,
    unsafe_allow_html=True
    )
    if n > 1:

        st.markdown(
        f"""
        <div style="
            text-align:right;
            direction:rtl;
            font-size:18px;
            font-weight:700;
            margin-top:25px;
            color:#eaeaea;
        ">
        تجزیه‌های دکارتی یکریخت با ℤ<sub>{n}</sub>
        </div>
        """,
        unsafe_allow_html=True
    )

    combos = [c for c in relatively_prime_combinations(n) if len(c) > 1]


    if combos:
        for i, combo in enumerate(combos):
            combo_string = " × ".join([f"ℤ<sub>{m}</sub>" for m in combo])
          

            st.markdown(
                f"""
                <div class="iso-box" style="
                    margin-top:10px;
                    padding:10px 14px;
                    background-color:#1f2933;
                    border:1px solid #374151;
                    border-radius:8px;
                    box-shadow:0 2px 6px rgba(0,0,0,0.35);
                    direction:ltr;
                    text-align:center;
                    font-size:18px;
                    font-weight:600;
                    color:#f5f5f5;
                    white-space:nowrap;
                    overflow-x:auto;
                    animation-delay:{i * 0.15}s;
                ">
                ℤ<sub>{n}</sub> &nbsp;≅&nbsp; {combo_string}
                </div>
                """,
                unsafe_allow_html=True
            )

    else:
        
        st.markdown(
            f"""
            <div style="
                margin-top:12px;
                text-align:right;
                direction:rtl;
                font-size:16px;
                color:#ffb4b4;
            ">
            ℤ<sub>{n}</sub> دارای تجزیه‌ی دکارتی غیر بدیهی با عوامل نسبتاً اول نیست.
            </div>
          
             """,
            unsafe_allow_html=True
        )



                


























import streamlit as st
from math import gcd
from functools import reduce
import operator
from itertools import product

st.set_page_config(page_title="زیرگروه‌های ضرب دکارتی ℤₙ", layout="centered")

# -------------------------
# تجزیه به عوامل اول
# -------------------------

with tab6:
    

    import streamlit as st
    from math import gcd
    from functools import reduce
    import operator
    from itertools import product

    st.set_page_config(page_title="زیرگروه‌های ضرب دکارتی ℤₙ", layout="centered")

# -------------------------
# تجزیه به عوامل اول
# -------------------------

    def prime_factors(n):
        i = 2
        factors = []
        while i * i <= n:
            while n % i == 0:
                factors.append(i)
                n //= i
            i += 1
        if n > 1:
            factors.append(n)
        return factors

    # -------------------------
    # پیدا کردن زیرگروه‌های ℤ_m 
    # -------------------------
    def subgroups_Zn(m):
        divs = [d for d in range(1, m+1) if m % d == 0]
        subgroups = []
        for d in divs:
            H = sorted([(k*d) % m for k in range(m // gcd(m, d))])
            if H not in subgroups and H != []:
                subgroups.append(H)
        return subgroups

    # -------------------------
    # ورودی کاربر
    # -------------------------
    n = st.number_input("عدد n را وارد کنید:", min_value=2, step=1, value=12 , key='with_2')

    if n > 1:
        factors = prime_factors(n)
    
    # نمایش ضرب دکارتی ℤₙ
        combo_string = " × ".join([f"ℤ<sub>{f}</sub>" for f in factors])
        st.markdown(
            f"""
            <div style="
            text-align:center;
            font-size:20px;
            font-weight:600;
            margin-top:15px;
            padding:10px 15px;
            background-color:#1f2933;
            color:#f9fafb;
            border-radius:10px;
            overflow-x:auto;
            white-space:nowrap;
            ">
            {combo_string}
            </div>
            """,
            unsafe_allow_html=True
        )
    
    # پیدا کردن همه زیرگروه‌های ضرب دکارتی
    subgroups_per_factor = [subgroups_Zn(f) for f in factors]

    # ضرب دکارتی همه زیرگروه‌ها
    all_subgroups = list(product(*subgroups_per_factor))

    st.markdown(
        "<h4 style='text-align:right; direction:rtl; margin-top:20px;'>زیرگروه‌های ضرب دکارتی ℤₙ و گروه‌های یکریخت</h4>",
        unsafe_allow_html=True
    )

    for sg in all_subgroups:
    # هر زیرگروه را به صورت اعضای ضرب دکارتی نمایش دهیم
        elements = list(product(*sg))
        elements_str = ", ".join([str(e) for e in elements])
    
    # محاسبه اندازه هر عامل زیرگروه و نمایش گروه یکریخت
        iso_groups = [len(s) for s in sg]
        iso_groups_str_full = " × ".join([f"ℤ<sub>{size}</sub>" for size in iso_groups])
    
    # حذف Z_1 از ضرب دکارتی برای نمایش ساده‌تر
        iso_groups_filtered = [size for size in iso_groups if size != 1]
        if iso_groups_filtered:
            iso_groups_str_filtered = " × ".join([f"ℤ<sub>{size}</sub>" for size in iso_groups_filtered])
        else:
            iso_groups_str_filtered = "ℤ<sub>1</sub>"  # اگر همه Z1 بودند
    
        st.markdown(
            f"""
        <div style="
            text-align:center;
            direction:ltr;
            font-size:16px;
            padding:8px 12px;
            margin-top:6px;
            margin-bottom:6px;
            background: linear-gradient(90deg, #3a6073, #16222a);
            color:#ffffff;
            border-radius:8px;
            overflow-x:auto;
            white-space:nowrap;
            ">
            &#123; {elements_str} &#125; &nbsp; ≅ &nbsp; {iso_groups_str_full} &nbsp; ≅ &nbsp; {iso_groups_str_filtered}
            </div>
            """,
            unsafe_allow_html=True
        )













































#########################################
#           tab7
#########################################



with tab7:
    import streamlit as st

    st.markdown("<h3 style='text-align:right; direction:rtl;'>زیرگروه‌ها و همرده‌های ℤₙ</h3>", unsafe_allow_html=True)

    # -------------------------
    # توابع
    # -------------------------
    def subgroups_Zn(n):
        divs = [d for d in range(1, n+1) if n % d == 0]
        subgroups = []
        for d in divs:
            H = [(k*d) % n for k in range(n//d)]
            subgroups.append(H)
        return subgroups

    def left_cosets(H, n):
        """همرده‌های چپ H در ℤₙ"""
        cosets = []
        for b in range(n):
            coset = sorted([(b + h) % n for h in H])
            if coset not in cosets:
                cosets.append(coset)
        return cosets

    def generator(H):
        """مولد کوچک‌ترین عدد مثبت غیر صفر"""
        for h in H:
            if h != 0:
                return h
        return 0

    # -------------------------
    n = st.number_input("عدد n را وارد کنید:", min_value=1, step=1, key='tab7_n')

    if n > 1:
        subgroups = subgroups_Zn(n)

        for H in subgroups:
            gen = generator(H)
            cosets = left_cosets(H, n)

            # نمونه همرده (b=0)
            sample_coset = [(0 + h) % n for h in H]

            # نمایش تمام همرده‌ها به صورت { ... }
            cosets_str = ", ".join(["{" + ", ".join(map(str,c)) + "}" for c in cosets])

            st.markdown(
               
             f"""
              <div style="
              text-align:center;
              direction:rtl;  /* فارسی راست به چپ */
              font-size:16px;
              padding:16px 20px;
              margin-top:12px;
              margin-bottom:12px;
              background: linear-gradient(135deg, #667eea, #764ba2);
              color:#ffffff;
              border-radius:16px;
              box-shadow: 3px 3px 15px rgba(0,0,0,0.35);
              overflow-x:auto;
              white-space:nowrap;
              ">
              <b>زیرگروه :</b> &#123; {', '.join(map(str,H))} &#125;<br>
              <b>مولد:</b> &lt;{gen}&gt;<br>
              <b>نمونه همرده (b=0):</b> &#123; {', '.join(map(str,sample_coset))} &#125;<br>
              <b>تمام همرده‌ها:</b> {" , ".join([ "&#123;" + ", ".join(map(str,c)) + "&#125;" for c in cosets ])}
              </div>
               """,
            unsafe_allow_html=True
            )










##############################################
#                   tab8
##############################################

