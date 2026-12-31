# -*- coding: utf-8 -*-
"""
Trình biên dịch chuyên sâu Thông Số Trước/Sau Thức Tỉnh (Lv.40 • 6★),
Hiệu Ứng & Nguyên Liệu Thức Tỉnh, Kỹ Năng Thức Tỉnh và Hệ Thống Bond Toàn Diện
(Bond Cốt Truyện / Liên Động, Bond Bách Quỷ Kỳ Cục, Khế Linh & Ngự Hồn Trấn Phái, Đồng Đội Phối Hợp)
thuần đơn ngữ 100% (VI / EN / ZH) cho cả 251 Thức Thần.
"""

from __future__ import annotations

SCORE_TO_GRADE = {0: "D", 1: "C", 2: "B", 3: "A", 4: "S", 5: "SS"}

AWAKENING_STAT_BONUS_I18N = {
    "属性增强:伤害减免增加10%": {
        "vi": "Đột phá thuộc tính: Giảm sát thương nhận +10%",
        "en": "Stat Awakening: Damage Reduction +10%",
        "zh": "属性增强：伤害减免增加10%",
    },
    "属性增强:伤害加成增加10%": {
        "vi": "Đột phá thuộc tính: Sát thương gây ra +10%",
        "en": "Stat Awakening: Damage Dealt +10%",
        "zh": "属性增强：伤害加成增加10%",
    },
    "属性增强:吸血增加10%": {
        "vi": "Đột phá thuộc tính: Hút Máu +10%",
        "en": "Stat Awakening: Lifesteal +10%",
        "zh": "属性增强：吸血增加10%",
    },
    "属性增强:忽略防御增加100": {
        "vi": "Đột phá thuộc tính: Bỏ qua Phòng Thủ +100",
        "en": "Stat Awakening: Ignore DEF +100",
        "zh": "属性增强：忽略防御增加100",
    },
    "属性增强:攻击加成增加10%": {
        "vi": "Đột phá thuộc tính: Tấn Công +10%",
        "en": "Stat Awakening: ATK Bonus +10%",
        "zh": "属性增强：攻击加成增加10%",
    },
    "属性增强:攻击加成增加20%": {
        "vi": "Đột phá thuộc tính: Tấn Công +20%",
        "en": "Stat Awakening: ATK Bonus +20%",
        "zh": "属性增强：攻击加成增加20%",
    },
    "属性增强:效果命中增加20%": {
        "vi": "Đột phá thuộc tính: Chính Xác +20%",
        "en": "Stat Awakening: Effect HIT +20%",
        "zh": "属性增强：效果命中增加20%",
    },
    "属性增强:效果命中增加30%": {
        "vi": "Đột phá thuộc tính: Chính Xác +30%",
        "en": "Stat Awakening: Effect HIT +30%",
        "zh": "属性增强：效果命中增加30%",
    },
    "属性增强:效果抵抗增加25%": {
        "vi": "Đột phá thuộc tính: Kháng Hiệu Ứng +25%",
        "en": "Stat Awakening: Effect RES +25%",
        "zh": "属性增强：效果抵抗增加25%",
    },
    "属性增强:效果抵抗增加30%": {
        "vi": "Đột phá thuộc tính: Kháng Hiệu Ứng +30%",
        "en": "Stat Awakening: Effect RES +30%",
        "zh": "属性增强：效果抵抗增加30%",
    },
    "属性增强:效果抵抗增加40%": {
        "vi": "Đột phá thuộc tính: Kháng Hiệu Ứng +40%",
        "en": "Stat Awakening: Effect RES +40%",
        "zh": "属性增强：效果抵抗增加40%",
    },
    "属性增强:效果抵抗增加50%": {
        "vi": "Đột phá thuộc tính: Kháng Hiệu Ứng +50%",
        "en": "Stat Awakening: Effect RES +50%",
        "zh": "属性增强：效果抵抗增加50%",
    },
    "属性增强:效果抵抗增加60%": {
        "vi": "Đột phá thuộc tính: Kháng Hiệu Ứng +60%",
        "en": "Stat Awakening: Effect RES +60%",
        "zh": "属性增强：效果抵抗增加60%",
    },
    "属性增强:暴击增加10%": {
        "vi": "Đột phá thuộc tính: Chí Mạng +10%",
        "en": "Stat Awakening: CRIT +10%",
        "zh": "属性增强：暴击增加10%",
    },
    "属性增强:生命加成增加10%": {
        "vi": "Đột phá thuộc tính: Máu tối đa +10%",
        "en": "Stat Awakening: Max HP Bonus +10%",
        "zh": "属性增强：生命加成增加10%",
    },
    "属性增强:生命加成增加15%": {
        "vi": "Đột phá thuộc tính: Máu tối đa +15%",
        "en": "Stat Awakening: Max HP Bonus +15%",
        "zh": "属性增强：生命加成增加15%",
    },
    "属性增强:生命加成增加20%": {
        "vi": "Đột phá thuộc tính: Máu tối đa +20%",
        "en": "Stat Awakening: Max HP Bonus +20%",
        "zh": "属性增强：生命加成增加20%",
    },
    "属性增强:速度增加10": {
        "vi": "Đột phá thuộc tính: Tốc Độ +10",
        "en": "Stat Awakening: SPD +10",
        "zh": "属性增强：速度增加10",
    },
    "属性增强:速度增加20": {
        "vi": "Đột phá thuộc tính: Tốc Độ +20",
        "en": "Stat Awakening: SPD +20",
        "zh": "属性增强：速度增加20",
    },
    "属性增强:防御加成增加20%": {
        "vi": "Đột phá thuộc tính: Phòng Thủ +20%",
        "en": "Stat Awakening: DEF Bonus +20%",
        "zh": "属性增强：防御加成增加20%",
    },
}

