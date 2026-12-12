"""
Arabische Fassung der Website (ab 12.12.2026), von rechts nach links. Texte: _quelle/uebersetzung_ar.txt.
Gemeinsamer Rahmen: sprache_basis.py. HWG: nur freigegebene deutsche Aussagen übersetzen.
Ansprache: höfliche Mehrzahl (أنتم), geschlechtsneutral. Ziffern: westlich (0–9), wie im deutschen Original.
"""
import sprache_basis as B

TITEL = {
    "": ("UMI Stuttgart · الطب البيئي ومركز INUSpheresis®",
         "عيادة خاصة في شتوتغارت-فايهنغن: تشخيص شامل، طب بيئي، INUSpheresis® وفصادة H.E.L.P.، وطول العمر الصحي بإشراف طبي."),
    "inuspherese-zentrum-stuttgart": ("مركز INUSpheresis® في شتوتغارت: ترشيح بلازما الدم (الفصادة) · UMI",
         "INUSpheresis® في شتوتغارت: تُرشَّح بلازما الدم خارج الجسم ثم تُعاد إليه. المزوّد الوحيد لـ INUSpheresis® في منطقة شتوتغارت. سير العلاج والفريق والأسعار."),
    "medizin/help-apherese": ("فصادة H.E.L.P. في شتوتغارت · UMI الطب",
         "فصادة H.E.L.P. في UMI Stuttgart: استخدام خارج دواعي الاستعمال المعتمدة فقط بعد تقييم طبي. طريقة العمل وسير العلاج والتكاليف المتوقعة."),
    "longevity": ("طول العمر الصحي في شتوتغارت بإشراف طبي · UMI Longevity",
         "UMI Longevity في شتوتغارت: القياس والفهم والتصرف. فحوصات طبية وملفات مخبرية وتسريبات وريدية وباقات، دون وعود."),
    "longevity/check": ("Longevity Compass: فحص طول العمر في شتوتغارت · UMI Longevity",
         "Longevity Compass في UMI Stuttgart: فحص طبي لطول العمر الصحي مع ملف مخبري وقياسات وخطة شخصية."),
    "internistische-sprechstunde": ("الطب الباطني والفحوصات الشاملة في شتوتغارت · UMI الطب",
         "فحص باطني شامل في شتوتغارت-فايهنغن مع تحاليل مخبرية وتخطيط قلب أثناء الراحة وتصوير بالموجات فوق الصوتية للبطن. فحوصات UMI Compass Start وPlus وVital."),
    "gutscheine": ("قسائم هدايا صحية في شتوتغارت · UMI",
         "قسائم هدايا من UMI Stuttgart ابتداءً من 50 €، صالحة لجميع الخدمات لمدة ثلاث سنوات. تُرسل بصيغة PDF عبر البريد الإلكتروني."),
    "terminvereinbarung": ("المواعيد والتواصل · UMI Stuttgart",
         "احجزوا موعدًا في UMI Stuttgart عبر الإنترنت من خلال Doctolib أو بالهاتف أو بالبريد الإلكتروني."),
    "ihr-besuch": ("زيارتكم: الوصول وسير الموعد · UMI Stuttgart",
         "كيف تصلون إلى UMI Stuttgart في شتوتغارت-فايهنغن وما الذي ينتظركم في موعدكم الأول."),
    "impressum": ("البيانات القانونية · UMI Stuttgart", "البيانات القانونية (Impressum) لشركة UMI Stuttgart GmbH."),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("سياسة الخصوصية · UMI Stuttgart",
         "سياسة الخصوصية لشركة UMI Stuttgart GmbH (ترجمة عربية)."),
}

UI = dict(
    skip="الانتقال إلى المحتوى", sprache="اللغة", home="الرئيسية", preview="معاينة الموقع الجديد · غير منشور",
    brand_aria="UMI Stuttgart، الصفحة الرئيسية", medicine="الطب", medicine_lang="الطب", menu="القائمة",
    menu_aria="القائمة الرئيسية", nav_inus="INUSpheresis®", nav_help="فصادة H.E.L.P.", nav_longevity="طول العمر",
    nav_checkups="الفحوصات الشاملة", nav_vouchers="قسائم الهدايا", your_visit="زيارتكم",
    contact="المواعيد والتواصل", book="حجز موعد", call="اتصال", phone="الهاتف", email="البريد الإلكتروني",
    institut="UMI Stuttgart – معهد الطب البيئي", land="ألمانيا", internal="الطب الباطني والفحوصات الشاملة",
    overview="نظرة عامة", practice="العيادة", reviews="التقييمات على Google", hours_label="ساعات العمل",
    hours="من الاثنين إلى الجمعة، 8:30 – 16:30", legal="البيانات القانونية", privacy="الخصوصية",
    cookie="إعدادات ملفات تعريف الارتباط", voucher_terms="شروط القسائم", cancel="إلغاء عقد", kompass="Longevity Compass",
)

B.einrichten(
    globals(), lang="ar", name="العربية", kurz="AR", locale="ar_AR", ui=UI, titel=TITEL, geld=B.geld_punkt,
    richtung="rtl",
    hinweis="هذه ترجمة لموقعنا باللغة الألمانية. تتم المراسلة مع طاقم العيادة باللغة الألمانية أو الإنجليزية. "
            "الحجز عبر الإنترنت من خلال Doctolib والاستمارات والفواتير باللغة الألمانية. راسلونا على {mail}.",
)
