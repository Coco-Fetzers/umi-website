"""
Chinesische Fassung (vereinfachte Schriftzeichen) der Website (ab 12.12.2026). Texte: _quelle/uebersetzung_zh.txt.
Gemeinsamer Rahmen: sprache_basis.py. HWG: nur freigegebene deutsche Aussagen übersetzen.
Ansprache: 您. Schrift: Systemschriften (PingFang, Microsoft YaHei, Noto Sans CJK), keine eigene Webschrift.
"""
import sprache_basis as B

TITEL = {
    "": ("UMI Stuttgart · 环境医学与 INUSpheresis® 中心",
         "位于斯图加特-法伊欣根的私人诊所：全面诊断、环境医学、INUSpheresis® 与 H.E.L.P. 血液分离、医生指导下的长寿健康。"),
    "inuspherese-zentrum-stuttgart": ("斯图加特 INUSpheresis® 中心：德国血液净化（血浆过滤）· UMI",
         "斯图加特的 INUSpheresis®（双重滤过血浆净化，DFPP）：在体外过滤您的血浆后再回输。斯图加特地区唯一的 INUSpheresis® 提供方。流程、团队与价格。"),
    "medizin/help-apherese": ("斯图加特 H.E.L.P. 血脂分离（血液净化）· UMI 医学",
         "UMI Stuttgart 的 H.E.L.P. 血液分离（HELP 血液分离）：仅在医生评估后作超适应症使用。原理、流程与预计费用。"),
    "longevity": ("斯图加特医生指导下的长寿健康 · UMI Longevity",
         "斯图加特 UMI Longevity：测量、了解、行动。医学检查、实验室套餐、输液与套餐，不作承诺。"),
    "longevity/check": ("Longevity Compass：斯图加特Longevity 检查 · UMI Longevity",
         "UMI Stuttgart 的 Longevity Compass：包含实验室指标、测量与个人计划的长寿医学检查。"),
    "internistische-sprechstunde": ("斯图加特内科与健康检查 · UMI 医学",
         "斯图加特-法伊欣根的全面内科检查，包括化验、静息心电图和上腹部超声。UMI Compass Start、Plus 与 Vital 检查（Vital 含 Lp(a) 和 Omega-3 指数）。"),
    "gutscheine": ("斯图加特健康礼券 · UMI",
         "UMI Stuttgart 礼券 50 € 起，适用于所有服务，有效期三年。以 PDF 形式通过电子邮件发送。"),
    "terminvereinbarung": ("预约与联系 · UMI Stuttgart",
         "通过 Doctolib 在线、电话或电子邮件预约 UMI Stuttgart。"),
    "ihr-besuch": ("您的来访：交通与流程 · UMI Stuttgart",
         "如何前往斯图加特-法伊欣根的 UMI Stuttgart，以及首次就诊时的流程。"),
    "impressum": ("法律声明 · UMI Stuttgart", "UMI Stuttgart GmbH 法律声明（Impressum）。"),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("隐私政策 · UMI Stuttgart",
         "UMI Stuttgart GmbH 隐私政策（中文译本）。"),
    "medizin": ("斯图加特环境医学与整体医学 · UMI 医学",
        "斯图加特-法伊欣根的 UMI 医学：寻找长期不适的原因。重点领域、血液分离、诊断、热疗。可在线预约首诊。"),
    "medizin/regenerationskuren": ("Regeneration Programmes：热疗、静脉氧疗、彩色激光 · UMI",
        "斯图加特的 Regeneration Programmes：全身热疗、静脉氧疗和彩色激光，按固定流程和预计价格作为疗程进行。"),
    "medizin/kinder": ("斯图加特儿童自然疗法 · UMI 医学",
        "在 UMI 斯图加特-法伊欣根，由 Heilpraktikerin Aurelia Bürgler 以自然疗法陪伴儿童：充足的交谈时间、顺势疗法、巴赫花疗法、肠道重建、想象之旅。"),
    "umweltmedizin": ("斯图加特环境医学：重金属与有害物质检测 · UMI",
        "斯图加特-法伊欣根的重金属检测：环境医学病史，检测血液或尿液中的重金属、农药和 PFAS，UMI Focus Environment 套餐，解读与方案。"),
    "labordiagnostik": ("斯图加特私人实验室诊断 · UMI 医学",
        "UMI Stuttgart 的实验室诊断，约 500 项指标：免疫状态、炎症、细胞能量、Lp(a)、Omega-3 指数、微量营养素、重金属、自主神经系统分析。首诊后由医生选择。"),
    "kosten": ("血液净化费用、GOÄ 与报销 · UMI Stuttgart",
        "血液净化、热疗和 Longevity Compass 需要多少费用？按 GOÄ（德国官方医疗服务收费标准） 的预计费用，可按需提供费用估算，协助报销申请。"),
    "studien": ("血液分离研究显示了什么 · UMI Stuttgart",
        "关于 INUSpheresis® 及相关血液分离方法的研究，按测量指标整理：PFAS、微塑料、炎症指标、血脂、Lp(a)。并注明每项研究的局限。"),
    "longevity/preise": ("价格 · UMI Longevity Stuttgart",
        "UMI Longevity 全部价格一览：Longevity Compass、NAD+、输液、疗程和 INUSpheresis®。按 GOÄ（德国官方医疗服务收费标准） 的预计费用。"),
    "darmgesundheit": ("斯图加特肠道健康与微生物组 · UMI 医学",
        "UMI Stuttgart 的肠道与消化：微生物组分析、食物不耐受检测、按方案进行肠道重建。可在线预约首诊。"),
    "longevity/infusionen": ("斯图加特输液：Infusion Menu · UMI",
        "UMI Stuttgart 的 Infusion Menu：从 Winter 到 NAD+ 共 17 种输液，含简短医生咨询，无需事先填表。约 55 欧元起。"),
    "ganzkoerperhyperthermie": ("斯图加特全身热疗 · UMI",
        "斯图加特-法伊欣根的热疗：采用 wIRA 的中度全身热疗，最高 40.5 °C，由医生监护。流程、禁忌症和每次费用。"),
    "gutscheinbedingungen": ("礼券条款 · UMI Stuttgart",
        "UMI Stuttgart 礼券条款：有效期、兑换、余额、可转让性（参考译文）。"),
    "longevity/pflanzenwissen": ("Herbal Medicine：斯图加特药用植物咨询 · UMI Longevity",
        "了解药用植物，安全使用，亲手制备：由我们的植物疗法顾问 Evelyn Gentsch 提供咨询，也涵盖更年期。UMI Stuttgart。"),
    "longevity/nad-infusion": ("斯图加特 NAD+ 输液 · UMI Longevity",
        "斯图加特的 NAD+ 输液（250 毫克）和 NAD+ 疗程，含医生咨询并在监护下进行。流程、时长和预计费用约 349 欧元。"),
    "sub-health-syndrom": ("总是疲倦？在斯图加特检查疲惫原因 · UMI",
        "疲惫与精力：总是疲倦而指标正常时寻找原因。在 UMI Stuttgart 进行首诊或 Stress Reset。"),
    "energie-check": ("Energy Compass：总是疲倦？ · UMI Stuttgart",
        "UMI Stuttgart 的 Energy Compass：通过神经压力、细胞能量、微量营养素、Omega-3 指数、自主神经系统分析和治疗方案检查疲惫原因。可在线预约。"),
    "ueber-uns/namrata-kafle": ('Namrata Kafle – 医生，医疗主管 | UMI Stuttgart',
        'Namrata Kafle 负责 UMI Stuttgart（瓦伊因根）的医疗工作：内科、健康检查、环境医学以及血液净化的医疗监护。职业经历与工作重点。'),
    "ueber-uns": ("团队 · UMI Stuttgart",
        "认识 UMI Stuttgart 团队：医生、Heilpraktikerin 以及拥有透析和血液分离经验的注册护士。"),
    "long-covid-sprechstunde": ("感染后的不适 · UMI 医学 斯图加特",
        "感染或接种疫苗后的长期不适：在斯图加特-法伊欣根进行全面检查与陪伴。远道而来者可通过视频进行初步咨询。"),
    "longevity/supplement-analyse": ("斯图加特微量营养素分析 · UMI Longevity",
        "UMI Stuttgart 的 Nutrient Compass（Supplement Analysis）：检测微量营养素状况和 Omega-3 指数，检查您的补充剂，并获得书面方案。"),
    "longevity/regenerationskuren": ("Regeneration Programmes · UMI Longevity Stuttgart",
        "在斯图加特 UMI Longevity，以固定预约的疗程进行全身热疗、静脉氧疗或彩色激光。需先进行医生初步咨询。"),
    "ganzheitliche-sprechstunde": ("斯图加特整体医学 · UMI 医学",
        "斯图加特-法伊欣根的整体医学：详细的首诊，常规医学与自然疗法相结合。UMI Stuttgart 私人诊所。"),
    "karriere-stellenangebote-jobs": ("职业机会与招聘 · UMI Stuttgart",
        "在 UMI Stuttgart 工作：血液分离专业护理人员、医生、代班。小团队、规律工作时间、斯图加特-法伊欣根。"),
    "widerruf": ("撤销合同 · UMI Stuttgart",
        "撤销在 UMI Stuttgart 在线购买的礼券：含收件确认的表格，14 天内无需说明理由。"),
    "einloesen": ("兑换礼券 · UMI Stuttgart",
        "如何兑换 UMI Stuttgart 礼券：预约就诊、携带礼券，在医生咨询中共同决定适合您的服务。"),
    "gutscheine/wunschbetrag": ("自选金额礼券 · UMI Stuttgart",
        "UMI Stuttgart 自选金额礼券，50 欧元起。"),
    "praxis": ("我们的空间 · UMI Stuttgart",
        "UMI Stuttgart 位于斯图加特-法伊欣根的诊所一览：前台、诊室、治疗室、输液室、INUSpheresis® 室。"),
}