AWAKENING_MATERIAL_I18N = {
    "业火轮·低级": ("fire", "low", {"vi": "Nghiệp Hỏa Luân • Sơ", "en": "Blaze Wheel • Low", "zh": "业火轮·低级"}),
    "业火轮·中级": ("fire", "mid", {"vi": "Nghiệp Hỏa Luân • Trung", "en": "Blaze Wheel • Mid", "zh": "业火轮·中级"}),
    "业火轮·高级": ("fire", "high", {"vi": "Nghiệp Hỏa Luân • Cao", "en": "Blaze Wheel • High", "zh": "业火轮·高级"}),
    "风转符·低级": ("wind", "low", {"vi": "Phong Chuyển Phù • Sơ", "en": "Wind Talisman • Low", "zh": "风转符·低级"}),
    "风转符·中级": ("wind", "mid", {"vi": "Phong Chuyển Phù • Trung", "en": "Wind Talisman • Mid", "zh": "风转符·中级"}),
    "风转符·高级": ("wind", "high", {"vi": "Phong Chuyển Phù • Cao", "en": "Wind Talisman • High", "zh": "风转符·高级"}),
    "水灵鲤·低级": ("water", "low", {"vi": "Thủy Linh Lý • Sơ", "en": "Water Koi • Low", "zh": "水灵鲤·低级"}),
    "水灵鲤·中级": ("water", "mid", {"vi": "Thủy Linh Lý • Trung", "en": "Water Koi • Mid", "zh": "水灵鲤·中级"}),
    "水灵鲤·高级": ("water", "high", {"vi": "Thủy Linh Lý • Cao", "en": "Water Koi • High", "zh": "水灵鲤·高级"}),
    "天雷鼓·低级": ("thunder", "low", {"vi": "Thiên Lôi Cổ • Sơ", "en": "Thunder Drum • Low", "zh": "天雷鼓·低级"}),
    "天雷鼓·中级": ("thunder", "mid", {"vi": "Thiên Lôi Cổ • Trung", "en": "Thunder Drum • Mid", "zh": "天雷鼓·中级"}),
    "天雷鼓·高级": ("thunder", "high", {"vi": "Thiên Lôi Cổ • Cao", "en": "Thunder Drum • High", "zh": "天雷鼓·高级"}),
}

DEMON_BOND_TRAIT_I18N = {
    "torrid": {"vi": "Liệt Hỏa", "en": "Torrid", "zh": "灼炎"},
    "fox spirit": {"vi": "Hồ Linh", "en": "Fox Spirit", "zh": "狐灵"},
    "frost": {"vi": "Hàn Sương", "en": "Frost", "zh": "寒霜"},
    "mt. oe": {"vi": "Đại Giang Sơn", "en": "Mt. Oe", "zh": "大江山"},
    "underworld": {"vi": "Âm Giới", "en": "Underworld", "zh": "冥界"},
    "mt. septem": {"vi": "Thất Giác Sơn", "en": "Mt. Septem", "zh": "七角山"},
    "arakawa": {"vi": "Hoang Xuyên", "en": "Arakawa", "zh": "荒川"},
    "heian-kyo": {"vi": "Bình An Kinh", "en": "Heian-Kyo", "zh": "平安京"},
    "sealand": {"vi": "Hải Quốc", "en": "Sealand", "zh": "海国"},
    "six realms": {"vi": "Lục Đạo", "en": "Six Realms", "zh": "六道"},
    "tokoyo": {"vi": "Thường Thế", "en": "Tokoyo", "zh": "常世"},
    "sun-hunting general": {"vi": "Tướng Quân Săn Mặt Trời", "en": "Sun-Hunting General", "zh": "猎日将军"},
    "orb": {"vi": "Quỷ Hỏa", "en": "Orb", "zh": "鬼火"},
    "forging": {"vi": "Tôi Luyện", "en": "Forging", "zh": "锻造"},
    "protection": {"vi": "Hộ Vệ", "en": "Protection", "zh": "庇护"},
    "follow-up": {"vi": "Hiệp Chiến", "en": "Follow-Up", "zh": "协战"},
    "echoes": {"vi": "Hồi Âm", "en": "Echoes", "zh": "回响"},
    "strong body": {"vi": "Cường Thể", "en": "Strong Body", "zh": "强身"},
    "armor": {"vi": "Hộ Giáp", "en": "Armor", "zh": "重甲"},
    "remembrance": {"vi": "Hồi Ức", "en": "Remembrance", "zh": "追忆"},
    "split": {"vi": "Phân Tách", "en": "Split", "zh": "分裂"},
    "shape shift": {"vi": "Biến Hình", "en": "Shape Shift", "zh": "幻化"},
    "summon": {"vi": "Triệu Hồi", "en": "Summon", "zh": "召唤"},
    "battle thirst": {"vi": "Hiếu Chiến", "en": "Battle Thirst", "zh": "嗜战"},
}

