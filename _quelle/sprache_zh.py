"""
Chinesische Fassung (vereinfachte Schriftzeichen) der Website (ab 12.12.2026). Texte: _quelle/uebersetzung_zh.txt.
Gemeinsamer Rahmen: sprache_basis.py. HWG: nur freigegebene deutsche Aussagen übersetzen.
Ansprache: 您. Schrift: Systemschriften (PingFang, Microsoft YaHei, Noto Sans CJK), keine eigene Webschrift.
"""
import sprache_basis as B

TITEL = {
    "": ("UMI Stuttgart · 环境医学与 INUSpheresis® 中心",
         "位于斯图加特-法伊欣根的私人诊所：全面诊断、环境医学、INUSpheresis® 与 H.E.L.P. 血液分离、医生指导下的长寿健康。"),
    "inuspherese-zentrum-stuttgart": ("斯图加特 INUSpheresis® 中心：血浆过滤（血液分离）· UMI",
         "斯图加特的 INUSpheresis®：在体外过滤您的血浆后再回输。斯图加特地区唯一的 INUSpheresis® 提供方。流程、团队与价格。"),
    "medizin/help-apherese": ("斯图加特 H.E.L.P. 血液分离 · UMI 医学",
         "UMI Stuttgart 的 H.E.L.P. 血液分离：仅在医生评估后作超适应症使用。原理、流程与预计费用。"),
    "longevity": ("斯图加特医生指导下的长寿健康 · UMI Longevity",
         "斯图加特 UMI Longevity：测量、了解、行动。医学检查、实验室套餐、输液与套餐，不作承诺。"),
    "longevity/check": ("Longevity Compass：斯图加特长寿健康检查 · UMI Longevity",
         "UMI Stuttgart 的 Longevity Compass：包含实验室指标、测量与个人计划的长寿医学检查。"),
    "internistische-sprechstunde": ("斯图加特内科与健康检查 · UMI 医学",
         "斯图加特-法伊欣根的全面内科检查，包括化验、静息心电图和上腹部超声。UMI Compass Start、Plus 与 Vital 检查。"),
    "gutscheine": ("斯图加特健康礼券 · UMI",
         "UMI Stuttgart 礼券 50 € 起，适用于所有服务，有效期三年。以 PDF 形式通过电子邮件发送。"),
    "terminvereinbarung": ("预约与联系 · UMI Stuttgart",
         "通过 Doctolib 在线、电话或电子邮件预约 UMI Stuttgart。"),
    "ihr-besuch": ("您的来访：交通与流程 · UMI Stuttgart",
         "如何前往斯图加特-法伊欣根的 UMI Stuttgart，以及首次就诊时的流程。"),
    "impressum": ("法律声明 · UMI Stuttgart", "UMI Stuttgart GmbH 法律声明（Impressum）。"),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("隐私政策 · UMI Stuttgart",
         "UMI Stuttgart GmbH 隐私政策（中文译本）。"),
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
    voucher_terms="礼券条款", cancel="撤销合同", kompass="Longevity Compass",
)

B.einrichten(
    globals(), lang="zh", name="中文", kurz="ZH", locale="zh_CN", ui=UI, titel=TITEL, geld=B.geld_komma,
    hinweis="本页为我们德语网站的翻译。与诊所工作人员的书面沟通使用德语或英语。通过 Doctolib 的在线预约、表格和账单均为德语。"
            "请发送邮件至 {mail}。",
)