UI = dict(
    skip="跳至内容", sprache="语言", home="首页", preview="新网站预览 · 未公开",
    brand_aria="UMI Stuttgart，首页", medicine="医学", medicine_lang="医学", menu="菜单", menu_aria="主菜单",
    nav_inus="INUSpheresis®", nav_help="H.E.L.P. 血液分离", nav_longevity="长寿健康", nav_checkups="健康检查",
    nav_vouchers="礼券", your_visit="您的来访", contact="预约与联系", book="预约",
    call="致电", phone="电话", email="电子邮件", institut="UMI Stuttgart – 环境医学研究所",
    land="德国", internal="内科与健康检查", overview="概览", practice="诊所",
    reviews="Google 评价", hours_label="营业时间", hours="周一至周五 8:30–16:30",
    legal="法律声明", privacy="隐私", cookie="Cookie 设置",
    voucher_terms="礼券条款", cancel="撤回合同", kompass="Longevity Compass",
)

B.einrichten(
    globals(), lang="zh", name="中文", kurz="ZH", locale="zh_CN", ui=UI, titel=TITEL, geld=B.geld_komma,
    # Rechnungen auf Wunsch in anderen Sprachen (CoCo 01.01.2027), live erst mit config.AUSLAND["live"]
    hinweis=(("本页为我们德语网站的翻译。与诊所工作人员的书面沟通使用德语或英语。通过 Doctolib 的在线预约和表格均为德语。如您特别要求，我们也可以用英语或其他语言开具账单。"
            "请发送邮件至 {mail}。") if B.ausland_neu() else
             ("本页为我们德语网站的翻译。与诊所工作人员的书面沟通使用德语或英语。通过 Doctolib 的在线预约、表格和账单均为德语。"
            "请发送邮件至 {mail}。")),
)

# Nach chinesischen Satzzeichen kein Leerzeichen (z. B. Startseiten-Überschrift „…。 <em>…“)
NACH = [(r"([。！？；：，、])[  ]+(?=<|\S)", r"\1")]