# Nhóm Bond Liên Động (Collab Series Bonds) cho toàn bộ 29 Thức Thần Collab
COLLAB_SERIES_GROUPS = [
    (
        {"vi": "Liên Động • Thủ Lĩnh Thẻ Bài Sakura", "en": "Crossover Bond • Cardcaptor Sakura", "zh": "联动羁绊 · 魔卡少女樱"},
        [587, 588, 615, 616],
    ),
    (
        {"vi": "Liên Động • Hatsune Miku", "en": "Crossover Bond • Hatsune Miku", "zh": "联动羁绊 · 初音未来"},
        [563, 564, 582],
    ),
    (
        {"vi": "Liên Động • Vsinger Lạc Thiên Y", "en": "Crossover Bond • Vsinger", "zh": "联动羁绊 · 洛天依 & 言和"},
        [605, 606],
    ),
    (
        {"vi": "Liên Động • Natsume Hữu Nhân Trướng", "en": "Crossover Bond • Natsume's Book of Friends", "zh": "联动羁绊 · 夏目友人帐"},
        [576],
    ),
    (
        {"vi": "Liên Động • Vụ Sơn Ngũ Hành", "en": "Crossover Bond • Fog Hill of Five Elements", "zh": "联动羁绊 · 雾山五行"},
        [553, 567],
    ),
    (
        {"vi": "Liên Động • Gintama (Linh Hồn Bạc)", "en": "Crossover Bond • Gintama", "zh": "联动羁绊 · 银魂"},
        [397, 500],
    ),
    (
        {"vi": "Liên Động • Thanh Gươm Diệt Quỷ", "en": "Crossover Bond • Demon Slayer", "zh": "联动羁绊 · 鬼灭之刃"},
        [359, 360, 386, 387],
    ),
    (
        {"vi": "Liên Động • Sứ Giả Thần Chết BLEACH", "en": "Crossover Bond • BLEACH", "zh": "联动羁绊 · 死神 BLEACH"},
        [336, 337],
    ),
    (
        {"vi": "Liên Động • Khuyển Dạ Xoa Inuyasha", "en": "Crossover Bond • Inuyasha", "zh": "联动羁绊 · 犬夜叉"},
        [313, 314, 319],
    ),
    (
        {"vi": "Liên Động • Quỷ Đăng Lãnh Triệt", "en": "Crossover Bond • Hozuki's Coolheadedness", "zh": "联动羁绊 · 鬼灯的冷彻"},
        [308, 309, 310],
    ),
    (
        {"vi": "Liên Động • Quái Vật Mononoke", "en": "Crossover Bond • Mononoke", "zh": "联动羁绊 · 怪化猫"},
        [305],
    ),
    (
        {"vi": "Liên Động • Bách Quỷ Dạ Hành Nura", "en": "Crossover Bond • Nura: Rise of the Yokai Clan", "zh": "联动羁绊 · 滑头鬼之孙"},
        [294],
    ),
    (
        {"vi": "Giới Hạn • Ác Thần Dạ Đao", "en": "Limited Event Bond • Yato no Kami", "zh": "限定羁绊 · 夜刀神"},
        [373],
    ),
]

# Nhóm Bond Thế Lực / Dòng Tộc Bình An Kinh cho các Thức Thần cốt lõi
LORE_FACTION_GROUPS = [
    (
        {"vi": "Thế Lực • Cao Thiên Nguyên & Lục Ác Thần", "en": "Realm Bond • Takamagahara & Six Calamities", "zh": "阵营羁绊 · 高天原与六恶神"},
        ["天照", "伊邪那美", "须佐之男", "月读", "神启荒", "荒", "神无月", "思金神", "石长姬", "咲耶", "卑弥呼", "天逆每", "祸津神", "笼梦祸津神"],
    ),
    (
        {"vi": "Thế Lực • Quỷ Tộc Đại Giang Sơn", "en": "Realm Bond • Mt. Oe Oni Clan", "zh": "阵营羁绊 · 大江山鬼族"},
        ["酒吞童子", "鬼王酒吞童子", "茨木童子", "炼狱茨木童子", "鬼切", "天剑韧心鬼切", "星熊童子", "神酿星熊童子", "鬼女红叶", "心狩鬼女红叶"],
    ),
    (
        {"vi": "Thế Lực • Vĩnh Sinh Chi Hải & Hải Quốc", "en": "Realm Bond • Sealand & Sea of Eternity", "zh": "阵营羁绊 · 永生之海与海国"},
        ["千姬", "鲸汐千姬", "铃鹿御前", "龙吟铃鹿御前", "大岳丸", "麓铭大岳丸", "久次良", "蟹姬", "灵海蝶", "化鲸", "聆海金鱼姬", "金鱼姬"],
    ),
    (
        {"vi": "Thế Lực • Hồ Tộc & Linh Sơn", "en": "Realm Bond • Mystic Fox Clan", "zh": "阵营羁绊 · 狐族与梦山"},
        ["葛叶", "玉藻前", "烬天玉藻前", "白藏主", "梦山白藏主", "本真三尾狐", "三尾狐", "妖狐", "不相狐禅", "稻荷神御馔津", "御馔津"],
    ),
    (
        {"vi": "Thế Lực • Âm Giới Minh Phủ", "en": "Realm Bond • Underworld Court", "zh": "阵营羁绊 · 冥府地府"},
        ["阎魔", "大夜摩天阎魔", "判官", "鬼使黑", "鬼使白", "孟婆", "黑童子", "白童子", "彼岸花", "夜溟彼岸花"],
    ),
    (
        {"vi": "Thế Lực • Tuyết Quốc & Bắc Cực", "en": "Realm Bond • Northern Frost & Snow", "zh": "阵营羁绊 · 北境冰雪"},
        ["雪御前", "雪童子", "蝉冰雪女", "雪女", "封阳君"],
    ),
    (
        {"vi": "Thế Lực • Thần Sơn & Vùng Vịnh Hoang Xuyên", "en": "Realm Bond • Sacred Peaks & Arakawa", "zh": "阵营羁绊 · 灵岳与荒川"},
        ["不见岳", "云间不见岳", "荒川之主", "骁浪荒川之主", "大天狗·高天铁羽", "少羽大天狗", "大天狗", "鸦天狗", "妖刀姬·绯夜猎刃", "赤影妖刀姬", "妖刀姬"],
    ),
    (
        {"vi": "Thế Lực • Duyên Kết & Phố Thị Bình An Kinh", "en": "Realm Bond • Heian-Kyo Shrine & Festivities", "zh": "阵营羁绊 · 缘结神社与平安京"},
        ["纺愿缘结神", "缘结神", "瑶音紧那罗", "紧那罗", "因幡辉夜姬", "辉夜姬", "流光追月神", "追月神", "不知火", "食灵", "饭笥", "猫川"],
    ),
]


