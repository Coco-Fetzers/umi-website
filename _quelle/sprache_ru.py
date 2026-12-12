"""
Russische Fassung der Website (ab 12.12.2026). Texte: _quelle/uebersetzung_ru.txt.
Gemeinsamer Rahmen: sprache_basis.py. HWG: nur freigegebene deutsche Aussagen übersetzen.
Ansprache: Вы.
"""
import sprache_basis as B

TITEL = {
    "": ("UMI Stuttgart · Экологическая медицина и центр INUSpheresis®",
         "Частная практика в Штутгарте-Файхингене: тщательная диагностика, экологическая медицина, INUSpheresis® и аферез H.E.L.P., longevity под врачебным контролем."),
    "inuspherese-zentrum-stuttgart": ("Центр INUSpheresis® Штутгарт: фильтрация плазмы крови (аферез) · UMI",
         "INUSpheresis® в Штутгарте: плазма крови фильтруется вне организма и возвращается обратно. Единственный центр INUSpheresis® в регионе Штутгарта. Ход процедуры, команда и цены."),
    "medizin/help-apherese": ("Аферез H.E.L.P. в Штутгарте · UMI Медицина",
         "Аферез H.E.L.P. в UMI Stuttgart: применение вне зарегистрированных показаний только после врачебной оценки. Принцип, ход процедуры и ориентировочные расходы."),
    "longevity": ("Longevity в Штутгарте под врачебным контролем · UMI Longevity",
         "UMI Longevity в Штутгарте: измерить, понять, действовать. Медицинские чек-апы, лабораторные профили, инфузии и пакеты, без обещаний."),
    "longevity/check": ("Longevity Compass: чек-ап долголетия в Штутгарте · UMI Longevity",
         "Longevity Compass в UMI Stuttgart: медицинский чек-ап долголетия с лабораторным профилем, измерениями и личным планом."),
    "internistische-sprechstunde": ("Терапия и чек-апы в Штутгарте · UMI Медицина",
         "Тщательное терапевтическое обследование в Штутгарте-Файхингене: анализы, ЭКГ в покое и УЗИ брюшной полости. Чек-апы UMI Compass Start, Plus и Vital."),
    "gutscheine": ("Подарочные сертификаты на здоровье, Штутгарт · UMI",
         "Подарочные сертификаты UMI Stuttgart от 50 €, действуют на все услуги в течение трёх лет. Отправляются в формате PDF по электронной почте."),
    "terminvereinbarung": ("Запись и контакты · UMI Stuttgart",
         "Запишитесь в UMI Stuttgart онлайн через Doctolib, по телефону или по электронной почте."),
    "ihr-besuch": ("Ваш визит: как добраться и что Вас ждёт · UMI Stuttgart",
         "Как найти UMI Stuttgart в Штутгарте-Файхингене и что ожидает Вас на первом приёме."),
    "impressum": ("Выходные данные · UMI Stuttgart", "Выходные данные (Impressum) UMI Stuttgart GmbH."),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("Политика конфиденциальности · UMI Stuttgart",
         "Политика конфиденциальности UMI Stuttgart GmbH (перевод на русский язык)."),
}

UI = dict(
    skip="Перейти к содержанию", sprache="Язык", home="Главная", preview="Предпросмотр нового сайта · не опубликован",
    brand_aria="UMI Stuttgart, главная страница", medicine="Медицина", medicine_lang="Медицина", menu="Меню",
    menu_aria="Главное меню", nav_inus="INUSpheresis®", nav_help="Аферез H.E.L.P.", nav_longevity="Longevity",
    nav_checkups="Чек-апы", nav_vouchers="Сертификаты", your_visit="Ваш визит", contact="Запись и контакты",
    book="Записаться", call="Позвонить", phone="Телефон", email="E-mail",
    institut="UMI Stuttgart – Институт экологической медицины", land="Германия",
    internal="Терапия и чек-апы", overview="Обзор", practice="Практика", reviews="Отзывы в Google",
    hours_label="Часы работы", hours="Понедельник–пятница, 8:30–16:30", legal="Выходные данные",
    privacy="Конфиденциальность", cookie="Настройки cookie", voucher_terms="Условия сертификатов",
    cancel="Отказ от договора", kompass="Longevity Compass",
)

B.einrichten(
    globals(), lang="ru", name="Русский", kurz="RU", locale="ru_RU", ui=UI, titel=TITEL, geld=B.geld_leer,
    hinweis="Это перевод нашего немецкого сайта. Переписка с персоналом практики ведётся на немецком или английском "
            "языке. Онлайн-запись через Doctolib, формы и счета — на немецком языке. Пишите нам: {mail}.",
)