def extract_stat_pack(attr_obj: dict | None) -> tuple[dict, dict]:
    if not attr_obj:
        empty_s = {"atk": 0, "hp": 0, "def": 0, "spd": 0, "crit": "0%", "crit_dmg": "150%", "eff_hit": "0%", "eff_res": "0%"}
        empty_g = {"atk": "B", "hp": "B", "def": "B", "spd": "B", "crit": "B"}
        return empty_s, empty_g

    sc = attr_obj.get("score") or {}
    crit_pct = round(float(attr_obj.get("critRate") or 0) * 100)
    cdmg_pct = round((1.0 + float(attr_obj.get("critPower") or 0.5)) * 100)
    hit_pct = round(float(attr_obj.get("debuffEnhance") or 0) * 100)
    res_pct = round(float(attr_obj.get("debuffResist") or 0) * 100)

    stats = {
        "atk": round(float(attr_obj.get("attack") or 0)),
        "hp": round(float(attr_obj.get("maxHp") or 0)),
        "def": round(float(attr_obj.get("defense") or 0)),
        "spd": round(float(attr_obj.get("speed") or 0)),
        "crit": f"{crit_pct}%",
        "crit_num": crit_pct,
        "crit_dmg": f"{cdmg_pct}%",
        "crit_dmg_num": cdmg_pct,
        "eff_hit": f"{hit_pct}%",
        "eff_hit_num": hit_pct,
        "eff_res": f"{res_pct}%",
        "eff_res_num": res_pct,
    }
    grades = {
        "atk": SCORE_TO_GRADE.get(int(sc.get("attack") or 0), "B"),
        "hp": SCORE_TO_GRADE.get(int(sc.get("maxHp") or 0), "B"),
        "def": SCORE_TO_GRADE.get(int(sc.get("defense") or 0), "B"),
        "spd": SCORE_TO_GRADE.get(int(sc.get("speed") or 0), "B"),
        "crit": SCORE_TO_GRADE.get(int(sc.get("critRate") or 0), "B"),
    }
    return stats, grades


def collect_awake_zh_strings(sk_awake_cache: dict) -> list[str]:
    pool = []
    for pair in sk_awake_cache.values():
        for aw_key in ("0", "1"):
            data = pair.get(aw_key) or {}
            if not isinstance(data, dict):
                continue
            for sk_id, sk in data.items():
                if not str(sk_id).isdigit() or not isinstance(sk, dict):
                    continue
                for fld in ("name", "normal_simplify_desc", "normaldesc"):
                    if sk.get(fld):
                        pool.append(str(sk[fld]).strip())
                for u in (sk.get("desc") or sk.get("simplify_desc") or []):
                    if u:
                        pool.append(str(u).strip())
                for ex in (sk.get("extra_skills") or []):
                    if isinstance(ex, dict):
                        if ex.get("name"):
                            pool.append(str(ex["name"]).strip())
                        for ef in ("normaldesc", "normal_simplify_desc"):
                            if ex.get(ef):
                                pool.append(str(ex[ef]).strip())
    return pool


def build_merged_awake_skills(hid: int, sk_awake_pair: dict, get_tr_fn) -> tuple[list[dict], dict | None]:
    """
    Hợp nhất kỹ năng Trước Thức Tỉnh (s0) & Sau Thức Tỉnh (s1):
    - Trả về (danh_sách_kỹ_năng_đầy_đủ, tên_kỹ_năng_được_thức_tỉnh_i18n).
    - Mỗi kỹ năng chứa cả dữ liệu Sau Thức Tỉnh (detail, extra_skills) và Trước Thức Tỉnh (detail_pre, extra_skills_pre, awake_mode).
    """
    s0 = (sk_awake_pair or {}).get("0") or {}
    s1 = (sk_awake_pair or {}).get("1") or {}
    add_raw = str(s1.get("add") or "").strip()

    s0_map = {str(k): v for k, v in s0.items() if str(k).isdigit() and isinstance(v, dict)}
    s1_map = {str(k): v for k, v in s1.items() if str(k).isdigit() and isinstance(v, dict)}

    # Nếu là SP/UR thì s1 thường giống hệt s0 và add_raw rỗng
    has_skill_awake = add_raw in ("觉醒技能增强", "觉醒添加技能")
    all_ids = sorted(set(s0_map.keys()) | set(s1_map.keys()), key=lambda x: int(x))

    def fmt_extra_list(ex_arr):
        out = []
        for ex in (ex_arr or []):
            if not isinstance(ex, dict):
                continue
            nm_zh = str(ex.get("name") or "").strip()
            ds_zh = str(ex.get("normaldesc") or ex.get("normal_simplify_desc") or "").strip()
            ic_id = str(ex.get("icon") or ex.get("skill_id") or "").strip()
            out.append(
                {
                    "icon_url": f"/cdn-img/skill/{ic_id}.png" if ic_id.isdigit() else "",
                    "name": {"vi": get_tr_fn(nm_zh, "zh-CN", "vi"), "en": get_tr_fn(nm_zh, "zh-CN", "en"), "zh": nm_zh},
                    "desc": {"vi": get_tr_fn(ds_zh, "zh-CN", "vi"), "en": get_tr_fn(ds_zh, "zh-CN", "en"), "zh": ds_zh},
                }
            )
        return out

    skills_out = []
    awakened_skill_name_i18n = None

    for sk_id in all_ids:
        sk0 = s0_map.get(sk_id)
        sk1 = s1_map.get(sk_id)

        if has_skill_awake and sk1 and not sk0:
            awake_mode = "unlocked"
            active_sk = sk1
        elif has_skill_awake and sk1 and sk0:
            awake_mode = "enhanced"
            active_sk = sk1
        else:
            awake_mode = "normal"
            active_sk = sk0 or sk1

        if not active_sk:
            continue

        nm_zh = str(active_sk.get("name") or "").strip()
        sum_zh = str(active_sk.get("normal_simplify_desc") or active_sk.get("normaldesc") or "").strip()
        det_zh = str(active_sk.get("normaldesc") or sum_zh).strip()
        up_zh = [str(u).strip() for u in (active_sk.get("desc") or active_sk.get("simplify_desc") or []) if u]
        ic_id = str(active_sk.get("icon") or sk_id).strip()

        nm_i18n = {"vi": get_tr_fn(nm_zh, "zh-CN", "vi"), "en": get_tr_fn(nm_zh, "zh-CN", "en"), "zh": nm_zh}
        if awake_mode in ("enhanced", "unlocked"):
            awakened_skill_name_i18n = nm_i18n

        det_post = {"vi": get_tr_fn(det_zh, "zh-CN", "vi"), "en": get_tr_fn(det_zh, "zh-CN", "en"), "zh": det_zh}
        ex_post = fmt_extra_list(active_sk.get("extra_skills"))

        if awake_mode == "enhanced" and sk0:
            det0_zh = str(sk0.get("normaldesc") or sk0.get("normal_simplify_desc") or "").strip()
            det_pre = {"vi": get_tr_fn(det0_zh, "zh-CN", "vi"), "en": get_tr_fn(det0_zh, "zh-CN", "en"), "zh": det0_zh}
            ex_pre = fmt_extra_list(sk0.get("extra_skills"))
            up0_zh = [str(u).strip() for u in (sk0.get("desc") or sk0.get("simplify_desc") or []) if u]
            up_pre = {
                "vi": [get_tr_fn(u, "zh-CN", "vi") for u in up0_zh],
                "en": [get_tr_fn(u, "zh-CN", "en") for u in up0_zh],
                "zh": up0_zh,
            }
        elif awake_mode == "unlocked":
            det_pre = None
            ex_pre = []
            up_pre = {"vi": [], "en": [], "zh": []}
        else:
            det_pre = det_post
            ex_pre = ex_post
            up_pre = None

        skills_out.append(
            {
                "skill_id": sk_id,
                "orb_cost": int(active_sk.get("consume_val") or 0),
                "icon_url": f"/cdn-img/skill/{ic_id}.png",
                "awake_mode": awake_mode,  # "normal" | "enhanced" | "unlocked"
                "name": nm_i18n,
                "summary": {"vi": get_tr_fn(sum_zh, "zh-CN", "vi"), "en": get_tr_fn(sum_zh, "zh-CN", "en"), "zh": sum_zh},
                "detail": det_post,
                "detail_pre": det_pre,
                "upgrades": {
                    "vi": [get_tr_fn(u, "zh-CN", "vi") for u in up_zh],
                    "en": [get_tr_fn(u, "zh-CN", "en") for u in up_zh],
                    "zh": up_zh,
                },
                "upgrades_pre": up_pre,
                "extra_skills": ex_post,
                "extra_skills_pre": ex_pre,
            }
        )

    return skills_out, awakened_skill_name_i18n


def build_awakening_info(rarity: str, attr_pair: dict, sk_awake_pair: dict, awakened_skill_name: dict | None) -> dict:
    a0 = (attr_pair or {}).get("0")
    a1 = (attr_pair or {}).get("1")
    s1 = (sk_awake_pair or {}).get("1") or {}
    can_awake = bool(a1 and isinstance(a1, dict))

    pre_stats, pre_grades = extract_stat_pack(a0)
    post_stats, post_grades = extract_stat_pack(a1 if can_awake else a0)

    add_raw = str(s1.get("add") or "").strip()
    if not can_awake:
        bonus_i18n = {
            "vi": f"Thức thần bậc {rarity} xuất hiện ở trạng thái hoàn chỉnh (Không cần Thức Tỉnh)",
            "en": f"{rarity}-rarity Shikigami arrives fully ascended (No Awakening required)",
            "zh": f"{rarity}阶式神初始即为完全体（无需觉醒）",
        }
        materials_out = []
    else:
        if add_raw == "觉醒技能增强" and awakened_skill_name:
            bonus_i18n = {
                "vi": f"Cường hóa kỹ năng: {awakened_skill_name['vi']}",
                "en": f"Intensifies Skill: {awakened_skill_name['en']}",
                "zh": f"觉醒强化技能：{awakened_skill_name['zh']}",
            }
        elif add_raw == "觉醒添加技能" and awakened_skill_name:
            bonus_i18n = {
                "vi": f"Mở khóa kỹ năng mới: {awakened_skill_name['vi']}",
                "en": f"Unlocks New Skill: {awakened_skill_name['en']}",
                "zh": f"觉醒解锁技能：{awakened_skill_name['zh']}",
            }
        elif add_raw in AWAKENING_STAT_BONUS_I18N:
            bonus_i18n = AWAKENING_STAT_BONUS_I18N[add_raw]
        else:
            bonus_i18n = {
                "vi": "Tăng toàn diện chỉ số cơ bản sau Thức Tỉnh",
                "en": "Boosts core base attributes upon Awakening",
                "zh": "觉醒全面提升基础属性",
            }

        materials_out = []
        for row in (a0 or {}).get("awakeitem") or []:
            if not row or len(row) < 3:
                continue
            m_zh, _, cnt = str(row[0]).strip(), str(row[1]), int(row[2] or 0)
            elem, tier, m_names = AWAKENING_MATERIAL_I18N.get(
                m_zh,
                ("fire", "mid", {"vi": m_zh, "en": m_zh, "zh": m_zh}),
            )
            materials_out.append(
                {
                    "element": elem,
                    "tier": tier,
                    "count": cnt,
                    "name": m_names,
                }
            )

    return {
        "can_awake": can_awake,
        "pre_stats": pre_stats,
        "post_stats": post_stats,
        "pre_grades": pre_grades,
        "post_grades": post_grades,
        "bonus": bonus_i18n,
        "materials": materials_out,
    }


def build_hero_bonds_system(
    all_heroes_list: list[dict],
    souls_list: list[dict],
    bondlings_list: list[dict],
    encounter_bosses: list[dict],
    pvp_archetypes: list[dict],
    demon_catalog: dict,
    en_lower_to_hero: dict,
):
    """
    Bổ sung trường `bonds` toàn diện cho từng Thức Thần trong `all_heroes_list`:
    1. group_bond: Liên kết Liên Động (Collab IP) hoặc Thế Lực Bình An Kinh.
    2. demon_duel: Các Hệ Tộc Bond chính thức trong Bách Quỷ Kỳ Cục (nếu có mặt trong 59 tướng mùa Six Realms).
    3. loadout: Ngự Hồn đề xuất (kèm icon), Chỉ số 2/4/6 chuẩn & Khế Linh (Bondling) tương thích nhất.
    4. partners: 4–6 Đồng Đội Phối Hợp ăn ý nhất (có avatar & bấm chuyển trực tiếp sang hồ sơ đồng đội đó).
    5. pvp_teams: Đội hình Đấu Kỹ Danh Sĩ góp mặt (nếu có).
    """
    hero_by_id = {int(h["heroid"]): h for h in all_heroes_list}
    hero_by_cn = {h["name"]["zh"]: h for h in all_heroes_list}
    soul_by_vi = {s["name"]["vi"].lower(): s for s in souls_list}
    soul_by_en = {s["name"]["en"].lower(): s for s in souls_list}
    bondling_by_id = {b["id"]: b for b in bondlings_list}

    # 1. Ánh xạ Demon Duel Bonds theo tên CN
    demon_by_cn = {}
    for sp in demon_catalog.values():
        cn_u, _, _ = en_lower_to_hero.get(sp.display_en.lower(), ("", "", ""))
        if cn_u and cn_u in hero_by_cn:
            demon_by_cn[cn_u] = sp

    # 2. Ánh xạ đồng đội cùng xuất hiện trong Phùng Ma & Đấu Kỹ
    co_teammates: dict[int, list[int]] = {}
    pvp_appearances: dict[int, list[dict]] = {}

    def add_pair(h1: int, h2: int):
        if h1 == h2:
            return
        arr = co_teammates.setdefault(h1, [])
        if h2 not in arr:
            arr.append(h2)

    for b in encounter_bosses:
        t_groups = [t for bs in b.get("buff_steps", []) for t in bs.get("teams", [])] if b.get("is_ultra") else b.get("normal_teams", [])
        for tm in t_groups:
            m_ids = [hero_by_cn[m["cn_key"]]["heroid"] for m in tm.get("members", []) if m.get("cn_key") in hero_by_cn]
            for x in m_ids:
                for y in m_ids:
                    add_pair(x, y)

    for arch in pvp_archetypes:
        p_ids = [hero_by_cn[u["cn_key"]]["heroid"] for u in arch.get("units", []) if u.get("cn_key") in hero_by_cn]
        for x in p_ids:
            pvp_appearances.setdefault(x, []).append({"id": arch["id"], "title": arch["title"], "badge": arch["badge"]})
            for y in p_ids:
                add_pair(x, y)

    # 3. Nhóm Collab & Lore Faction
    collab_group_by_id = {}
    for grp_title, id_list in COLLAB_SERIES_GROUPS:
        for hid in id_list:
            collab_group_by_id[hid] = (grp_title, [x for x in id_list if x != hid])

    lore_group_by_cn = {}
    for grp_title, cn_list in LORE_FACTION_GROUPS:
        valid_ids = [hero_by_cn[c]["heroid"] for c in cn_list if c in hero_by_cn]
        for c in cn_list:
            if c in hero_by_cn:
                hid = hero_by_cn[c]["heroid"]
                lore_group_by_cn[c] = (grp_title, [x for x in valid_ids if x != hid])

    # Dò cặp Bản Gốc <-> SP / UR (ví dụ Tuyết Nữ <-> Thiền Băng Tuyết Nữ, Đại Thiên Cẩu <-> Cao Thiên Thiết Vũ)
    base_ssr_sr_r = [h for h in all_heroes_list if h["rarity"] in ("SSR", "SR", "R") and not h.get("is_collab") and len(h["name"]["zh"]) >= 2]
    lineage_partners: dict[int, list[int]] = {}
    for h in all_heroes_list:
        cn = h["name"]["zh"]
        for base in base_ssr_sr_r:
            b_cn = base["name"]["zh"]
            if h["heroid"] != base["heroid"] and b_cn in cn:
                lineage_partners.setdefault(h["heroid"], []).append(base["heroid"])
                lineage_partners.setdefault(base["heroid"], []).append(h["heroid"])

    # Meta core supports dự phòng theo vai trò để bất kỳ Thức Thần nào cũng có đồng đội phối hợp chuẩn bài
    ROLE_FALLBACK_PARTNERS = {
        "dps": [372, 554, 557, 596],      # Nhân Phiên Huy Dạ Cơ, SP Duyên, Y Tà Na Mỹ, Thần Vô Nguyệt
        "orb": [597, 556, 591, 579],      # Cát Diệp, Thiên Chiếu, Tuyết Ngự Tiền, Bình Tướng Môn
        "sustain": [597, 579, 536, 556],  # Cát Diệp, Bình Tướng Môn, Kình Tịch Thiên Cơ, Thiên Chiếu
        "cc_speed": [540, 579, 521, 556], # Ngôn Linh, Bình Tướng Môn, Thiền Tâm Vân Ngoại Kính, Thiên Chiếu
    }

    def match_soul_icons(souls_label_i18n: dict) -> list[str]:
        icons = []
        en_txt = (souls_label_i18n.get("en") or "").lower()
        vi_txt = (souls_label_i18n.get("vi") or "").lower()
        for s_en, s_obj in sorted(soul_by_en.items(), key=lambda kv: len(kv[0]), reverse=True):
            if s_en in en_txt and s_obj["icon_url"] not in icons:
                icons.append(s_obj["icon_url"])
                if len(icons) >= 3:
                    return icons
        for s_vi, s_obj in sorted(soul_by_vi.items(), key=lambda kv: len(kv[0]), reverse=True):
            if s_vi in vi_txt and s_obj["icon_url"] not in icons:
                icons.append(s_obj["icon_url"])
                if len(icons) >= 3:
                    return icons
        return icons

    for h in all_heroes_list:
        hid = int(h["heroid"])
        cn = h["name"]["zh"]
        role = h["role"]
        sk_zh_blob = " ".join((sk["detail"]["zh"] or "") for sk in h.get("skills", []))

        # A. Xác định Ngự Hồn & Chỉ số 2/4/6 & Khế Linh (Bondling) chuẩn xác
        if h.get("encounter_teams"):
            et0 = h["encounter_teams"][0]
            rec_souls = et0["souls"]
            rec_stats = et0["stats"]
        elif h.get("best_souls"):
            rec_souls = h["best_souls"]
            if role == "dps":
                rec_stats = {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻击 / 攻击 / 暴伤"}
            elif role == "orb":
                rec_stats = {"vi": "Tốc / Máu% / Máu%", "en": "SPD / HP% / HP%", "zh": "速度 / 生命 / 生命"}
            elif role == "sustain":
                rec_stats = {"vi": "Tốc / Máu% / Chí Mạng", "en": "SPD / HP% / CRIT", "zh": "速度 / 生命 / 暴击"}
            else:
                rec_stats = {"vi": "Tốc / Chính Xác / Máu%", "en": "SPD / EFF HIT / HP%", "zh": "速度 / 命中 / 生命"}
        else:
            if role == "dps":
                is_multihit = any(k in sk_zh_blob for k in ("次", "段", "全体"))
                rec_souls = (
                    {"vi": "Châm Nữ / Hải Nguyệt Hỏa Ngọc + Quỷ Linh Ca Kỹ", "en": "Seductress / Sea Moon Fire Jade + Ghostly Songstress", "zh": "针女 / 海月火玉 + 鬼灵歌伎"}
                    if is_multihit
                    else {"vi": "Cuồng Cốt / Phá Thế + Hoang Khô Lâu", "en": "Kyokotsu / Shadow + Odokuro", "zh": "狂骨 / 破势 + 荒骷髅"}
                )
                rec_stats = {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻击 / 攻击 / 暴伤"}
                h["best_souls"] = rec_souls
            elif role == "orb":
                rec_souls = {"vi": "Hỏa Linh / Chiêu Tài Miêu", "en": "Azure Basan / Fortune Cat", "zh": "火灵 / 招财猫"}
                rec_stats = {"vi": "Tốc / Máu% / Máu%", "en": "SPD / HP% / HP%", "zh": "速度 / 生命 / 生命"}
                h["best_souls"] = rec_souls
            elif role == "sustain":
                has_shield_heal = any(k in sk_zh_blob for k in ("护盾", "治疗", "恢复"))
                rec_souls = (
                    {"vi": "Bạng Tinh / Trân Châu / Cộng Tiềm", "en": "Sea Sprite / Pearl / Merrow", "zh": "蚌精 / 珍珠 / 共潜"}
                    if has_shield_heal
                    else {"vi": "Chiêu Tài Miêu / Thế Hồn", "en": "Fortune Cat / Soul Edge", "zh": "招财猫 / 薙魂"}
                )
                rec_stats = {"vi": "Tốc / Máu% / Chí Mạng", "en": "SPD / HP% / CRIT", "zh": "速度 / 生命 / 暴击"}
                h["best_souls"] = rec_souls
            else:
                has_cc = any(k in sk_zh_blob for k in ("基础概率", "冰冻", "眩晕", "沉默", "混乱", "睡眠"))
                rec_souls = (
                    {"vi": "Mị Yêu / Tuyết U Hồn / Nhật Nữ Tỵ Thời", "en": "Temptress / Snow Spirit / Dawn Fairy", "zh": "魅妖 / 雪幽魂 / 日女巳时"}
                    if has_cc
                    else {"vi": "Chiêu Tài Miêu / Hỏa Linh (Tốc cao)", "en": "Fortune Cat / Azure Basan (High SPD)", "zh": "招财猫 / 火灵（高速）"}
                )
                rec_stats = (
                    {"vi": "Tốc / Chính Xác / Máu%", "en": "SPD / EFF HIT / HP%", "zh": "速度 / 命中 / 生命"}
                    if has_cc
                    else {"vi": "Tốc / Máu% / Máu%", "en": "SPD / HP% / HP%", "zh": "速度 / 生命 / 生命"}
                )
                h["best_souls"] = rec_souls

        # Khế Linh (Bondling) tương thích nhất
        if role == "dps":
            is_multihit = any(k in sk_zh_blob for k in ("次", "段"))
            bd_obj = bondling_by_id["100" if not is_multihit else "100"]
            bd_note = {
                "vi": "Tăng vĩnh viễn 30% ST Chí Mạng khi máu Âm Dương Sư xuống dưới 70%, tối đa hóa sát thương đầu ra.",
                "en": "Grants +30% permanent CRIT DMG below 70% Onmyoji HP to maximize carry output.",
                "zh": "阴阳师血量低于70%时提供30%永久暴伤加成，最大化输出上限。",
            }
        elif role == "orb":
            bd_obj = bondling_by_id["101"]
            bd_note = {
                "vi": "Bổ sung 2 Quỷ Hỏa ngay đầu trận, đảm bảo chuỗi vận hành kỹ năng lượt 1 mượt mà.",
                "en": "Supplies +2 starting Orbs at battle start for smooth turn-1 skill rotations.",
                "zh": "开局额外提供2点鬼火，保障首轮技能循环不断火。",
            }
        elif role == "sustain":
            bd_obj = bondling_by_id["105"]
            bd_note = {
                "vi": "Hộ vệ đỡ đòn chí tử cho đồng đội và kích hoạt +30% sát thương toàn đội trong 2 lượt.",
                "en": "Intercepts lethal hits for allies while granting +30% team damage for 2 turns.",
                "zh": "替友方抵挡致命伤害并提升全体30%伤害，兼顾生存与增伤。",
            }
        else:
            has_cc = any(k in sk_zh_blob for k in ("基础概率", "冰冻", "眩晕", "沉默"))
            bd_obj = bondling_by_id["107" if has_cc else "106"]
            bd_note = (
                {
                    "vi": "Cộng thêm 30% Chính Xác giúp ổn định tỷ lệ khống chế và gắn hiệu ứng xấu lên mục tiêu.",
                    "en": "Adds +30% Effect HIT to stabilize crowd-control and debuff application.",
                    "zh": "提供30%效果命中加成，显著提升控制与减益稳定性。",
                }
                if has_cc
                else {
                    "vi": "Tiên cơ +30 Tốc và kéo 20% thanh hành động cho đồng đội đầu hàng sau mỗi lượt.",
                    "en": "Grants +30 starting SPD and pulls the lead ally's Move Bar by 20% each turn.",
                    "zh": "先机提升30点速度并在回合后拉条最前端友方20%行动条。",
                }
            )

        # B. Group Bond (Collab Series hoặc Thế lực Bình An Kinh / Dòng tộc SP-SSR)
        group_bond_title = None
        partner_candidates: list[int] = []

        if hid in collab_group_by_id:
            group_bond_title, c_peers = collab_group_by_id[hid]
            partner_candidates.extend(c_peers)
        elif cn in lore_group_by_cn:
            group_bond_title, l_peers = lore_group_by_cn[cn]
            partner_candidates.extend(lineage_partners.get(hid, []))
            partner_candidates.extend(l_peers[:3])
        else:
            if hid in lineage_partners:
                group_bond_title = {
                    "vi": "Liên Kết Bản Thể & Hình Thái Thức Tỉnh SP",
                    "en": "Lineage Bond • Original & SP Ascension",
                    "zh": "本源羁绊 · 本体与SP阶形态",
                }
                partner_candidates.extend(lineage_partners[hid])
            else:
                group_bond_title = {
                    "vi": "Thế Lực • Bách Quỷ Bình An Kinh",
                    "en": "Realm Bond • Heian-Kyo Chronicles",
                    "zh": "阵营羁绊 · 平安京百鬼绘卷",
                }

        for tm_id in co_teammates.get(hid, []):
            if tm_id not in partner_candidates:
                partner_candidates.append(tm_id)

        for fb_id in ROLE_FALLBACK_PARTNERS.get(role, [372, 554, 597]):
            if fb_id != hid and fb_id in hero_by_id and fb_id not in partner_candidates:
                partner_candidates.append(fb_id)

        partners_out = []
        for pid in partner_candidates[:6]:
            ph = hero_by_id.get(pid)
            if not ph:
                continue
            partners_out.append(
                {
                    "heroid": pid,
                    "rarity": ph["rarity"],
                    "is_collab": bool(ph.get("is_collab")),
                    "name": ph["name"],
                    "avatar_url": ph["avatar_url"],
                }
            )

        # C. Demon Duel Bonds (Bách Quỷ Kỳ Cục)
        dm_spec = demon_by_cn.get(cn)
        demon_bond_out = None
        if dm_spec:
            demon_bond_out = {
                "cost": dm_spec.cost,
                "row": (
                    {"vi": "Hàng Trước", "en": "Front Row", "zh": "前排"}
                    if dm_spec.row == "front"
                    else {"vi": "Hàng Sau", "en": "Back Row", "zh": "后排"}
                ),
                "traits": [
                    DEMON_BOND_TRAIT_I18N.get(tr, {"vi": tr.title(), "en": tr.title(), "zh": tr})
                    for tr in dm_spec.bonds
                ],
            }

        h["bonds"] = {
            "group_title": group_bond_title,
            "demon_duel": demon_bond_out,
            "soul_icons": match_soul_icons(rec_souls),
            "souls": rec_souls,
            "stats_246": rec_stats,
            "bondling": {
                "id": bd_obj["id"],
                "icon_url": bd_obj["icon_url"],
                "name": bd_obj["name"],
                "note": bd_note,
            },
            "partners": partners_out,
            "pvp_teams": pvp_appearances.get(hid, []),
        }
