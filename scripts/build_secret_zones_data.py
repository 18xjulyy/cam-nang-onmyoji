# -*- coding: utf-8 -*-
"""
Builds and strictly validates the complete 12-Dungeon Weekly Secret Zone Speedrun & Blitz
compendium (100% Global-Server Ready, Pure 3-Language VI / EN / ZH) into:
  - public/secret_zones_data.js   (window.ONMYOJI_SECRET_ZONES_DATA)
  - public/data/secret_zones_i18n.json (for MongoDB Atlas `secret_zones` collection & REST API)
"""

import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC_DIR = os.path.join(ROOT, "public")
HUB_PATH = os.path.join(PUBLIC_DIR, "data", "hub_i18n.json")
APP_JS_PATH = os.path.join(PUBLIC_DIR, "app.js")

with open(HUB_PATH, encoding="utf-8") as f:
    HUB = json.load(f)

HERO_BY_CN = {h["name"]["zh"]: h for h in HUB["shikigami"]}

# Extract existing SECRET_ZONE_CHAMPIONS, SECRET_ZONE_BONDLINGS, and SECRET_ZONE_YOTO verbatim via Node
# (with idempotent fallback to public/data/secret_zones_i18n.json once inline block is moved out of app.js)
EXISTING_JSON_PATH = os.path.join(PUBLIC_DIR, "data", "secret_zones_i18n.json")
EXTRACT_JS = r"""
import fs from 'node:fs';
const appPath = process.argv[1];
const existingJsonPath = process.argv[2];
const src = fs.readFileSync(appPath, 'utf8');
const start = src.indexOf('const SECRET_ZONE_CHAMPIONS =');
const end = src.indexOf('function buildSecretZoneSummaryText');
if (start >= 0 && end > start) {
  const snippet = src.slice(start, end) + '\nconsole.log(JSON.stringify({ champions: SECRET_ZONE_CHAMPIONS, bondlings: SECRET_ZONE_BONDLINGS, yoto: SECRET_ZONE_YOTO }));';
  eval(snippet);
} else if (fs.existsSync(existingJsonPath)) {
  const parsed = JSON.parse(fs.readFileSync(existingJsonPath, 'utf8'));
  const yotoZone = (parsed.zones || []).find((z) => z.key === 'yoto');
  const yorimitsu = yotoZone.modes[0].stages[0].team.champion_setup;
  const seimei = yotoZone.modes[1].stages[0].team.champion_setup;
  const soul_edge = yotoZone.modes[0].stages[0].team.bondling_setup;
  const tomb_guard = yotoZone.modes[1].stages[0].team.bondling_setup;
  console.log(JSON.stringify({
    champions: { yorimitsu, seimei },
    bondlings: { soul_edge, tomb_guard },
    yoto: { boss_avatar: yotoZone.boss_avatar, rules: yotoZone.rules, modes: yotoZone.modes },
  }));
} else {
  throw new Error('Could not locate SECRET_ZONE_YOTO block or existing secret_zones_i18n.json');
}
"""

res = subprocess.run(
    ["node", "--input-type=module", "-e", EXTRACT_JS, APP_JS_PATH, EXISTING_JSON_PATH],
    capture_output=True,
    text=True,
    encoding="utf-8",
    check=True,
)
EXTRACTED = json.loads(res.stdout.strip())
CHAMPIONS = EXTRACTED["champions"]
BONDLINGS = EXTRACTED["bondlings"]

# Add two extra authentic bondlings from existing local-assets/bondling_icons/
BONDLINGS["azure_basan"] = {
    "icon_url": "/local-assets/bondling_icons/azure_basan.png",
    "name": {"vi": "Khế Linh Hỏa Linh", "en": "Azure Basan Bondling", "zh": "火灵契灵"},
    "imprint_note": {
        "vi": "Bổ sung Quỷ Hỏa đầu hồi & giảm áp lực thiếu lửa khi gặp cơ chế hút/trừ Quỷ Hỏa ở Thanh Đăng, Liêm Dứu",
        "en": "Supplies extra starting Orbs per wave to counter Orb-drain mechanics in Aoandon and Kamaitachi zones",
        "zh": "开局额外供火，稳固应对青行灯吸火与镰鼬扣火机制",
    },
}
BONDLINGS["seductress"] = {
    "icon_url": "/local-assets/bondling_icons/seductress.png",
    "name": {"vi": "Khế Linh Châm Nữ", "en": "Seductress Bondling", "zh": "针女契灵"},
    "imprint_note": {
        "vi": "Khuếch đại sát thương đa đoạn cho Quý, Thiên Chiếu, Tu Tá Chi Nam và Hắc Đồng Tử ở Tầng 8–10",
        "en": "Boosts multi-hit burst output for Shiki, Amaterasu, Susanoo, and Kuro on Floors 8–10",
        "zh": "强化季、天照、须佐之男与黑童子在8～10层的多段爆发斩杀线",
    },
}

S = {
    "shadow": "/local-assets/soul_icons/shadow.png",
    "nightwing": "/cdn-img/suit/300004.png",
    "odokuro": "/local-assets/soul_icons/odokuro.png",
    "azure": "/local-assets/soul_icons/azure_basan.png",
    "sea_moon": "/local-assets/soul_icons/sea_moon.png",
    "possessor": "/local-assets/soul_icons/possessor.png",
    "watcher": "/local-assets/soul_icons/watcher.png",
    "kyokotsu": "/local-assets/soul_icons/kyokotsu.png",
    "songstress": "/local-assets/soul_icons/songstress.png",
    "seductress": "/local-assets/soul_icons/seductress.png",
    "sea_sprite": "/local-assets/soul_icons/sea_sprite.png",
    "tomb_guard": "/local-assets/soul_icons/tomb_guard.png",
    "fortune_cat": "/local-assets/soul_icons/fortune_cat.png",
    "wispzoa": "/local-assets/soul_icons/wispzoa.png",
    "nuribotoke": "/local-assets/soul_icons/nuribotoke.png",
}


def member(slot_num, cn_key, four_icons, two_icons, souls, stats, skill_lock, note, is_green_mark=False, custom_name=None):
    assert cn_key in HERO_BY_CN, f"Unknown Shikigami cn_key: {cn_key}"
    h = HERO_BY_CN[cn_key]
    return {
        "slot_num": slot_num,
        "is_green_mark": is_green_mark,
        "cn_key": cn_key,
        "name": custom_name if custom_name else h["name"],
        "four_icons": four_icons,
        "two_icons": two_icons,
        "souls": souls,
        "stats": stats,
        "skill_lock": skill_lock,
        "note": note,
    }


def make_fast_early_stage(stage_key, carry_cn="玉藻前", include_tesso=False):
    carry_is_tama = carry_cn == "玉藻前"
    carry_m = member(
        1,
        carry_cn,
        [S["shadow"]],
        [S["odokuro"]],
        {"vi": "Phá Thế + Hoang Khô Lâu", "en": "Shadow + Odokuro", "zh": "破势 + 荒骷髅"},
        {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"},
        {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术（三技能）"},
        {
            "vi": "100% Chí Mạng, Tốc > 195, 1 chiêu dọn gọn từng hồi không tốn hoạt ảnh thừa",
            "en": "100% CRIT, SPD > 195, one-shots each wave with minimal animation frames",
            "zh": "满暴，速度 > 195，单段快动画一波清场",
        },
        is_green_mark=True,
    )
    orb_m = (
        member(
            2,
            "铁鼠",
            [S["azure"]],
            [],
            {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
            {"vi": "Tốc gốc (Không đeo tốc)", "en": "Base SPD", "zh": "沉底原速"},
            {"vi": "Đứng sân cộng Vàng & Lửa", "en": "Passive Gold & Orbs", "zh": "站场加金币与供火"},
            {
                "vi": "Tốc < 125, vừa cấp Quỷ Hỏa đầu trận vừa tăng +8% Vàng thưởng phó bản",
                "en": "SPD < 125, grants starting Orbs plus +8% bonus Coin drop",
                "zh": "速度 < 125，开局供火并额外提升8%金币收益",
            },
        )
        if include_tesso
        else member(
            2,
            "座敷童子",
            [S["azure"]],
            [],
            {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
            {"vi": "Tùy ý (Không đeo tốc)", "en": "Any (Base SPD)", "zh": "任意（沉底原速）"},
            {"vi": "Nội tại cấp Quỷ Hỏa", "en": "Passive Orbs", "zh": "被动供火"},
            {
                "vi": "Tốc < 125, cấp đủ 8 Quỷ Hỏa cho cả 3 hồi mà không cần tới lượt",
                "en": "SPD < 125, supplies full 8 Orbs across all 3 waves without acting",
                "zh": "速度 < 125，开局满火直秒三波无需出手",
            },
        )
    )
    fodder = [
        member(
            3,
            "山兔",
            ["BROKEN"],
            [],
            {"vi": "Tháo trống ngự hồn", "en": "No Souls Equipped", "zh": "空御魂"},
            {"vi": "Không đeo ngự", "en": "Unequipped", "zh": "白板"},
            {"vi": "Khóa Đánh thường", "en": "Lock Basic Attack", "zh": "锁普攻"},
            {
                "vi": "Phôi trống ngự cắt 0.3s–0.5s biểu tượng đầu trận",
                "en": "Empty fodder slot shaves 0.3s–0.5s start-of-battle Soul popup",
                "zh": "空御魂白板省去开场御魂弹窗耗时",
            },
            custom_name={"vi": "Sơn Thố (Phôi trống ngự)", "en": "Yamausagi (Empty Slot)", "zh": "山兔（空御魂狗粮）"},
        ),
        member(
            4,
            "三尾狐",
            ["BROKEN"],
            [],
            {"vi": "Tháo trống ngự hồn", "en": "No Souls Equipped", "zh": "空御魂"},
            {"vi": "Không đeo ngự", "en": "Unequipped", "zh": "白板"},
            {"vi": "Khóa Đánh thường", "en": "Lock Basic Attack", "zh": "锁普攻"},
            {
                "vi": "Không mang ngự hồn để tối ưu từng phần mười giây",
                "en": "Leave unequipped to save precious tenths of a second",
                "zh": "不穿御魂压缩前6层通关秒数",
            },
            custom_name={"vi": "Tam Vĩ Hồ (Phôi trống ngự)", "en": "Mio (Empty Slot)", "zh": "三尾狐（空御魂狗粮）"},
        ),
        member(
            5,
            "丑时之女",
            ["BROKEN"],
            [],
            {"vi": "Tháo trống ngự hồn", "en": "No Souls Equipped", "zh": "空御魂"},
            {"vi": "Không đeo ngự", "en": "Unequipped", "zh": "白板"},
            {"vi": "Khóa Đánh thường", "en": "Lock Basic Attack", "zh": "锁普攻"},
            {
                "vi": "Tốc < 120, đứng đội hình đủ 5 vị trí không tốn lượt",
                "en": "SPD < 120, passive filler slot that never takes a turn",
                "zh": "速度 < 120，凑齐五人站位无需行动",
            },
            custom_name={"vi": "Phôi R/N Trống Ngự", "en": "Empty Fodder Slot", "zh": "任意空御魂白板"},
        ),
    ]
    c_vi = "Ngọc Tảo Tiền" if carry_is_tama else "Thiên Chiếu"
    c_en = "Tamamonomae" if carry_is_tama else "Amaterasu"
    c_zh = "玉藻前" if carry_is_tama else "天照"
    orb_vi = "Thiết Thử" if include_tesso else "Tọa Phu Đồng Tử"
    orb_en = "Tesso" if include_tesso else "Zashiki"
    orb_zh = "铁鼠" if include_tesso else "座敷童子"
    return {
        "stage_key": stage_key,
        "floor_badge": {"vi": "Tầng 1 – 6", "en": "Floors 1 – 6", "zh": "第 1 ～ 6 层"},
        "time_badge": {"vi": "6s – 8s / tầng", "en": "6s – 8s / floor", "zh": "6秒 – 8秒 / 层"},
        "mechanic_note": {
            "vi": f"Tầng 1 – 6 máu quái rất mỏng và cơ chế đặc thù chưa kích hoạt gắt: dùng 1 chủ lực {c_vi} tốc > 195 kèm 3 phôi tháo sạch ngự hồn để lướt qua mỗi tầng trong 6–8 giây.",
            "en": f"Floors 1–6 have very low HP before late-floor gimmicks ramp up: run solo {c_en} (> 195 SPD) with 3 unequipped fodder slots for 6–8s clears.",
            "zh": f"1～6层怪物血量极薄且高难词缀尚未强化：单核195+速{c_zh}搭配3名空御魂白板，6～8秒极速平推。",
        },
        "team": {
            "score_badge": {"vi": "Tự động • 6–8s/tầng", "en": "Full Auto • 6–8s/floor", "zh": "全自动 · 6–8秒/层"},
            "title": {
                "vi": f"[TẦNG 1 – 6] {c_vi} Tốc > 195 Đơn Hạt Dọn 1 Lượt + {orb_vi} Hỏa Linh + 3 Phôi Trống Ngự",
                "en": f"[FLOORS 1 – 6] {c_en} > 195 SPD 1-Turn Sweep + {orb_en} Azure Basan + 3 Empty Slots",
                "zh": f"【1～6层】195+速{c_zh}单核一波流 + 火灵{orb_zh} + 三白板省动画",
            },
            "speed_axis": {
                "vi": f"{c_vi} (>195) > Nguyên Lại Quang (142) > {orb_vi} (<125) > 3 Phôi Không Ngự (<120)",
                "en": f"{c_en} (>195) > Yorimitsu (142) > {orb_en} (<125) > 3 Empty Fodder (<120)",
                "zh": f"{c_zh} (>195速) > 源赖光 (142) > {orb_zh} (<125) > 三白板 (<120)",
            },
            "champion_setup": CHAMPIONS["yorimitsu"],
            "bondling_setup": BONDLINGS["seductress"],
            "battle_steps": {
                "vi": [
                    f"Tầng 1 – 6 bật Tự Động hoàn toàn: {c_vi} ra chiêu 1 lần mỗi hồi dọn sạch P1 – P2 – P3.",
                    "Tháo trắng toàn bộ ngự hồn của 3 vị trí phôi để bỏ qua hoạt ảnh kích ngự đầu trận.",
                    "Sang Tầng 7 chuyển sang Preset Tầng 7 – 10 bên cạnh để khắc chế cơ chế Boss tầng cao.",
                ],
                "en": [
                    f"Full Auto across Floors 1–6: {c_en} clears Waves 1–3 in one cast each.",
                    "Keep all 3 filler units completely unequipped (0 Souls) to skip start-of-wave Soul animations.",
                    "Switch to the Floors 7–10 preset starting at Floor 7 to counter high-floor boss mechanics.",
                ],
                "zh": [
                    f"1～6层全程全自动：{c_zh}每波一次出手直接秒杀P1至P3。",
                    "三名陪跑白板务必卸空全部御魂，省去开场御魂图标结算动画。",
                    "进入第7层后切换至7～10层主力预设应对高层机制。",
                ],
            },
            "members": [carry_m, orb_m, *fodder],
        },
    }


YOTO_ZONE = {
    "key": "yoto",
    "order": 1,
    "kind": "speedrun",
    "boss_cn": "妖刀姬",
    "boss_heroid": 269,
    "boss_avatar": "/cdn-img/shishen/269.png",
    "est_time": {"vi": "~1p20s", "en": "~1m20s", "zh": "~1分20秒"},
    "short_name": {"vi": "Yêu Đao Cơ", "en": "Yoto Hime", "zh": "妖刀之秘籍"},
    "title": {
        "vi": "Yêu Đao Chi Bí Tịch — Tầng 1 – 10 (Chuẩn Bản Global)",
        "en": "Yoto's Blade Secret — Floors 1–10 Speedrun (Global Ready)",
        "zh": "妖刀之秘籍 — 1～10层秘闻竞速攻略（国际服通用）",
    },
    "desc": {
        "vi": "Khắc chế phản sát thương 30% & Kính Cơ tầng cao bằng Thiên Chiếu tốc cao kết hợp SP Tửu Thôn giảm phản đòn, Khế Linh Thế Hồn và chủ lực dứt điểm chuẩn máy chủ Quốc Tế.",
        "en": "Counters 30% damage reflection & Mirror Lady spikes using high-SPD Amaterasu, Demoniac Shuten mitigation, Soul Edge Bondling, and Global-available finishers.",
        "zh": "针对30%伤害反弹与高层镜姬调轴，采用高配速天照配合鬼王酒吞减伤与薙魂契灵，100%适配国际服式神池。",
    },
    "gimmick_tag": {"vi": "Phản Đòn 30% & Kính Cơ", "en": "30% Reflect & Mirror Lady", "zh": "30%反伤 · 镜姬"},
    "search_aliases": "yeu dao co yoto hime yotohime blade secret phan don kinh co",
    "rules": EXTRACTED["yoto"]["rules"],
    "modes": EXTRACTED["yoto"]["modes"],
}

OTHER_ZONES = [
    # 2. MOMIJI
    {
        "key": "momiji",
        "order": 2,
        "kind": "speedrun",
        "boss_cn": "鬼女红叶",
        "boss_heroid": 231,
        "boss_avatar": "/cdn-img/shishen/231.png",
        "est_time": {"vi": "~1p15s", "en": "~1m15s", "zh": "~1分15秒"},
        "short_name": {"vi": "Quỷ Nữ Hồng Diệp", "en": "Momiji", "zh": "红叶的羁绊"},
        "title": {
            "vi": "Hồng Diệp Chi Kỷ Bạn — Tầng 1 – 10 (Chuẩn Bản Global)",
            "en": "Momiji's Bond — Floors 1–10 Speedrun (Global Ready)",
            "zh": "红叶的羁绊 — 1～10层秘闻竞速攻略（国际服通用）",
        },
        "desc": {
            "vi": "Xà Ma tầng cao đánh cắp lượng lớn Chí Mạng kèm Sò liên kết & Tửu Thôn phản kích: sử dụng Quý (không cần Chí Mạng) kết hợp Thiên Chiếu + Tu Tá Chi Nam xuyên Sò dọn gọn trong 1 lượt.",
            "en": "High-floor Serpent Fiends steal massive CRIT alongside Shouzu's link & Shuten counters: pair 0-CRIT Shiki with Amaterasu & Susanoo to bypass CRIT theft cleanly.",
            "zh": "高层蛇魔大幅偷取暴击并伴随椒图连线与酒吞反击：利用无视暴击面板的季搭配天照与须佐之男单点突破，一轮清场。",
        },
        "gimmick_tag": {"vi": "Cướp Chí Mạng & Sò Liên Kết", "en": "CRIT Steal & Link", "zh": "偷取暴击 · 椒图连线"},
        "search_aliases": "quy nu hong diep momiji bond cuop chi mang",
        "rules": [
            {
                "vi": "Khắc chế Xà Ma cướp Chí Mạng ở Tầng 8 – 10: Quý luôn tất bạo nhờ nội tại mà không cần chỉ số Chí Mạng, hoặc đắp dư Chí Mạng ~115% cho chủ lực nếu không dùng Quý.",
                "en": "Counter CRIT-steal on Floors 8–10: Shiki guarantees critical strikes via her passive with 0% CRIT stat, or overcap your carry's CRIT to ~115%.",
                "zh": "无视8～10层蛇魔偷暴击：季依靠自身机制无需暴击面板稳定输出；若使用常规暴击主C可将暴击堆至115%防偷。",
            },
            {
                "vi": "Xuyên dây Sò ở P3 Tầng 9 – 10: Đặt Thiên Chiếu có Tấn Công cao nhất đội để quét bay quái phụ, sau đó Tu Tá Chi Nam giật Thiên Uy khóa thẳng Hồng Diệp và Tửu Thôn.",
                "en": "Break Shouzu's link on Wave 3 (Floors 9–10): Keep Amaterasu at highest ATK to clear minions first, letting Susanoo focus all 6 lightning strikes onto Momiji.",
                "zh": "击穿9～10层P3椒图连线：天照保持全队最高攻先手清杂，随后须佐之男天威集中6段雷击直接斩杀红叶与酒吞。",
            },
            {
                "vi": "Tầng 1 – 6 dùng Ngọc Tảo Tiền + 3 phôi trống ngự để rút ngắn tối đa thời gian trước khi Xà Ma xuất hiện ở tầng cao.",
                "en": "Use Tamamonomae + 3 unequipped fodder units on Floors 1–6 to shave seconds before Serpent Fiends appear on upper floors.",
                "zh": "1～6层尚无高层蛇魔干扰，直接采用玉藻前单核配三白板极速推进。",
            },
        ],
        "modes": [
            {
                "mode_key": "momiji_top100",
                "badge": {"vi": "~1p12s – 1p25s • Top 100", "en": "~1m12s – 1m25s • Top 100", "zh": "~1分12秒 – 1分25秒 · 稳前百"},
                "title": {
                    "vi": "Phương Án 1: Quý Không Cần Chí Mạng + Thiên Chiếu + Tu Tá (2 Preset)",
                    "en": "Tier 1: Zero-CRIT Shiki + Amaterasu + Susanoo Auto (2 Presets)",
                    "zh": "方案一：无视偷暴季 + 天照 + 须佐全自动冲榜流",
                },
                "subtitle": {
                    "vi": "Miễn nhiễm hoàn toàn cơ chế cướp Chí Mạng tầng cao, tự động 100% từ Tầng 1 đến Tầng 10",
                    "en": "Completely immune to late-floor CRIT theft, 100% Full Auto across all 10 floors",
                    "zh": "彻底无视蛇魔偷取暴击机制，全程挂机稳定冲前百",
                },
                "stages": [
                    make_fast_early_stage("momiji_f1_6", "玉藻前"),
                    {
                        "stage_key": "momiji_f7_10",
                        "floor_badge": {"vi": "Tầng 7 – 10 (Trọng tâm)", "en": "Floors 7 – 10 (Core)", "zh": "第 7 ～ 10 层（核心）"},
                        "time_badge": {"vi": "10s – 13s / tầng", "en": "10s – 13s / floor", "zh": "10秒 – 13秒 / 层"},
                        "mechanic_note": {
                            "vi": "Quý đi trước rải Tứ Thời Chi Khâu đè máu toàn sân bất chấp bị cướp Chí Mạng; Thiên Chiếu quét bồi và Tu Tá Chi Nam kết liễu Hồng Diệp.",
                            "en": "Shiki opens with Four Seasons AoE unaffected by CRIT theft, Amaterasu follows up, and Susanoo executes Momiji.",
                            "zh": "季先手群体压血无视偷暴，天照联动追击清场，须佐之男天威收割红叶本体。",
                        },
                        "team": {
                            "score_badge": {"vi": "Khắc Chế Cứng • Top 100", "en": "Hard Counter • Top 100", "zh": "机制克制 · 稳进前百"},
                            "title": {
                                "vi": "[TẦNG 7 – 10] Quý 0% Chí Mạng + Thiên Chiếu + Tu Tá Chi Nam + Nhân Phiên + Bất Kiến Nhạc",
                                "en": "[FLOORS 7 – 10] 0-CRIT Shiki + Amaterasu + Susanoo + Inaba Kaguya + Fukengaku",
                                "zh": "【7～10层】零暴季 + 天照 + 须佐之男 + 因幡 + 不见岳",
                            },
                            "speed_axis": {
                                "vi": "Quý (>215) > Thiên Chiếu (>205, Công cao nhất) > Tu Tá Chi Nam (>190) > Nguyên Lại Quang (142) > Nhân Phiên Huy Dạ Cơ (<135) > Bất Kiến Nhạc (<130)",
                                "en": "Shiki (>215) > Amaterasu (>205, Highest ATK) > Susanoo (>190) > Yorimitsu (142) > Inaba Kaguya (<135) > Fukengaku (<130)",
                                "zh": "季 (>215速) > 天照 (>205速，全队最高攻) > 须佐之男 (>190速) > 源赖光 (142) > 因幡辉夜姬 (<135) > 不见岳 (<130)",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu"],
                            "bondling_setup": BONDLINGS["seductress"],
                            "battle_steps": {
                                "vi": [
                                    "Bật Tự Động hoàn toàn: Quý ra chiêu đè máu không sợ mất Chí Mạng, Thiên Chiếu quét dọn quái phụ và nhại sát thương.",
                                    "Tu Tá Chi Nam đi thứ 3 tự động khóa thẳng Quỷ Nữ Hồng Diệp dứt điểm trong đúng 1 lượt.",
                                    "Chú ý giữ Tấn Công của Thiên Chiếu cao hơn Quý và Tu Tá Chi Nam để kích chuẩn nội tại Thần Quang.",
                                ],
                                "en": [
                                    "Full Auto: Shiki deals heavy AoE damage with 0% CRIT needed, followed by Amaterasu sweeping minions.",
                                    "Susanoo acts 3rd and automatically focuses Momiji for an instant 1-turn finish.",
                                    "Keep Amaterasu's total ATK higher than both Shiki and Susanoo so Divine Light copies properly.",
                                ],
                                "zh": [
                                    "全程全自动：季无视偷暴压低敌方全体血线，天照群攻清掉小怪并触发神光复制。",
                                    "须佐之男三号位出手直接锁定鬼女红叶完成单点斩杀。",
                                    "注意调整面板使天照总攻击高于季与须佐之男，确保天照复制机制正确生效。",
                                ],
                            },
                            "members": [
                                member(
                                    1,
                                    "季",
                                    [S["tomb_guard"], S["possessor"]],
                                    [S["songstress"]],
                                    {"vi": "Trấn Mộ Thú / Ẩn Niệm + Ca Cơ", "en": "Tomb Guard / Possessor + Songstress", "zh": "镇墓兽 / 隐念 + 歌姬"},
                                    {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"},
                                    {"vi": "Tự động", "en": "Full Auto", "zh": "自动妖术"},
                                    {
                                        "vi": "0% Chí Mạng, dồn tối đa Công & ST Chí Mạng, Tốc > 215",
                                        "en": "0% CRIT needed, maximize ATK & CRIT DMG, SPD > 215",
                                        "zh": "零暴击面板，极限堆攻击与暴伤，速度 > 215",
                                    },
                                ),
                                member(
                                    2,
                                    "天照",
                                    [S["sea_moon"]],
                                    [S["odokuro"]],
                                    {"vi": "Hải Nguyệt Hỏa Ngọc + Hoang Khô Lâu", "en": "Sea Moon + Odokuro", "zh": "海月火玉 + 荒骷髅"},
                                    {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"},
                                    {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术（三技能）"},
                                    {
                                        "vi": "Công cao nhất toàn đội, Chí Mạng ~110%+, Tốc > 205",
                                        "en": "Highest ATK on team, ~110%+ CRIT buffer, SPD > 205",
                                        "zh": "全队最高攻击，暴击可堆110%+防偷，速度 > 205",
                                    },
                                    is_green_mark=True,
                                ),
                                member(
                                    3,
                                    "须佐之男",
                                    [S["watcher"]],
                                    [S["odokuro"]],
                                    {"vi": "Tâm Nhãn + Hoang Khô Lâu", "en": "Watcher + Odokuro", "zh": "心眼 + 荒骷髅"},
                                    {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"},
                                    {"vi": "Tự động (Thiên Uy)", "en": "Auto (Skill 3)", "zh": "自动妖术（天威）"},
                                    {
                                        "vi": "100%+ Chí Mạng, Tốc > 190, thu dọn Hồng Diệp & Tửu Thôn",
                                        "en": "100%+ CRIT, SPD > 190, finishes Momiji & Shuten",
                                        "zh": "满暴，速度 > 190，收尾斩杀红叶与酒吞",
                                    },
                                ),
                                member(
                                    4,
                                    "因幡辉夜姬",
                                    [S["azure"]],
                                    [],
                                    {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                                    {"vi": "Công / Công / ST Chí Mạng", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                                    {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"},
                                    {
                                        "vi": "ST Chí Mạng tối đa (>280%), Tốc < 135 cấp Nguyện Lực",
                                        "en": "Max CRIT DMG (>280%), SPD < 135 for Wish Power",
                                        "zh": "极限暴伤（>280%），速度 < 135 供愿力",
                                    },
                                ),
                                member(
                                    5,
                                    "不见岳",
                                    ["BROKEN"],
                                    [],
                                    {"vi": "Ngự lẻ Phòng Thủ cao nhất", "en": "Broken Max DEF", "zh": "散件极限防御"},
                                    {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"},
                                    {"vi": "Đứng sân buff Công", "en": "Passive ATK Aura", "zh": "站场被动增伤"},
                                    {
                                        "vi": "Dồn tối đa Phòng Thủ (>2.200), Tốc < 130 không cần tới lượt",
                                        "en": "Maximize DEF (>2,200), SPD < 130 passive aura",
                                        "zh": "极限防御（>2200），速度 < 130 站场增伤",
                                    },
                                ),
                            ],
                        },
                    },
                ],
            },
            {
                "mode_key": "momiji_f2p",
                "badge": {"vi": "~2p10s • Bình Dân Ổn Định", "en": "~2m10s • F2P Stable", "zh": "~2分10秒 · 平民稳过拿勾玉"},
                "title": {
                    "vi": "Phương Án 2: Lộc Minh + Thanh Cơ Đóng Băng Ăn Trọn Câu Ngọc",
                    "en": "Tier 2: Warden Otakemaru + Kiyohime Freeze Safe Clear",
                    "zh": "方案二：麓丸 + 清姬控场稳拿十层勾玉低保",
                },
                "subtitle": {
                    "vi": "Dành cho người thiếu Thiên Chiếu / Quý: khóa cứng quái phụ và phá giáp xuyên dây Sò cực an toàn",
                    "en": "Budget lineup if missing Amaterasu or Shiki: freezes minions solid while shredding DEF",
                    "zh": "缺少天照或季时的平民首选：冻住全场无惧反击与偷暴",
                },
                "stages": [
                    {
                        "stage_key": "momiji_f2p_8_10",
                        "floor_badge": {"vi": "Tầng 7 – 10 (Bình dân)", "en": "Floors 7 – 10 (Budget)", "zh": "第 7 ～ 10 层（平民稳过）"},
                        "time_badge": {"vi": "20s – 28s / tầng", "en": "20s – 28s / floor", "zh": "20秒 – 28秒 / 层"},
                        "mechanic_note": {
                            "vi": "Thanh Cơ Tuyết U Hồn đóng băng + trừ Thủ về 0 giúp Lộc Minh Đại Nhạc Hoàn đè sóng sát thương bất chấp bị giảm Chí Mạng.",
                            "en": "Snow Spirit Kiyohime freezes waves and shreds DEF to 0 so Warden Otakemaru clears reliably even under CRIT debuffs.",
                            "zh": "雪幽魂清姬冰冻控场并扒光防御，配合麓铭大岳丸稳定清场。",
                        },
                        "team": {
                            "score_badge": {"vi": "Dễ Build • 100% Ổn Định", "en": "Easy Build • 100% Safe", "zh": "低门槛 · 零翻车"},
                            "title": {
                                "vi": "[BÌNH DÂN TẦNG 7 – 10] Truy Nguyệt + Thanh Cơ + Sửu Thời + Quỷ Vương Tửu + Lộc Minh Đại Nhạc Hoàn",
                                "en": "[BUDGET FLOORS 7 – 10] Oitsuki + Kiyohime + Ushi no Toki + Demoniac Shuten + Warden Otakemaru",
                                "zh": "【平民7～10层】追月神 + 清姬 + 丑女 + 鬼吞 + 麓铭大岳丸",
                            },
                            "speed_axis": {
                                "vi": "Truy Nguyệt Thần (>200) > Quỷ Vương Tửu Thôn (>190) > Thanh Cơ (>185) > Sửu Thời Chi Nữ (>165) > An Bội Tình Minh (128) > Lộc Minh Đại Nhạc Hoàn (>125)",
                                "en": "Oitsuki (>200) > Demoniac Shuten (>190) > Kiyohime (>185) > Ushi no Toki (>165) > Seimei (128) > Warden Otakemaru (>125)",
                                "zh": "追月神 (>200) > 鬼王酒吞 (>190) > 清姬 (>185) > 丑时之女 (>165) > 晴明 (128) > 麓铭大岳丸 (>125)",
                            },
                            "champion_setup": CHAMPIONS["seimei"],
                            "bondling_setup": BONDLINGS["tomb_guard"],
                            "battle_steps": {
                                "vi": [
                                    "Bật Tự Động: Truy Nguyệt cấp lửa, SP Tửu đẩy lùi quái, Thanh Cơ phun độc đóng băng toàn sân.",
                                    "Sửu Thời cắm hình nhân lên Hồng Diệp giúp Lộc Minh giội sát thương lan xuyên hình nhân hạ Boss nhanh gấp đôi.",
                                ],
                                "en": [
                                    "Full Auto: Oitsuki supplies Orbs, Demoniac Shuten pushes enemies back, and Kiyohime freezes the wave.",
                                    "Ushi no Toki links her doll to Momiji so Warden Otakemaru's AoE melts the boss twice as fast.",
                                ],
                                "zh": [
                                    "全程挂自动：追月供火、鬼吞推条增伤，清姬喷毒冰冻控住全场。",
                                    "丑女连线红叶本体，麓铭大岳丸群攻隔山打牛迅速击杀主怪。",
                                ],
                            },
                            "members": [
                                member(1, "追月神", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Tốc / Máu% / Máu%", "en": "SPD / HP% / HP%", "zh": "速 / 生 / 生"}, {"vi": "Tự động", "en": "Auto", "zh": "自动妖术"}, {"vi": "Tốc > 200, cấp lửa đầu trận", "en": "SPD > 200, smooth Orb supply", "zh": "速度 > 200，稳定供火"}),
                                member(2, "鬼王酒吞童子", [S["fortune_cat"]], [], {"vi": "Chiêu Tài Miêu", "en": "Fortune Cat", "zh": "招财猫"}, {"vi": "Tốc / Công% / Công%", "en": "SPD / ATK% / ATK%", "zh": "速 / 攻 / 攻"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "Tốc > 190, đẩy thanh hành động & tăng sát thương", "en": "SPD > 190, enemy pushback & DMG boost", "zh": "速度 > 190，推条加增伤"}),
                                member(3, "清姬", [S["sea_sprite"]], [S["songstress"]], {"vi": "Tuyết U Hồn / Bạng Tinh", "en": "Snow Spirit / Sea Sprite", "zh": "雪幽魂 / 蚌精"}, {"vi": "Tốc / Chính Xác / Máu%", "en": "SPD / EFF HIT / HP%", "zh": "速 / 命 / 生"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "Tốc > 185, Chính Xác cao để khóa cứng quái phụ", "en": "SPD > 185, stack Effect Hit for AoE control", "zh": "速度 > 185，高命中控场破防"}),
                                member(4, "丑时之女", [S["kyokotsu"]], [S["odokuro"]], {"vi": "Cuồng Cốt + Hoang Khô Lâu", "en": "Kyokotsu + Odokuro", "zh": "狂骨 + 荒骷髅"}, {"vi": "Tốc / Chính Xác / Máu%", "en": "SPD / EFF HIT / HP%", "zh": "速 / 命 / 生"}, {"vi": "Tự động cắm hình nhân", "en": "Auto Doll", "zh": "自动连线"}, {"vi": "Tốc > 165, khuếch đại sát thương lên Boss", "en": "SPD > 165, amplifies burst onto Momiji", "zh": "速度 > 165，放大主怪承伤"}),
                                member(5, "麓铭大岳丸", [S["kyokotsu"]], [S["odokuro"]], {"vi": "Cuồng Cốt + Hoang Khô Lâu", "en": "Kyokotsu + Odokuro", "zh": "狂骨 + 荒骷髅"}, {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "Chí Mạng ~110%, Tốc > 125, hạ 3 mục tiêu hóa Quy Ảnh bất tử", "en": "~110% CRIT, SPD > 125, transforms after 3 KOs", "zh": "暴击堆高防偷，速度 > 125，变身归骸稳过"}, is_green_mark=True),
                            ],
                        }
                    }
                ],
            },
        ],
    },
    # 3. KAPPA
    {
        "key": "kappa",
        "order": 3,
        "kind": "speedrun",
        "boss_cn": "河童",
        "boss_heroid": 209,
        "boss_avatar": "/cdn-img/shishen/209.png",
        "est_time": {"vi": "~55s – 1p08s", "en": "~55s – 1m08s", "zh": "~55秒 – 1分08秒"},
        "short_name": {"vi": "Hà Đồng", "en": "Kappa", "zh": "河畔童谣"},
        "title": {
            "vi": "Hà Bạn Đồng Dao — Tầng 1 – 10 (Chuẩn Bản Global)",
            "en": "Riverside Nursery Rhyme — Floors 1–10 Speedrun (Global Ready)",
            "zh": "河畔童谣 — 1～10层秘闻竞速攻略（国际服通用）",
        },
        "desc": {
            "vi": "Phó bản Đua Tốc nhanh và mềm nhất chu kỳ tuần: chỉ giảm giới hạn HP tối đa mà không có khiên bất tử hay Kính Cơ dày, cực dễ đạt mốc dưới 1 phút 05 giây.",
            "en": "Fastest and softest weekly Speedrun zone: reduces max HP cap without invincibility shields or heavy Mirror Lady traps, enabling sub-65s total clears.",
            "zh": "周常竞速中血量最薄、最易冲榜的副本：仅降低生命上限而无锁血与密集镜姬，极易打进1分05秒以内。",
        },
        "gimmick_tag": {"vi": "Giảm Máu Tối Đa • Dễ Đua Tốc Nhất", "en": "Max HP Cut • Fastest Zone", "zh": "降生命上限 · 最快冲榜本"},
        "search_aliases": "ha dong kappa ha ban dong dao riverside nursery rhyme",
        "rules": [
            {
                "vi": "Không cần mang tướng bảo kê ở Hà Đồng: Máu quái Tầng 7 – 10 rất mỏng, dồn toàn lực sát thương AOE 1 lượt là quái chưa kịp ra chiêu đã bay màu.",
                "en": "Zero sustain needed in Kappa's zone: Floor 7–10 HP pools are low enough for pure 1-turn AoE burst before enemies ever act.",
                "zh": "无需携带盾奶保护：7～10层怪物血量偏低，纯增伤一波流即可在敌方出手前结束战斗。",
            },
            {
                "vi": "Tầng 1 – 6 dùng Ngọc Tảo Tiền + Thiết Thử Hỏa Linh + 3 phôi trống ngự để vừa đua tốc 6s/tầng vừa gom thêm vàng.",
                "en": "Run Tamamonomae + Azure Basan Tesso + 3 empty fodder on Floors 1–6 for 6s clears plus bonus Coins.",
                "zh": "1～6层采用玉藻前 + 火灵铁鼠 + 三白板，6秒一层兼顾金币加成。",
            },
            {
                "vi": "Đua hạng ngày đầu tuần: Vì rất nhiều người đạt mốc ~58s – 65s ở phó bản Hà Đồng, hoàn thành càng sớm thứ hạng Top 100 càng chắc chắn.",
                "en": "Submit early on Monday reset: Since many players tie around 58s–65s in Kappa's zone, earlier completion wins tie-breakers.",
                "zh": "尽早占坑冲榜：河童竞速同秒数玩家极多，周一开启后越早打完同秒排名越靠前。",
            },
        ],
        "modes": [
            {
                "mode_key": "kappa_top100",
                "badge": {"vi": "~55s – 1p08s • Top 100", "en": "~55s – 1m08s • Top 100", "zh": "~55秒 – 1分08秒 · 极速前百"},
                "title": {
                    "vi": "Phương Án 1: Thiên Chiếu + Y Tà Na Mỹ + A Tu La 1 Lượt Dọn Bàn",
                    "en": "Tier 1: Amaterasu + Izanami + Asura 1-Turn Blitz",
                    "zh": "方案一：天照 + 伊邪那美 + 阿修罗极限一轮流",
                },
                "subtitle": {
                    "vi": "Tối ưu hoạt ảnh ngắn nhất bản Global, tự động 100% không cần bấm mục tiêu",
                    "en": "Shortest total animation frames on Global, 100% hands-free Full Auto",
                    "zh": "国际服最短动画组合，全程全自动无需手点标记",
                },
                "stages": [
                    make_fast_early_stage("kappa_f1_6", "玉藻前", include_tesso=True),
                    {
                        "stage_key": "kappa_f7_10",
                        "floor_badge": {"vi": "Tầng 7 – 10 (Trọng tâm)", "en": "Floors 7 – 10 (Core)", "zh": "第 7 ～ 10 层（核心）"},
                        "time_badge": {"vi": "8s – 10s / tầng", "en": "8s – 10s / floor", "zh": "8秒 – 10秒 / 层"},
                        "mechanic_note": {
                            "vi": "Thiên Chiếu (> 215 Tốc, Công cao nhất) nổ chiêu đầu tiên và kéo A Tu La / Y Tà Na Mỹ quét sạch cả đội hình Hà Đồng ngay trước khi quái kịp hành động.",
                            "en": "Amaterasu (> 215 SPD, Highest ATK) detonates the wave and chains with Asura & Izanami before Kappa's team ever moves.",
                            "zh": "215+速最高攻天照起手轰炸并复制伤害，配合阿修罗补刀在河童行动前瞬间清场。",
                        },
                        "team": {
                            "score_badge": {"vi": "Dưới 65 Giây • Top 100", "en": "Sub-65s • Top 100", "zh": "65秒内 · 稳进前百"},
                            "title": {
                                "vi": "[TẦNG 7 – 10] Thiên Chiếu 215+ Tốc + A Tu La + Y Tà Na Mỹ + Nhân Phiên + Bất Kiến Nhạc",
                                "en": "[FLOORS 7 – 10] Amaterasu 215+ SPD + Asura + Izanami + Inaba Kaguya + Fukengaku",
                                "zh": "【7～10层】215+速天照 + 阿修罗 + 伊邪那美 + 因幡 + 不见岳",
                            },
                            "speed_axis": {
                                "vi": "Y Tà Na Mỹ (>220) > Thiên Chiếu (>215, Công cao nhất) > A Tu La (>195) > Nguyên Lại Quang (142) > Nhân Phiên Huy Dạ Cơ (<135) > Bất Kiến Nhạc (<130)",
                                "en": "Izanami (>220) > Amaterasu (>215, Highest ATK) > Asura (>195) > Yorimitsu (142) > Inaba Kaguya (<135) > Fukengaku (<130)",
                                "zh": "伊邪那美 (>220) > 天照 (>215，全队最高攻) > 阿修罗 (>195) > 源赖光 (142) > 因幡 (<135) > 不见岳 (<130)",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu"],
                            "bondling_setup": BONDLINGS["seductress"],
                            "battle_steps": {
                                "vi": [
                                    "Tầng 7 – 8 nếu Thiên Chiếu đủ sát thương 1 chiêu dọn hồi thì có thể khóa Phổ Công cho Y Tà Na Mỹ để tiết kiệm thêm 1.2s hoạt ảnh.",
                                    "Tầng 9 – 10 bật Tự Động cho toàn đội: Y Tà Na Mỹ phá giáp, Thiên Chiếu + A Tu La kết thúc trong 9–10 giây.",
                                ],
                                "en": [
                                    "On Floors 7–8, if Amaterasu solos each wave, lock Izanami on Basic Attack or drop her speed below Amaterasu to save ~1.2s.",
                                    "On Floors 9–10, run Full Auto: Izanami shreds DEF while Amaterasu + Asura wipe each floor in 9–10s.",
                                ],
                                "zh": [
                                    "7～8层若天照面板足够单秒，可将伊邪那美调至天照之后省去1.2秒施法动画。",
                                    "9～10层全员开自动妖术：那美破防 + 天照阿修罗双核9～10秒极速通关。",
                                ],
                            },
                            "members": [
                                member(1, "伊邪那美", [S["shadow"]], [S["odokuro"]], {"vi": "Phá Thế + Hoang Khô Lâu", "en": "Shadow + Odokuro", "zh": "破势 + 荒骷髅"}, {"vi": "Tốc / Công% / Chí Mạng", "en": "SPD / ATK% / CRIT", "zh": "速 / 攻 / 暴"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "Tốc > 220, rải suy yếu phá Thủ toàn sân", "en": "SPD > 220, AoE DEF shred", "zh": "速度 > 220，先手群体破防"}),
                                member(2, "天照", [S["kyokotsu"], S["sea_moon"]], [S["odokuro"]], {"vi": "Cuồng Cốt / Hải Nguyệt + Hoang Khô Lâu", "en": "Kyokotsu / Sea Moon + Odokuro", "zh": "狂骨 / 海月 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 215, Công cao nhất đội", "en": "100% CRIT, SPD > 215, Highest ATK", "zh": "满暴，速度 > 215，全队最高攻"}, is_green_mark=True),
                                member(3, "阿修罗", [S["watcher"]], [S["odokuro"]], {"vi": "Tâm Nhãn + Hoang Khô Lâu", "en": "Watcher + Odokuro", "zh": "心眼 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 195, vét sạch mục tiêu còn sót", "en": "100% CRIT, SPD > 195, cleans up survivors", "zh": "满暴，速度 > 195，收尾斩杀"}),
                                member(4, "因幡辉夜姬", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Công / Công / ST Chí Mạng", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "STCM tối đa, Tốc < 135", "en": "Max CRIT DMG, SPD < 135", "zh": "极限暴伤，速度 < 135"}),
                                member(5, "不见岳", ["BROKEN"], [], {"vi": "Ngự lẻ Phòng Thủ cao nhất", "en": "Broken Max DEF", "zh": "散件极限防御"}, {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"}, {"vi": "Đứng sân buff Công", "en": "Passive ATK Aura", "zh": "站场增伤"}, {"vi": "Thủ tối đa, Tốc < 130", "en": "Max DEF, SPD < 130", "zh": "极限防御，速度 < 130"}),
                            ],
                        },
                    },
                ],
            },
            {
                "mode_key": "kappa_f2p",
                "badge": {"vi": "~1p30s • Song Xà Tu Bình Dân", "en": "~1m30s • Budget Dual AoE", "zh": "~1分30秒 · 蛇修平民速刷"},
                "title": {
                    "vi": "Phương Án 2: Sơn Thố Kéo Tốc + A Tu La + Thần Đọa Đại Xà",
                    "en": "Tier 2: Yamausagi Pull + Asura + Fallen God Orochi",
                    "zh": "方案二：山兔拉条 + 阿修罗 + 神堕八岐大蛇",
                },
                "subtitle": {
                    "vi": "Yêu cầu ngự hồn cực nhẹ, không cần Thiên Chiếu hay Y Tà Na Mỹ vẫn qua 10 tầng mượt",
                    "en": "Low Soul requirements—clears all 10 floors smoothly without Amaterasu or Izanami",
                    "zh": "低面板要求，无天照那美同样轻松速通十层",
                },
                "stages": [
                    {
                        "stage_key": "kappa_f2p_7_10",
                        "floor_badge": {"vi": "Tầng 7 – 10 (Bình dân)", "en": "Floors 7 – 10 (Budget)", "zh": "第 7 ～ 10 层（平民速通）"},
                        "time_badge": {"vi": "12s – 15s / tầng", "en": "12s – 15s / floor", "zh": "12秒 – 15秒 / 层"},
                        "mechanic_note": {
                            "vi": "Sơn Thố kéo tốc +20% Công giúp hai chủ lực A Tu La & SP Đại Xà chỉ cần đeo giày Công% mà vẫn đi trước toàn bộ quái Hà Đồng.",
                            "en": "Yamausagi pulls & buffs +20% ATK so Asura and Fallen God Orochi can wear ATK% boots and still outspeed every wave.",
                            "zh": "山兔拉条加攻，阿修罗与SP大蛇无需穿速度鞋即可超车双波清场。",
                        },
                        "team": {
                            "score_badge": {"vi": "Không Cần Giày Tốc • Ổn Định", "en": "ATK Boots OK • Smooth", "zh": "输出攻攻暴 · 轻松拿满"},
                            "title": {
                                "vi": "[BÌNH DÂN TẦNG 7 – 10] Sơn Thố + Truy Nguyệt + A Tu La + Thần Đọa Đại Xà + Tọa Phu",
                                "en": "[BUDGET FLOORS 7 – 10] Yamausagi + Oitsuki + Asura + Fallen God Orochi + Zashiki",
                                "zh": "【平民7～10层】山兔 + 追月神 + 阿修罗 + 神堕大蛇 + 座敷童子",
                            },
                            "speed_axis": {
                                "vi": "Sơn Thố (>220) > Truy Nguyệt Thần (>175) > A Tu La (>145) > Thần Đọa Bát Kỳ Đại Xà (>138) > An Bội Tình Minh (128) > Tọa Phu Đồng Tử (<125)",
                                "en": "Yamausagi (>220) > Oitsuki (>175) > Asura (>145) > Fallen God Orochi (>138) > Seimei (128) > Zashiki (<125)",
                                "zh": "山兔 (>220) > 追月神 (>175) > 阿修罗 (>145) > 神堕大蛇 (>138) > 晴明 (128) > 座敷 (<125)",
                            },
                            "champion_setup": CHAMPIONS["seimei"],
                            "bondling_setup": BONDLINGS["azure_basan"],
                            "battle_steps": {
                                "vi": [
                                    "Sơn Thố khóa Kỹ năng 2 (Thố Vũ), Truy Nguyệt cấp lửa, A Tu La & SP Đại Xà lần lượt xả AOE dọn bàn.",
                                ],
                                "en": [
                                    "Lock Yamausagi on Skill 2 (Bunny Dance); Oitsuki buffs ATK/Orbs while Asura & Fallen God Orochi wipe the board.",
                                ],
                                "zh": [
                                    "山兔锁二技能拉条，追月供火加攻，阿修罗与神堕大蛇双波群攻清场。",
                                ],
                            },
                            "members": [
                                member(1, "山兔", [S["fortune_cat"]], [], {"vi": "Chiêu Tài Miêu", "en": "Fortune Cat", "zh": "招财猫"}, {"vi": "Tốc / Tùy ý / Tùy ý", "en": "SPD / Any / Any", "zh": "速 / 任意 / 任意"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "Tốc > 220, kéo tốc & +20% Công", "en": "SPD > 220, pull & +20% ATK", "zh": "速度 > 220，拉条加攻"}),
                                member(2, "追月神", [S["wispzoa"]], [], {"vi": "Di Niệm Hỏa", "en": "Wispzoa", "zh": "遗念火"}, {"vi": "Tốc / Máu% / Máu%", "en": "SPD / HP% / HP%", "zh": "速 / 生 / 生"}, {"vi": "Tự động", "en": "Auto", "zh": "自动妖术"}, {"vi": "Tốc > 175, buff thêm Công & Tốc", "en": "SPD > 175, extra ATK/SPD buff", "zh": "速度 > 175，增伤供火"}),
                                member(3, "阿修罗", [S["shadow"]], [S["odokuro"]], {"vi": "Phá Thế + Hoang Khô Lâu", "en": "Shadow + Odokuro", "zh": "破势 + 荒骷髅"}, {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 145", "en": "100% CRIT, SPD > 145", "zh": "满暴，速度 > 145"}, is_green_mark=True),
                                member(4, "神堕八岐大蛇", [S["watcher"]], [S["odokuro"]], {"vi": "Tâm Nhãn + Hoang Khô Lâu", "en": "Watcher + Odokuro", "zh": "心眼 + 荒骷髅"}, {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 138, dứt điểm gọn P3", "en": "100% CRIT, SPD > 138, Wave 3 finisher", "zh": "满暴，速度 > 138，收割残局"}),
                                member(5, "座敷童子", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Tùy ý", "en": "Any", "zh": "任意"}, {"vi": "Nội tại cấp lửa", "en": "Passive Orbs", "zh": "被动供火"}, {"vi": "Tốc < 125", "en": "SPD < 125", "zh": "速度 < 125"}),
                            ],
                        }
                    }
                ],
            },
        ],
    },
    # 4. AME ONNA
    {
        "key": "ame_onna",
        "order": 4,
        "kind": "speedrun",
        "boss_cn": "雨女",
        "boss_heroid": 224,
        "boss_avatar": "/cdn-img/shishen/224.png",
        "est_time": {"vi": "~1p18s", "en": "~1m18s", "zh": "~1分18秒"},
        "short_name": {"vi": "Vũ Nữ", "en": "Ame Onna", "zh": "雨女的等候"},
        "title": {
            "vi": "Vũ Nữ Đích Đẳng Hậu — Tầng 1 – 10 (Chuẩn Bản Global)",
            "en": "Ame Onna's Waiting — Floors 1–10 Speedrun (Global Ready)",
            "zh": "雨女的等候 — 1～10层秘闻竞速攻略（国际服通用）",
        },
        "desc": {
            "vi": "Giải bài toán khó nhất của Tầng 8 – 10 Vũ Nữ (bất tử khi còn 5 Thanh Oa Từ Khí & hồi sinh Ếch mỗi lượt): Thiên Chiếu quét sạch 5 Ếch làm vỡ khiên vô địch + Tu Tá Chi Nam giật chết Vũ Nữ ngay trong cùng lượt!",
            "en": "Cracks Ame Onna's infamous Floor 8–10 gimmick (invincible while 5 Porcelain Frogs live & revives all Frogs on her turn): Amaterasu wipes all 5 Frogs to shatter invincibility and Susanoo executes Ame Onna immediately!",
            "zh": "完美破解8～10层雨女无敌锁血与无限复活青蛙机制：天照一击清光五只瓷器青蛙破除无敌盾，须佐之男紧接在同回合直接雷击秒杀雨女！",
        },
        "gimmick_tag": {"vi": "Khiên Bất Tử & Hồi Sinh Ếch", "en": "Invincible Shield & Frog Revive", "zh": "青蛙在场无敌 · 复活小怪"},
        "search_aliases": "vu nu ame onna vu nu dich dang hau thanh oa ech bat tu",
        "rules": [
            {
                "vi": "Nguyên tắc sống còn ở P3 Tầng 8 – 10: Vũ Nữ miễn nhiễm 100% sát thương chừng nào còn dù chỉ 1 con Thanh Oa Từ Khí trên sân — bắt buộc chủ lực AOE đi trước diệt sạch 5 Ếch rồi chủ lực đơn mục tiêu đi ngay sau kết liễu Vũ Nữ.",
                "en": "Core rule on Wave 3 (Floors 8–10): Ame Onna takes 0 damage while even 1 Porcelain Frog survives—your AoE carry MUST wipe all 5 Frogs first, followed immediately by a single-target finisher before Ame Onna's turn.",
                "zh": "8～10层P3破局铁律：场上只要存活任意一只青蛙瓷器，雨女即处于绝对无敌状态——必须由群攻先手清光5只青蛙，二号单点输出紧跟在雨女行动前将其秒杀。",
            },
            {
                "vi": "Cẩn thận đòn Mạt Chược tự nổ khi Ếch chết: Khi cả 5 Ếch bị diệt cùng lúc, chúng tung Mạt Chược dội sát thương ngẫu nhiên — kẹp Quỷ Vương Tửu Thôn hoặc Bạng Tinh giúp đội đứng vững 100%.",
                "en": "Survive Frog death-rattle tiles: Killing all 5 Frogs triggers their death-rattle mahjong hits—bring Sea Sprite or Demoniac Shuten so your finisher never gets stunned or KO'd.",
                "zh": "防青蛙亡语岭上开花砸晕/砸死：五只青蛙同时阵亡会触发亡语麻将攻击，携带蚌精护盾或鬼王酒吞可确保二号输出稳稳出手。",
            },
            {
                "vi": "Nếu dùng Lộc Minh Đại Nhạc Hoàn (Phương án bình dân): 5 Ếch chết lập tức kích hoạt Lộc Minh hóa Quy Ảnh miễn khống và tự tay bổ chết Vũ Nữ siêu nhàn.",
                "en": "Budget trick with Warden Otakemaru: Wiping the Frogs instantly fulfills his 3-unit death condition, shifting him into immune Snakeling state to solo Ame Onna effortlessly.",
                "zh": "平民麓丸逃课技巧：清掉青蛙后立即满足3目标阵亡条件触发麓丸变身归骸免疫控制，轻松单挑收割雨女。",
            },
        ],
        "modes": [
            {
                "mode_key": "ame_top100",
                "badge": {"vi": "~1p15s – 1p28s • Top 100", "en": "~1m15s – 1m28s • Top 100", "zh": "~1分15秒 – 1分28秒 · 稳前百"},
                "title": {
                    "vi": "Phương Án 1: Thiên Chiếu Quét Ếch Phá Khiên + Tu Tá Chi Nam Trảm Vũ Nữ",
                    "en": "Tier 1: Amaterasu Frog-Wipe + Susanoo Same-Turn Execution",
                    "zh": "方案一：天照清蛙破无敌 + 须佐之男同回合斩杀流",
                },
                "subtitle": {
                    "vi": "Không cho Vũ Nữ kịp đến lượt hồi sinh Ếch dù chỉ 1 lần, tự động xuyên suốt",
                    "en": "Ame Onna never gets a single turn to revive Frogs—fast, clean Full Auto",
                    "zh": "不给雨女任何复活青蛙的回合机会，全自动丝滑冲榜",
                },
                "stages": [
                    make_fast_early_stage("ame_f1_6", "天照"),
                    {
                        "stage_key": "ame_f7_10",
                        "floor_badge": {"vi": "Tầng 7 – 10 (Phá Bất Tử)", "en": "Floors 7 – 10 (Shield Break)", "zh": "第 7 ～ 10 层（破无敌核心）"},
                        "time_badge": {"vi": "11s – 14s / tầng", "en": "11s – 14s / floor", "zh": "11秒 – 14秒 / 层"},
                        "mechanic_note": {
                            "vi": "Thiên Chiếu (>220 Tốc, Công cao nhất) quét sạch 5 Thanh Oa Từ Khí ➔ Họa Tân Thần Bạng Tinh đỡ toàn bộ Mạt Chược tự nổ ➔ Tu Tá Chi Nam (>205 Tốc) giật 6 tia Thiên Uy lên Vũ Nữ vừa mất bất tử!",
                            "en": "Amaterasu (>220 SPD, Highest ATK) wipes all 5 Frogs ➔ Sea Sprite Magatsuhi absorbs death-rattle hits ➔ Susanoo (>205 SPD) strikes the newly vulnerable Ame Onna for an instant KO!",
                            "zh": "220+速天照一击清光5只青蛙破除无敌 ➔ 蚌精祸津神吸收青蛙亡语伤害 ➔ 205+速须佐之男紧接6段天威秒杀雨女本体！",
                        },
                        "team": {
                            "score_badge": {"vi": "Phá Khiên 1 Lượt • Top 100", "en": "1-Turn Shield Break • Top 100", "zh": "破盾一轮秒 · 稳前百"},
                            "title": {
                                "vi": "[TẦNG 7 – 10] Thiên Chiếu 220+ Tốc + Tu Tá Chi Nam + Nhân Phiên + Bất Kiến Nhạc + Họa Tân Thần",
                                "en": "[FLOORS 7 – 10] Amaterasu 220+ SPD + Susanoo + Inaba Kaguya + Fukengaku + Magatsuhi",
                                "zh": "【7～10层】220+速天照 + 须佐之男 + 因幡 + 不见岳 + 祸津神",
                            },
                            "speed_axis": {
                                "vi": "Thiên Chiếu (>220, Công cao nhất) > Tu Tá Chi Nam (>205) > Nguyên Lại Quang (142) > Nhân Phiên Huy Dạ Cơ (<135) > Bất Kiến Nhạc (<130) > Họa Tân Thần (<128)",
                                "en": "Amaterasu (>220, Highest ATK) > Susanoo (>205) > Yorimitsu (142) > Inaba Kaguya (<135) > Fukengaku (<130) > Magatsuhi (<128)",
                                "zh": "天照 (>220，全队最高攻) > 须佐之男 (>205) > 源赖光 (142) > 因幡 (<135) > 不见岳 (<130) > 祸津神 (<128)",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu"],
                            "bondling_setup": BONDLINGS["soul_edge"],
                            "battle_steps": {
                                "vi": [
                                    "Tầng 7 – 10 bật Tự Động: Thiên Chiếu ra chiêu quét bay 5 Ếch, nội tại Mạt Chược tự nổ bị khiên Họa Tân Thần chặn sạch.",
                                    "Ngay lập tức trên sân chỉ còn duy nhất Vũ Nữ đã mất bất tử, Tu Tá Chi Nam tự động giật Thiên Uy kết thúc trận đấu.",
                                ],
                                "en": [
                                    "Full Auto Floors 7–10: Amaterasu wipes all 5 Frogs; Magatsuhi's shield absorbs every Frog death-rattle hit.",
                                    "With only vulnerable Ame Onna left standing, Susanoo automatically channels Heavenly Might to end the fight.",
                                ],
                                "zh": [
                                    "7～10层全程全自动：天照起手秒杀全部5只青蛙，祸津神蚌精护盾稳稳吃下青蛙亡语。",
                                    "此时场上仅剩破除无敌的雨女单怪，须佐之男自动锁定雨女天威斩杀。",
                                ],
                            },
                            "members": [
                                member(1, "天照", [S["possessor"], S["shadow"]], [S["odokuro"]], {"vi": "Ẩn Niệm / Phá Thế + Hoang Khô Lâu", "en": "Possessor / Shadow + Odokuro", "zh": "隐念 / 破势 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 220, Công cao nhất đội", "en": "100% CRIT, SPD > 220, Highest ATK", "zh": "满暴，速度 > 220，全队最高攻"}, is_green_mark=True),
                                member(2, "须佐之男", [S["sea_moon"], S["kyokotsu"]], [S["odokuro"]], {"vi": "Hải Nguyệt / Cuồng Cốt + Hoang Khô Lâu", "en": "Sea Moon / Kyokotsu + Odokuro", "zh": "海月 / 狂骨 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Thiên Uy)", "en": "Auto (Skill 3)", "zh": "自动天威"}, {"vi": "100% Chí Mạng, Tốc > 205 (sát sau Thiên Chiếu)", "en": "100% CRIT, SPD > 205 (right after Amaterasu)", "zh": "满暴，速度 > 205（紧跟天照出手）"}),
                                member(3, "因幡辉夜姬", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Công / Công / ST Chí Mạng", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "STCM tối đa, Tốc < 135", "en": "Max CRIT DMG, SPD < 135", "zh": "极限暴伤，速度 < 135"}),
                                member(4, "不见岳", ["BROKEN"], [], {"vi": "Ngự lẻ Phòng Thủ cao nhất", "en": "Broken Max DEF", "zh": "散件极限防御"}, {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"}, {"vi": "Đứng sân buff Công", "en": "Passive ATK Aura", "zh": "站场增伤"}, {"vi": "Thủ tối đa, Tốc < 130", "en": "Max DEF, SPD < 130", "zh": "极限防御，速度 < 130"}),
                                member(5, "祸津神", [S["sea_sprite"]], [], {"vi": "Bạng Tinh", "en": "Sea Sprite", "zh": "蚌精"}, {"vi": "Máu% / Máu% / Chí Mạng", "en": "HP% / HP% / CRIT", "zh": "生 / 生 / 暴"}, {"vi": "Khiên chặn Mạt Chược Ếch nổ", "en": "Absorbs Frog Death-Rattle", "zh": "护盾防青蛙亡语"}, {"vi": "100% Chí Mạng, Tốc < 128, có thể thay bằng SP Tửu Thôn Bạng Tinh", "en": "100% CRIT, SPD < 128 (Sea Sprite SP Shuten also works)", "zh": "满暴，速度 < 128（可用蚌精鬼吞替代）"}),
                            ],
                        },
                    },
                ],
            },
            {
                "mode_key": "ame_f2p",
                "badge": {"vi": "~1p55s • Lộc Minh Hóa Quy Ổn Định", "en": "~1m55s • Warden Otakemaru Safe", "zh": "~1分55秒 · 麓丸归骸稳过"},
                "title": {
                    "vi": "Phương Án 2: Bát Kỳ Đại Xà Nhường Lượt Lộc Minh Hóa Quy Ảnh",
                    "en": "Tier 2: Orochi Turn-Grant + Warden Otakemaru Transformation",
                    "zh": "方案二：大蛇拉麓铭大岳丸变身归骸逃课流",
                },
                "subtitle": {
                    "vi": "Chỉ cần 1 chủ lực Lộc Minh Đại Nhạc Hoàn là qua Tầng 9 – 10 Vũ Nữ 100% không bao giờ kẹt hồi sinh",
                    "en": "Requires only 1 DPS (Warden Otakemaru) to guarantee Floor 9–10 clears without revive loops",
                    "zh": "仅需一只麓铭大岳丸单核，100%告别雨女无限复活折磨",
                },
                "stages": [
                    {
                        "stage_key": "ame_f2p_8_10",
                        "floor_badge": {"vi": "Tầng 8 – 10 (Bình dân)", "en": "Floors 8 – 10 (Budget)", "zh": "第 8 ～ 10 层（平民逃课）"},
                        "time_badge": {"vi": "18s – 24s / tầng", "en": "18s – 24s / floor", "zh": "18秒 – 24秒 / 层"},
                        "mechanic_note": {
                            "vi": "Lộc Minh đánh 1 chiêu dọn Ếch ➔ Bát Kỳ Đại Xà khóa kỹ năng 2 kéo Lộc Minh lên ngay lập tức miễn sát thương Mạt Chược và hóa Quy Ảnh bổ chết Vũ Nữ!",
                            "en": "Warden Otakemaru wipes the Frogs ➔ Orochi (locked Skill 2) immediately grants him an invincible turn to finish Ame Onna!",
                            "zh": "麓丸群攻清蛙 ➔ 八岐大蛇锁二技能立刻赋予不洁之力无敌再动，直接秒杀破盾后的雨女！",
                        },
                        "team": {
                            "score_badge": {"vi": "1 Chủ Lực • Không Sợ Nổ Ếch", "en": "Single Carry • Invincible Turn", "zh": "单核无敌再动 · 零翻车"},
                            "title": {
                                "vi": "[BÌNH DÂN TẦNG 8 – 10] Lộc Minh Đại Nhạc Hoàn + Bát Kỳ Đại Xà + Yêu Cầm Sư + Truy Nguyệt + Tọa Phu",
                                "en": "[BUDGET FLOORS 8 – 10] Warden Otakemaru + Orochi + Maestro + Oitsuki + Zashiki",
                                "zh": "【平民8～10层】麓铭大岳丸 + 八岐大蛇 + 妖琴师 + 追月神 + 座敷",
                            },
                            "speed_axis": {
                                "vi": "Truy Nguyệt Thần (>210) > Lộc Minh Đại Nhạc Hoàn (>190) > Bát Kỳ Đại Xà (>182, Khóa KN2) > Yêu Cầm Sư (>175, Khóa KN2) > An Bội Tình Minh (128) > Tọa Phu Đồng Tử (<125)",
                                "en": "Oitsuki (>210) > Warden Otakemaru (>190) > Orochi (>182, Lock S2) > Maestro (>175, Lock S2) > Seimei (128) > Zashiki (<125)",
                                "zh": "追月神 (>210) > 麓铭大岳丸 (>190) > 八岐大蛇 (>182，锁二技能) > 妖琴师 (>175，锁二技能) > 晴明 (128) > 座敷 (<125)",
                            },
                            "champion_setup": CHAMPIONS["seimei"],
                            "bondling_setup": BONDLINGS["tomb_guard"],
                            "battle_steps": {
                                "vi": [
                                    "Tích xanh lên Lộc Minh Đại Nhạc Hoàn, khóa Kỹ năng 2 cho cả Bát Kỳ Đại Xà và Yêu Cầm Sư.",
                                    "Lộc Minh chiêu 1 quét sạch 5 Ếch, Đại Xà kéo lượt 2 (bất tử) cho Lộc Minh hạ thẳng Vũ Nữ ngay trước mắt.",
                                ],
                                "en": [
                                    "Place Green Mark on Warden Otakemaru and lock Skill 2 on both Orochi and Maestro.",
                                    "Otakemaru's 1st cast wipes all 5 Frogs; Orochi grants an immediate 2nd invincible cast to KO Ame Onna.",
                                ],
                                "zh": [
                                    "绿标麓铭大岳丸，八岐大蛇与妖琴师均锁定二技能。",
                                    "麓丸第一波清光青蛙，大蛇紧接拉起第二次无敌出手直接带走雨女。",
                                ],
                            },
                            "members": [
                                member(1, "追月神", [S["fortune_cat"]], [], {"vi": "Chiêu Tài Miêu", "en": "Fortune Cat", "zh": "招财猫"}, {"vi": "Tốc / Máu% / Máu%", "en": "SPD / HP% / HP%", "zh": "速 / 生 / 生"}, {"vi": "Tự động", "en": "Auto", "zh": "自动妖术"}, {"vi": "Tốc > 210", "en": "SPD > 210", "zh": "速度 > 210"}),
                                member(2, "麓铭大岳丸", [S["shadow"]], [S["odokuro"]], {"vi": "Phá Thế + Hoang Khô Lâu", "en": "Shadow + Odokuro", "zh": "破势 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 190, Tích Xanh", "en": "100% CRIT, SPD > 190, Green Mark", "zh": "满暴，速度 > 190，绿标主C"}, is_green_mark=True),
                                member(3, "八岐大蛇", [S["sea_sprite"]], [], {"vi": "Bạng Tinh", "en": "Sea Sprite", "zh": "蚌精"}, {"vi": "Tốc / Máu% / Chí Mạng", "en": "SPD / HP% / CRIT", "zh": "速 / 生 / 暴"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "Tốc > 182, nhường lượt bất tử cho Lộc Minh", "en": "SPD > 182, grants invincible turn", "zh": "速度 > 182，赋予不洁之力再动"}),
                                member(4, "妖琴师", [S["fortune_cat"]], [], {"vi": "Chiêu Tài Miêu", "en": "Fortune Cat", "zh": "招财猫"}, {"vi": "Tốc / Máu% / Máu%", "en": "SPD / HP% / HP%", "zh": "速 / 生 / 生"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "Tốc > 175, bảo hiểm kéo nhịp 3 nếu cần", "en": "SPD > 175, backup turn pull", "zh": "速度 > 175，补拉双保险"}),
                                member(5, "座敷童子", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Tùy ý", "en": "Any", "zh": "任意"}, {"vi": "Nội tại cấp lửa", "en": "Passive Orbs", "zh": "被动供火"}, {"vi": "Tốc < 125", "en": "SPD < 125", "zh": "速度 < 125"}),
                            ],
                        }
                    }
                ],
            },
        ],
    },
    # 5. OOTENGU
    {
        "key": "ootengu",
        "order": 5,
        "kind": "speedrun",
        "boss_cn": "大天狗",
        "boss_heroid": 217,
        "boss_avatar": "/cdn-img/shishen/217.png",
        "est_time": {"vi": "~1p14s", "en": "~1m14s", "zh": "~1分14秒"},
        "short_name": {"vi": "Đại Thiên Cẩu", "en": "Ootengu", "zh": "暴风之巅"},
        "title": {
            "vi": "Bạo Phong Chi Đỉnh — Tầng 1 – 10 (Chuẩn Bản Global)",
            "en": "Storm's Peak — Floors 1–10 Speedrun (Global Ready)",
            "zh": "暴风之巅 — 1～10层秘闻竞速攻略（国际服通用）",
        },
        "desc": {
            "vi": "Tầng 9 – 10 Đại Thiên Cẩu tốc cao kèm Hắc Tình Minh dựng khiên Ngôn Linh • Thủ & Tuyết Nữ đóng băng: dùng Không Tướng Diện Linh Khí kéo tốc cướp lượt đầu cho Thiên Chiếu + SP Đại Xà dọn bàn trước khi Hắc Tình Minh kịp bật khiên.",
            "en": "Floors 9–10 feature high-SPD Ootengu, Kuro Seimei's impenetrable barrier, and Yuki Onna freeze: outspeed with Void Menreiki into Amaterasu + Fallen God Orochi before Kuro Seimei shields.",
            "zh": "9～10层高速大天狗配合黑晴明开盾与雪女冰冻：采用空相面灵气一速拉条抢先手，天照配合神堕大蛇在黑晴明开盾前直接一波核爆。",
        },
        "gimmick_tag": {"vi": "Tốc Cao & Khiên Hắc Tình Minh", "en": "High SPD & Kuro Seimei Shield", "zh": "高速风袭 · 黑晴明开盾"},
        "search_aliases": "dai thien cau ootengu bao phong chi dinh storm peak hac tinh minh",
        "rules": [
            {
                "vi": "Vượt tốc Hắc Tình Minh & Đại Thiên Cẩu ở Tầng 9 – 10: Nếu để Hắc Tình Minh kịp dựng Ngôn Linh • Thủ sẽ mất thêm 1 lượt phá khiên — mang 1 tướng kéo tốc > 235 (SP Diện Linh Khí / Sơn Thố) là cướp trọn lượt đầu.",
                "en": "Outspeed Kuro Seimei on Floors 9–10: Letting Kuro Seimei cast Spell: Protect wastes a full turn—run a > 235 SPD puller (Void Menreiki / Yamausagi) to seize turn 1 cleanly.",
                "zh": "9～10层抢在黑晴明开盾前出手：一旦让黑晴明放出言灵·守会大幅拖慢秒数，携带235+速拉条即可稳抢先手。",
            },
            {
                "vi": "Dùng SP Diện Linh Khí thay vì Sơn Thố khi đua Top 100: SP Diện Linh Khí vừa kéo 25% thanh hành động vừa ghi dấu ấn Ánh Sáng nổ bù sát thương cực lớn lên Đại Thiên Cẩu.",
                "en": "Prefer Void Menreiki for Top-100 runs: She pulls 25% Move Bar while recording burst damage into her mask mark to detonate Ootengu.",
                "zh": "冲榜优先使用空相面灵气拉条：兼顾25%拉条与一线目记录伤害补炸大天狗本体。",
            },
            {
                "vi": "Tầng 1 – 6 quái chậm và không có Hắc Tình Minh: giữ nguyên 1 chủ lực Tốc > 195 + 3 phôi trống ngự để tối ưu 6–7s/tầng.",
                "en": "Floors 1–6 have low enemy SPD and no Kuro Seimei: run solo > 195 SPD carry + 3 empty fodder for 6–7s floors.",
                "zh": "1～6层怪物低速且无黑晴明，直接195+速单核配三白板6～7秒速推。",
            },
        ],
        "modes": [
            {
                "mode_key": "ootengu_top100",
                "badge": {"vi": "~1p12s – 1p22s • Top 100", "en": "~1m12s – 1m22s • Top 100", "zh": "~1分12秒 – 1分22秒 · 稳前百"},
                "title": {
                    "vi": "Phương Án 1: SP Diện Linh Khí Kéo Tốc + Thiên Chiếu + Thần Đọa Đại Xà",
                    "en": "Tier 1: Void Menreiki Pull + Amaterasu + Fallen God Orochi",
                    "zh": "方案一：空相面灵气拉条 + 天照 + 神堕大蛇核爆流",
                },
                "subtitle": {
                    "vi": "Chủ lực mặc giày Công% sát thương cực đại mà vẫn cướp 100% lượt đầu Tầng 9 – 10",
                    "en": "Carries wear full ATK% boots for maximum burst while guaranteeing Turn 1 on Floors 9–10",
                    "zh": "双输出穿攻击鞋拉满面板，依然100%超车黑晴明与大天狗",
                },
                "stages": [
                    make_fast_early_stage("ootengu_f1_6", "玉藻前"),
                    {
                        "stage_key": "ootengu_f7_10",
                        "floor_badge": {"vi": "Tầng 7 – 10 (Cướp Lượt Đầu)", "en": "Floors 7 – 10 (Outspeed)", "zh": "第 7 ～ 10 层（抢一速核爆）"},
                        "time_badge": {"vi": "10s – 12s / tầng", "en": "10s – 12s / floor", "zh": "10秒 – 12秒 / 层"},
                        "mechanic_note": {
                            "vi": "Không Tướng Diện Linh Khí (>240 Tốc) kéo cả đội vượt tốc Hắc Tình Minh; Thiên Chiếu + Thần Đọa Đại Xà mang giày Công% xả sát thương hủy diệt trong 1 lượt.",
                            "en": "Void Menreiki (>240 SPD) pulls your ATK-boots Amaterasu & Fallen God Orochi ahead of Kuro Seimei for an effortless 1-turn wipe.",
                            "zh": "240+速空相面灵气拉起攻攻暴伤天照与神堕大蛇，在黑晴明开盾与大天狗吹风前一波蒸发全场。",
                        },
                        "team": {
                            "score_badge": {"vi": "Cướp Lượt 100% • Top 100", "en": "100% Turn-1 • Top 100", "zh": "稳抢先手 · 前百冲榜"},
                            "title": {
                                "vi": "[TẦNG 7 – 10] SP Diện Linh Khí 240+ + Thiên Chiếu + Thần Đọa Đại Xà + Nhân Phiên + Bất Kiến Nhạc",
                                "en": "[FLOORS 7 – 10] Void Menreiki 240+ + Amaterasu + Fallen God Orochi + Inaba + Fukengaku",
                                "zh": "【7～10层】240+速空面 + 天照 + 神堕大蛇 + 因幡 + 不见岳",
                            },
                            "speed_axis": {
                                "vi": "Không Tướng Diện Linh Khí (>240) > Thiên Chiếu (>172, Công cao nhất) > Thần Đọa Bát Kỳ Đại Xà (>166) > Nguyên Lại Quang (142) > Nhân Phiên Huy Dạ Cơ (<135) > Bất Kiến Nhạc (<130)",
                                "en": "Void Menreiki (>240) > Amaterasu (>172, Highest ATK) > Fallen God Orochi (>166) > Yorimitsu (142) > Inaba Kaguya (<135) > Fukengaku (<130)",
                                "zh": "空相面灵气 (>240) > 天照 (>172，全队最高攻) > 神堕大蛇 (>166) > 源赖光 (142) > 因幡 (<135) > 不见岳 (<130)",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu"],
                            "bondling_setup": BONDLINGS["seductress"],
                            "battle_steps": {
                                "vi": [
                                    "Bật Tự Động: SP Diện Linh Khí kéo thanh hành động và gắn mặt nạ lên Boss máu cao nhất.",
                                    "Thiên Chiếu + SP Đại Xà dồn 2 đợt sát thương diện rộng xóa sổ cả Hắc Tình Minh lẫn Đại Thiên Cẩu.",
                                ],
                                "en": [
                                    "Full Auto: Void Menreiki pulls Move Bar and marks the highest-HP boss.",
                                    "Amaterasu + Fallen God Orochi unleash back-to-back AoE nukes, erasing Kuro Seimei and Ootengu instantly.",
                                ],
                                "zh": [
                                    "全程全自动：空面开局拉条并给最高血量主怪挂一线目。",
                                    "天照与神堕大蛇双波高面板群攻直接秒杀黑晴明与大天狗。",
                                ],
                            },
                            "members": [
                                member(1, "空相面灵气", [S["sea_moon"], S["fortune_cat"]], [], {"vi": "Hải Nguyệt / Ngự lẻ Tốc", "en": "Sea Moon / Broken SPD", "zh": "海月 / 散件一速"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "Tốc > 240, kéo 25% thanh hành động & nổ ấn", "en": "SPD > 240, 25% pull & mark burst", "zh": "速度 > 240，拉条兼记录伤害"}),
                                member(2, "天照", [S["sea_moon"], S["shadow"]], [S["odokuro"]], {"vi": "Hải Nguyệt / Phá Thế + Hoang Khô Lâu", "en": "Sea Moon / Shadow + Odokuro", "zh": "海月 / 破势 + 荒骷髅"}, {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 172, Công cao nhất đội", "en": "100% CRIT, SPD > 172, Highest ATK", "zh": "满暴，速度 > 172，全队最高攻"}, is_green_mark=True),
                                member(3, "神堕八岐大蛇", [S["watcher"]], [S["odokuro"]], {"vi": "Tâm Nhãn + Hoang Khô Lâu", "en": "Watcher + Odokuro", "zh": "心眼 + 荒骷髅"}, {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 166 (có thể thay bằng A Tu La)", "en": "100% CRIT, SPD > 166 (Asura also works)", "zh": "满暴，速度 > 166（可换阿修罗）"}),
                                member(4, "因幡辉夜姬", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Công / Công / ST Chí Mạng", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "STCM tối đa, Tốc < 135", "en": "Max CRIT DMG, SPD < 135", "zh": "极限暴伤，速度 < 135"}),
                                member(5, "不见岳", ["BROKEN"], [], {"vi": "Ngự lẻ Phòng Thủ cao nhất", "en": "Broken Max DEF", "zh": "散件极限防御"}, {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"}, {"vi": "Đứng sân buff Công", "en": "Passive ATK Aura", "zh": "站场增伤"}, {"vi": "Thủ tối đa, Tốc < 130", "en": "Max DEF, SPD < 130", "zh": "极限防御，速度 < 130"}),
                            ],
                        },
                    },
                ],
            },
        ],
    },
    # 6. UBUME
    {
        "key": "ubume",
        "order": 6,
        "kind": "speedrun",
        "boss_cn": "姑获鸟",
        "boss_heroid": 262,
        "boss_avatar": "/cdn-img/shishen/262.png",
        "est_time": {"vi": "~1p10s", "en": "~1m10s", "zh": "~1分10秒"},
        "short_name": {"vi": "Cô Hoạch Điểu", "en": "Ubume", "zh": "伞剑的守护"},
        "title": {
            "vi": "Tán Kiếm Đích Thủ Hộ — Tầng 1 – 10 (Chuẩn Bản Global)",
            "en": "Umbrella Sword's Guard — Floors 1–10 Speedrun (Global Ready)",
            "zh": "伞剑的守护 — 1～10层秘闻竞速攻略（国际服通用）",
        },
        "desc": {
            "vi": "Quái mang hiệu ứng hút máu, Xà Ma hóa đá đơn mục tiêu và Cô Hoạch Điểu Tầng 8 – 10 hiệp chiến 100%: dùng Thiên Chiếu + Bản Chân Tam Vĩ Hồ tốc chiến 1 lượt không để quái kịp gõ hiệp chiến.",
            "en": "Enemies carry lifesteal, Serpent Fiend petrifies single targets, and Floor 8–10 Ubume co-attacks at 100% rate: wipe every wave Turn 1 with Amaterasu + Trueself Mio.",
            "zh": "怪物附带吸血、蛇魔单体石化且高层姑获鸟必定协战：利用高配速天照搭配本真三尾狐抢先手一轮清场，零协战触发。",
        },
        "gimmick_tag": {"vi": "Hóa Đá & Hiệp Chiến 100%", "en": "Petrify & 100% Co-Attack", "zh": "蛇魔石化 · 必定协战"},
        "search_aliases": "co hoach dieu ubume tan kiem dich thu ho umbrella sword",
        "rules": [
            {
                "vi": "Chặn hóa đá đầu trận nếu thiếu tốc: Quỷ Vương Tửu Thôn Đồng Tử giúp đồng đội miễn khống khi máu còn cao và cộng sát thương cực hợp với Hắc Đồng Tử / Thiên Chiếu.",
                "en": "Prevent early petrify if under-sped: Demoniac Shuten Doji grants control immunity while boosting team damage.",
                "zh": "鬼王酒吞被动防石化控场并大幅增伤，容错率极高。",
            },
            {
                "vi": "Không có phản đòn 30% như Yêu Đao Cơ: Ở phó bản Cô Hoạch Điểu bạn có thể dồn tối đa sát thương Cuồng Cốt / Hải Nguyệt mà không sợ tự sát.",
                "en": "No 30% passive reflection here: Unlike Yoto Hime's zone, you can stack pure glass-cannon Kyokotsu / Sea Moon burst freely.",
                "zh": "本副本无全局30%反伤，主C可放心拉满狂骨/海月极限输出无需顾虑自残。",
            },
            {
                "vi": "Đội hình bình dân SR kinh điển: Yêu Cầm Sư kéo Hắc Đồng Tử (Châm Nữ + Ca Cơ) vẫn dọn Tầng 8 – 10 cực gọn nếu chưa có SSR/SP đời mới.",
                "en": "Classic SR budget option: Maestro pulling Kuro (Seductress + Songstress) still shreds Floors 8–10 cleanly for newer accounts.",
                "zh": "经典平民SR阵容：妖琴师拉小小黑（针女歌姬）连斩依旧可轻松通关高层。",
            },
        ],
        "modes": [
            {
                "mode_key": "ubume_top100",
                "badge": {"vi": "~1p08s – 1p18s • Top 100", "en": "~1m08s – 1m18s • Top 100", "zh": "~1分08秒 – 1分18秒 · 稳前百"},
                "title": {
                    "vi": "Phương Án 1: Thiên Chiếu + Bản Chân Tam Vĩ Hồ Dọn 1 Lượt (2 Preset)",
                    "en": "Tier 1: Amaterasu + Trueself Mio 1-Turn Auto (2 Presets)",
                    "zh": "方案一：天照 + 本真三尾狐全自动极速流",
                },
                "subtitle": {
                    "vi": "Dùng chung 95% ngự hồn với đội Đua Tốc Yêu Đao Cơ, chỉ cần dồn tối đa sát thương",
                    "en": "Reuses 95% of your Yoto Hime Speedrun Souls—pure full-throttle burst",
                    "zh": "与妖刀竞速95%御魂通用，直接拉满输出面板即可",
                },
                "stages": [
                    make_fast_early_stage("ubume_f1_6", "玉藻前"),
                    {
                        "stage_key": "ubume_f7_10",
                        "floor_badge": {"vi": "Tầng 7 – 10 (Trọng tâm)", "en": "Floors 7 – 10 (Core)", "zh": "第 7 ～ 10 层（核心）"},
                        "time_badge": {"vi": "9s – 12s / tầng", "en": "9s – 12s / floor", "zh": "9秒 – 12秒 / 层"},
                        "mechanic_note": {
                            "vi": "Thiên Chiếu (>220 Tốc) đi trước Xà Ma & Cô Hoạch Điểu quét bay quái phụ, Bản Chân Tam Vĩ Hồ cào dứt điểm Boss ngay trong lượt 1.",
                            "en": "Amaterasu (>220 SPD) outspeeds Serpent Fiends & Ubume to wipe minions, while Trueself Mio finishes Ubume Turn 1.",
                            "zh": "220+速天照超车蛇魔与姑获鸟先手清场，本真三尾狐紧随收割主怪。",
                        },
                        "team": {
                            "score_badge": {"vi": "Chuẩn Global • Top 100", "en": "Global Meta • Top 100", "zh": "国际服主流 · 稳前百"},
                            "title": {
                                "vi": "[TẦNG 7 – 10] Thiên Chiếu 220+ + Bản Chân Tam Vĩ Hồ + Y Tà Na Mỹ + Nhân Phiên + Bất Kiến Nhạc",
                                "en": "[FLOORS 7 – 10] Amaterasu 220+ + Trueself Mio + Izanami + Inaba Kaguya + Fukengaku",
                                "zh": "【7～10层】220+速天照 + 本真三尾狐 + 伊邪那美 + 因幡 + 不见岳",
                            },
                            "speed_axis": {
                                "vi": "Thiên Chiếu (>220, Công cao nhất) > Bản Chân Tam Vĩ Hồ (>195) > Nguyên Lại Quang (142) > Y Tà Na Mỹ (<138) > Nhân Phiên Huy Dạ Cơ (<135) > Bất Kiến Nhạc (<130)",
                                "en": "Amaterasu (>220, Highest ATK) > Trueself Mio (>195) > Yorimitsu (142) > Izanami (<138) > Inaba Kaguya (<135) > Fukengaku (<130)",
                                "zh": "天照 (>220，全队最高攻) > 本真三尾狐 (>195) > 源赖光 (142) > 伊邪那美 (<138) > 因幡 (<135) > 不见岳 (<130)",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu"],
                            "bondling_setup": BONDLINGS["seductress"],
                            "battle_steps": {
                                "vi": [
                                    "Y Tà Na Mỹ đứng chậm chỉ lấy ấn Hủy Diệt đầu trận không tốn hoạt ảnh ra chiêu.",
                                    "Thiên Chiếu + Bản Chân Tam Vĩ Hồ (hoặc A Tu La / SP Đại Xà) tự động kết thúc mọi tầng trong 9–12 giây.",
                                ],
                                "en": [
                                    "Keep Izanami at base SPD (<138) purely for her passive start-of-battle DEF shred with 0 cast animation.",
                                    "Amaterasu + Trueself Mio (or Asura / Fallen God Orochi) auto-clear each floor in 9–12s.",
                                ],
                                "zh": [
                                    "伊邪那美沉底站场仅提供开局先机破防，不占出手动画时间。",
                                    "天照搭配本真三尾狐（可换阿修罗/SP大蛇）9～12秒全自动速通。",
                                ],
                            },
                            "members": [
                                member(1, "天照", [S["sea_moon"], S["kyokotsu"]], [S["odokuro"]], {"vi": "Hải Nguyệt / Cuồng Cốt + Hoang Khô Lâu", "en": "Sea Moon / Kyokotsu + Odokuro", "zh": "海月 / 狂骨 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 220, Công cao nhất đội", "en": "100% CRIT, SPD > 220, Highest ATK", "zh": "满暴，速度 > 220，全队最高攻"}, is_green_mark=True),
                                member(2, "本真三尾狐", [S["watcher"]], [S["odokuro"]], {"vi": "Tâm Nhãn + Hoang Khô Lâu", "en": "Watcher + Odokuro", "zh": "心眼 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 195, kết liễu Cô Hoạch Điểu", "en": "100% CRIT, SPD > 195, boss finisher", "zh": "满暴，速度 > 195，补刀主怪"}),
                                member(3, "伊邪那美", [S["sea_sprite"]], [], {"vi": "Bạng Tinh", "en": "Sea Sprite", "zh": "蚌精"}, {"vi": "Tùy ý (Tốc < 138)", "en": "Base SPD (< 138)", "zh": "沉底原速 (<138)"}, {"vi": "Tiên cơ phá giáp", "en": "Pre-emptive DEF Shred", "zh": "先机破防"}, {"vi": "Đứng sân kích ấn Hủy Diệt không cần tới lượt", "en": "Passive vulnerability aura without acting", "zh": "沉底站场增伤不出手"}),
                                member(4, "因幡辉夜姬", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Công / Công / ST Chí Mạng", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "STCM tối đa, Tốc < 135", "en": "Max CRIT DMG, SPD < 135", "zh": "极限暴伤，速度 < 135"}),
                                member(5, "不见岳", ["BROKEN"], [], {"vi": "Ngự lẻ Phòng Thủ cao nhất", "en": "Broken Max DEF", "zh": "散件极限防御"}, {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"}, {"vi": "Đứng sân buff Công", "en": "Passive ATK Aura", "zh": "站场增伤"}, {"vi": "Thủ tối đa, Tốc < 130", "en": "Max DEF, SPD < 130", "zh": "极限防御，速度 < 130"}),
                            ],
                        },
                    },
                ],
            },
            {
                "mode_key": "ubume_kuro",
                "badge": {"vi": "~1p45s • Hắc Đồng Tử SR Kinh Điển", "en": "~1m45s • Classic SR Kuro", "zh": "~1分45秒 · 经典琴黑平民流"},
                "title": {
                    "vi": "Phương Án 2: Yêu Cầm Sư + Quỷ Vương Tửu Ép Máu Hắc Đồng Tử Chém Liên Hoàn",
                    "en": "Tier 2: Maestro + Demoniac Shuten HP-Burn Into Kuro Chain-Slashes",
                    "zh": "方案二：鬼吞烧血 + 妖琴大蛇双拉黑童子连斩",
                },
                "subtitle": {
                    "vi": "Chủ lực là Thức Thần bậc SR cực dễ kiếm, càng mất máu chém càng nhiều đoạn",
                    "en": "Built around SR carry Kuro—low HP unlocks massive free chain-cleaves",
                    "zh": "SR黑童子主C极易成型，鬼吞烧血后触发多段连斩清场",
                },
                "stages": [
                    {
                        "stage_key": "ubume_kuro_7_10",
                        "floor_badge": {"vi": "Tầng 7 – 10 (SR Hắc Đồng Tử)", "en": "Floors 7 – 10 (SR Kuro)", "zh": "第 7 ～ 10 层（小小黑连斩）"},
                        "time_badge": {"vi": "15s – 20s / tầng", "en": "15s – 20s / floor", "zh": "15秒 – 20秒 / 层"},
                        "mechanic_note": {
                            "vi": "Quỷ Vương Tửu Thôn đốt máu đội hình giúp Hắc Đồng Tử nhận thêm nhát chém, Yêu Cầm Sư & Bát Kỳ Đại Xà khóa Kỹ năng 2 kéo Hắc Đồng Tử quét sạch cả bàn.",
                            "en": "Demoniac Shuten burns ally HP to unlock extra Kuro swings, while Maestro & Orochi (locked Skill 2) pull Kuro repeatedly.",
                            "zh": "鬼吞烧血触发小小黑多段连斩，妖琴与大蛇锁二技能接力拉条收割。",
                        },
                        "team": {
                            "score_badge": {"vi": "Chủ Lực SR • Dễ Chơi", "en": "SR Carry • Reliable", "zh": "平民SR主C · 稳过"},
                            "title": {
                                "vi": "[BÌNH DÂN TẦNG 7 – 10] Truy Nguyệt + Quỷ Vương Tửu + Yêu Cầm Sư + Đại Xà + Hắc Đồng Tử",
                                "en": "[BUDGET FLOORS 7 – 10] Oitsuki + Demoniac Shuten + Maestro + Orochi + Kuro",
                                "zh": "【平民7～10层】追月神 + 鬼王酒吞 + 妖琴师 + 八岐大蛇 + 黑童子",
                            },
                            "speed_axis": {
                                "vi": "Truy Nguyệt Thần (>210) > Quỷ Vương Tửu Thôn (>200) > Yêu Cầm Sư (>190, Khóa KN2) > Bát Kỳ Đại Xà (>185, Khóa KN2) > An Bội Tình Minh (128) > Hắc Đồng Tử (<125, Tích Xanh)",
                                "en": "Oitsuki (>210) > Demoniac Shuten (>200) > Maestro (>190, Lock S2) > Orochi (>185, Lock S2) > Seimei (128) > Kuro (<125, Green Mark)",
                                "zh": "追月神 (>210) > 鬼王酒吞 (>200) > 妖琴师 (>190，锁二) > 八岐大蛇 (>185，锁二) > 晴明 (128) > 黑童子 (<125，绿标)",
                            },
                            "champion_setup": CHAMPIONS["seimei"],
                            "bondling_setup": BONDLINGS["seductress"],
                            "battle_steps": {
                                "vi": [
                                    "Tích xanh vào Hắc Đồng Tử, khóa Kỹ năng 2 cho cả Yêu Cầm Sư và Bát Kỳ Đại Xà rồi treo Tự Động.",
                                ],
                                "en": [
                                    "Place Green Mark on Kuro, lock Skill 2 on both Maestro and Orochi, and let Full Auto run.",
                                ],
                                "zh": [
                                    "绿标黑童子，妖琴师与八岐大蛇均锁定二技能后全程挂自动。",
                                ],
                            },
                            "members": [
                                member(1, "追月神", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Tốc / Máu% / Máu%", "en": "SPD / HP% / HP%", "zh": "速 / 生 / 生"}, {"vi": "Tự động", "en": "Auto", "zh": "自动妖术"}, {"vi": "Tốc > 210", "en": "SPD > 210", "zh": "速度 > 210"}),
                                member(2, "鬼王酒吞童子", [S["fortune_cat"]], [], {"vi": "Chiêu Tài Miêu", "en": "Fortune Cat", "zh": "招财猫"}, {"vi": "Tốc / Công% / Công%", "en": "SPD / ATK% / ATK%", "zh": "速 / 攻 / 攻"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "Tốc > 200, đốt máu kích nội tại Hắc Đồng Tử", "en": "SPD > 200, burns HP to empower Kuro", "zh": "速度 > 200，烧血增伤免控"}),
                                member(3, "妖琴师", [S["fortune_cat"]], [], {"vi": "Chiêu Tài Miêu", "en": "Fortune Cat", "zh": "招财猫"}, {"vi": "Tốc / Máu% / Máu%", "en": "SPD / HP% / HP%", "zh": "速 / 生 / 生"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "Tốc > 190, kéo Hắc Đồng Tử chém nhịp 1", "en": "SPD > 190, 1st pull onto Kuro", "zh": "速度 > 190，首轮拉小小黑"}),
                                member(4, "八岐大蛇", [S["sea_sprite"]], [], {"vi": "Bạng Tinh", "en": "Sea Sprite", "zh": "蚌精"}, {"vi": "Tốc / Máu% / Chí Mạng", "en": "SPD / HP% / CRIT", "zh": "速 / 生 / 暴"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "Tốc > 185, kéo Hắc Đồng Tử bất tử chém nhịp 2", "en": "SPD > 185, 2nd invincible pull", "zh": "速度 > 185，二轮无敌再动"}),
                                member(5, "黑童子", [S["seductress"]], [S["songstress"]], {"vi": "Châm Nữ + Ca Cơ", "en": "Seductress + Songstress", "zh": "针女 + 歌姬"}, {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动连斩"}, {"vi": "100% Chí Mạng, Tốc < 125, Tích Xanh", "en": "100% CRIT, SPD < 125, Green Mark", "zh": "满暴，速度 < 125，绿标主C"}, is_green_mark=True),
                            ],
                        }
                    }
                ],
            },
        ],
    },
    # 7. YAMAUSAGI
    {
        "key": "yamausagi",
        "order": 7,
        "kind": "speedrun",
        "boss_cn": "山兔",
        "boss_heroid": 237,
        "boss_avatar": "/cdn-img/shishen/237.png",
        "est_time": {"vi": "~1p20s", "en": "~1m20s", "zh": "~1分20秒"},
        "short_name": {"vi": "Sơn Thố", "en": "Yamausagi", "zh": "山兔大暴走"},
        "title": {
            "vi": "Sơn Thố Đại Bạo Tẩu — Tầng 1 – 10 (Chuẩn Bản Global)",
            "en": "Yamausagi's Rampage — Floors 1–10 Speedrun (Global Ready)",
            "zh": "山兔大暴走 — 1～10层秘闻竞速攻略（国际服通用）",
        },
        "desc": {
            "vi": "Phó bản khét tiếng với dàn Sơn Thố tốc > 225 ném vòng biến hình kết hợp rừng Kính Cơ phản sát thương: dùng SP Diện Linh Khí > 245 Tốc cướp lượt + Thiên Chiếu Bức Dực + Họa Tân Thần Bạng Tinh an toàn tuyệt đối.",
            "en": "Notorious for > 225 SPD Yamausagi ring-tossers and dense Mirror Lady traps: run > 245 SPD Void Menreiki with Nightwing Amaterasu & Sea Sprite Magatsuhi for 0-wipe clears.",
            "zh": "经典高难竞速：高层225+速山兔套环配合密集镜姬反伤，采用245+速空面抢一速 + 蝠翼天照 + 蚌精祸津神彻底杜绝反伤翻车。",
        },
        "gimmick_tag": {"vi": "Tốc 225+ & Rừng Kính Cơ", "en": "225+ Enemy SPD & Mirror Lady", "zh": "超高速套环 · 密集镜姬"},
        "search_aliases": "son tho dai bao tau yamausagi rampage kinh co bien ech",
        "rules": [
            {
                "vi": "Ngưỡng tốc cướp lượt Tầng 9 – 10: Dàn Sơn Thố Tầng 10 có tốc ~225–235, vì vậy tướng kéo tốc đầu đội (SP Diện Linh Khí / Sơn Thố) cần đạt Tốc ≥ 245 để không bao giờ bị cướp lượt biến thành giấy.",
                "en": "Floor 9–10 SPD benchmark: Enemy Yamausagi reach ~225–235 SPD on Floor 10—keep your lead puller at ≥ 245 SPD so you never get outsped and morphed.",
                "zh": "9～10层一速硬指标：十层敌方山兔速度高达225～235，己方一速拉条建议 ≥ 245速确保稳抢先手。",
            },
            {
                "vi": "Chống Kính Cơ phản chết chủ lực: Đổi ngự Thiên Chiếu sang Bức Dực + Hoang Khô Lâu (vừa đánh vừa hút đầy cây máu) kết hợp Họa Tân Thần Bạng Tinh hoặc SP Tửu Thôn + Khế Linh Thế Hồn.",
                "en": "Prevent Mirror Lady self-KO: Equip Amaterasu with Nightwing + Odokuro (20% lifesteal offsets reflections) alongside Sea Sprite Magatsuhi or Demoniac Shuten + Soul Edge Bondling.",
                "zh": "防密集镜姬弹死主C：天照推荐携带蝠翼+荒骷髅吸血抵消反伤，搭配蚌精祸津神或鬼王酒吞+薙魂契灵双保险。",
            },
            {
                "vi": "Tầng 1 – 6 nhớ kèm SP Tửu Thôn trống ngự đứng sân để không bị Kính Cơ tầng thấp phản chết khi sát thương tràn.",
                "en": "Include an unequipped Demoniac Shuten on Floors 1–6 so overkill damage on early Mirror Lady mobs never KOs your carry.",
                "zh": "1～6层建议带上空御魂鬼王酒吞站场减伤，避免低层伤害溢出被镜姬反死重开。",
            },
        ],
        "modes": [
            {
                "mode_key": "usagi_top100",
                "badge": {"vi": "~1p18s – 1p30s • Top 100 Không Phản Chết", "en": "~1m18s – 1m30s • Zero-Reflect Top 100", "zh": "~1分18秒 – 1分30秒 · 防反伤前百"},
                "title": {
                    "vi": "Phương Án 1: SP Diện Linh Khí 245+ + Thiên Chiếu Bức Dực + Họa Tân Thần",
                    "en": "Tier 1: Void Menreiki 245+ + Nightwing Amaterasu + Magatsuhi",
                    "zh": "方案一：245+速空面 + 蝠翼天照 + 蚌精祸津神稳冲前百",
                },
                "subtitle": {
                    "vi": "Khắc chế trọn vẹn cả 2 bẫy Tốc cao lẫn Kính Cơ của Sơn Thố Đại Bạo Tẩu",
                    "en": "Solves both Floor-10 speed traps and Mirror Lady reflections on Full Auto",
                    "zh": "同时攻克超高速套环与镜姬反伤两大翻车点，全程自动无需重凹",
                },
                "stages": [
                    {
                        "stage_key": "usagi_f1_6",
                        "floor_badge": {"vi": "Tầng 1 – 6", "en": "Floors 1 – 6", "zh": "第 1 ～ 6 层"},
                        "time_badge": {"vi": "7s – 9s / tầng", "en": "7s – 9s / floor", "zh": "7秒 – 9秒 / 层"},
                        "mechanic_note": {
                            "vi": "Thiên Chiếu (>205 Tốc, Bức Dực + Hoang Khô Lâu) + SP Tửu Thôn trống ngự đứng sân giảm sát thương phản kích Kính Cơ tầng thấp.",
                            "en": "Amaterasu (>205 SPD, Nightwing + Odokuro) + unequipped Demoniac Shuten prevents early Mirror Lady reflection deaths.",
                            "zh": "205+速蝠翼天照搭配空御魂鬼吞站场减伤，稳定平推前6层不翻车。",
                        },
                        "team": EXTRACTED["yoto"]["modes"][0]["stages"][0]["team"],
                    },
                    {
                        "stage_key": "usagi_f7_10",
                        "floor_badge": {"vi": "Tầng 7 – 10 (Chống Kính Cơ)", "en": "Floors 7 – 10 (Anti-Mirror)", "zh": "第 7 ～ 10 层（超车防镜姬）"},
                        "time_badge": {"vi": "11s – 14s / tầng", "en": "11s – 14s / floor", "zh": "11秒 – 14秒 / 层"},
                        "mechanic_note": {
                            "vi": "SP Diện Linh Khí (>245 Tốc) kéo cả đội cướp lượt Sơn Thố; Thiên Chiếu Bức Dực hút máu kèm khiên Họa Tân Thần Bạng Tinh đảm bảo không bao giờ chết ngược bởi Kính Cơ.",
                            "en": "Void Menreiki (>245 SPD) outspeeds Floor-10 Yamausagi; Nightwing lifesteal + Magatsuhi's shield absorb every Mirror Lady proc.",
                            "zh": "245+速空面超车十层山兔，蝠翼天照配合蚌精祸津神护盾无视全场镜姬反伤。",
                        },
                        "team": {
                            "score_badge": {"vi": "0% Tự Sát Kính Cơ • Top 100", "en": "0% Mirror Wipe • Top 100", "zh": "零反死 · 稳进前百"},
                            "title": {
                                "vi": "[TẦNG 7 – 10] SP Diện Linh Khí 245+ + Thiên Chiếu Bức Dực + Bản Chân Tam Vĩ + Nhân Phiên + Họa Tân Thần",
                                "en": "[FLOORS 7 – 10] Void Menreiki 245+ + Nightwing Amaterasu + Trueself Mio + Inaba + Magatsuhi",
                                "zh": "【7～10层】245+速空面 + 蝠翼天照 + 本真三尾狐 + 因幡 + 祸津神",
                            },
                            "speed_axis": {
                                "vi": "Không Tướng Diện Linh Khí (>245) > Thiên Chiếu (>178, Công cao nhất) > Bản Chân Tam Vĩ Hồ (>172) > Nguyên Lại Quang (142) > Nhân Phiên Huy Dạ Cơ (<135) > Họa Tân Thần (<128)",
                                "en": "Void Menreiki (>245) > Amaterasu (>178, Highest ATK) > Trueself Mio (>172) > Yorimitsu (142) > Inaba Kaguya (<135) > Magatsuhi (<128)",
                                "zh": "空相面灵气 (>245) > 天照 (>178，全队最高攻) > 本真三尾狐 (>172) > 源赖光 (142) > 因幡 (<135) > 祸津神 (<128)",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu"],
                            "bondling_setup": BONDLINGS["soul_edge"],
                            "battle_steps": {
                                "vi": [
                                    "Bật Tự Động từ Tầng 7 đến hết Tầng 10: SP Diện Linh Khí cướp lượt đầu, khiên Họa Tân Thần + Bức Dực hút máu giữ cây máu Thiên Chiếu luôn đầy.",
                                    "Bản Chân Tam Vĩ Hồ (hoặc SP Đại Xà / A Tu La) cào dứt điểm các Sơn Thố đeo Địa Tạng Tượng còn sót.",
                                ],
                                "en": [
                                    "Full Auto Floors 7–10: Void Menreiki takes Turn 1 while Magatsuhi's shield + Nightwing lifesteal keep Amaterasu healthy.",
                                    "Trueself Mio (or Fallen God Orochi / Asura) finishes off Jizo Statue Yamausagi survivors.",
                                ],
                                "zh": [
                                    "7～10层全程全自动：空面稳抢先手，祸津神护盾加蝠翼吸血确保天照血线安全。",
                                    "本真三尾狐（可换神堕大蛇/阿修罗）补刀击破地藏像残血山兔。",
                                ],
                            },
                            "members": [
                                member(1, "空相面灵气", [S["fortune_cat"]], [], {"vi": "Chiêu Tài / Ngự lẻ Tốc ≥ 245", "en": "Fortune Cat / Broken ≥ 245 SPD", "zh": "招财 / 散件 ≥245速"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "Tốc ≥ 245 cướp lượt Sơn Thố Tầng 10", "en": "SPD ≥ 245 to outspeed Floor-10 Yamausagi", "zh": "速度 ≥ 245 稳超十层山兔"}),
                                member(2, "天照", [S["nightwing"]], [S["odokuro"]], {"vi": "Bức Dực + Hoang Khô Lâu", "en": "Nightwing + Odokuro", "zh": "蝠翼 + 荒骷髅"}, {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 178, Công cao nhất, hút máu chống Kính Cơ", "en": "100% CRIT, SPD > 178, Highest ATK, lifesteal vs Mirror Lady", "zh": "满暴，速度 > 178，最高攻，蝠翼吸血防镜姬"}, is_green_mark=True),
                                member(3, "本真三尾狐", [S["watcher"]], [S["odokuro"]], {"vi": "Tâm Nhãn + Hoang Khô Lâu", "en": "Watcher + Odokuro", "zh": "心眼 + 荒骷髅"}, {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 172, phá khiên Địa Tạng", "en": "100% CRIT, SPD > 172, breaks Jizo shields", "zh": "满暴，速度 > 172，击穿地藏残血"}),
                                member(4, "因幡辉夜姬", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Công / Công / ST Chí Mạng", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "STCM tối đa, Tốc < 135", "en": "Max CRIT DMG, SPD < 135", "zh": "极限暴伤，速度 < 135"}),
                                member(5, "祸津神", [S["sea_sprite"]], [], {"vi": "Bạng Tinh", "en": "Sea Sprite", "zh": "蚌精"}, {"vi": "Máu% / Máu% / Chí Mạng", "en": "HP% / HP% / CRIT", "zh": "生 / 生 / 暴"}, {"vi": "Khiên dày chống phản sát thương", "en": "Thick Anti-Reflect Shield", "zh": "厚盾防镜姬反伤"}, {"vi": "100% Chí Mạng, Tốc < 128 (thay bằng SP Tửu Bạng Tinh nếu thiếu)", "en": "100% CRIT, SPD < 128 (Sea Sprite SP Shuten works too)", "zh": "满暴，速度 < 128（可换蚌精鬼吞）"}),
                            ],
                        },
                    },
                ],
            },
        ],
    },
    # 8. SHISHIO
    {
        "key": "shishio",
        "order": 8,
        "kind": "speedrun",
        "boss_cn": "小鹿男",
        "boss_heroid": 259,
        "boss_avatar": "/cdn-img/shishen/259.png",
        "est_time": {"vi": "~1p14s", "en": "~1m14s", "zh": "~1分14秒"},
        "short_name": {"vi": "Tiểu Lộc Nam", "en": "Shishio", "zh": "意志的觉醒"},
        "title": {
            "vi": "Ý Chí Đích Giác Tỉnh — Tầng 1 – 10 (Chuẩn Bản Global)",
            "en": "Awakening of Will — Floors 1–10 Speedrun (Global Ready)",
            "zh": "意志的觉醒 — 1～10层秘闻竞速攻略（国际服通用）",
        },
        "desc": {
            "vi": "Tiểu Lộc Nam Tầng 9 – 10 tự đẩy thanh hành động mỗi lần phe ta dùng lửa để húc choáng kèm Đào Hoa Yêu hồi sinh: dùng Thiên Chiếu + Tu Tá Chi Nam kết liễu ngay trong lượt 1 không cho Tiểu Lộc Nam kịp húc.",
            "en": "Floor 9–10 Shishio self-pulls whenever you spend Orbs to stun-lock your team alongside Momo's revive: burst him and Momo down Turn 1 with Amaterasu + Susanoo.",
            "zh": "9～10层小鹿男随己方用火自拉条撞晕并配桃花妖复活：使用天照压血配合须佐之男单点秒杀，首回合直接终结战斗。",
        },
        "gimmick_tag": {"vi": "Tự Kéo Tốc Húc Choáng & Hồi Sinh", "en": "Self-Pull Stun & Momo Revive", "zh": "自拉条撞晕 · 桃花复活"},
        "search_aliases": "tieu loc nam shishio y chi dich giac tinh awakening of will",
        "rules": [
            {
                "vi": "Dứt điểm trong 1 lượt trước khi Tiểu Lộc Nam tích 3 tầng Sinh Sinh Bất Tức: Đừng đánh dây dưa nhiều lượt tốn lửa vì Tiểu Lộc Nam sẽ phóng lên húc choáng cả đội.",
                "en": "Finish in Turn 1 before Shishio stacks 3 charges: Multi-turn Orb-heavy teams feed Shishio's self-pull and get chain-stunned.",
                "zh": "切忌多回合频繁用火拖延：尽量在第一轮双核出手内秒杀小鹿男与桃花妖，避免叠满层数连续撞晕。",
            },
            {
                "vi": "Xử lý Đào Hoa Yêu ở P3 Tầng 10: Thiên Chiếu quét diện rộng bay Đào Hoa Yêu trước, Tu Tá Chi Nam giật hết 6 tia lên Tiểu Lộc Nam không còn ai hồi sinh.",
                "en": "Eliminate Momo on Floor 10 Wave 3: Amaterasu's AoE deletes Momo first so Susanoo's 6-hit Heavenly Might finishes Shishio permanently.",
                "zh": "十层P3优先清掉桃花妖：天照群攻先秒桃花妖，须佐之男六段天威直接带走小鹿男杜绝复活。",
            },
            {
                "vi": "Tầng 1 – 6 quái mềm và chưa húc choáng gắt: chạy 1 chủ lực Tốc > 195 + 3 phôi trống ngự trong 6–7s/tầng.",
                "en": "Floors 1–6 have low HP: sweep with solo > 195 SPD carry + 3 empty fodder in 6–7s per floor.",
                "zh": "1～6层怪物血薄，195+速单核配三白板6～7秒极速通关。",
            },
        ],
        "modes": [
            {
                "mode_key": "shishio_top100",
                "badge": {"vi": "~1p10s – 1p22s • Top 100", "en": "~1m10s – 1m22s • Top 100", "zh": "~1分10秒 – 1分22秒 · 稳前百"},
                "title": {
                    "vi": "Phương Án 1: Thiên Chiếu + Tu Tá Chi Nam Trảm Gọn Đào Hoa & Tiểu Lộc",
                    "en": "Tier 1: Amaterasu + Susanoo 1-Turn Boss & Reviver Wipe",
                    "zh": "方案一：天照清场秒桃花 + 须佐之男一轮斩鹿",
                },
                "subtitle": {
                    "vi": "Không cho Tiểu Lộc Nam kịp đẩy thanh hành động dù chỉ 1 lần ở Tầng 9 – 10",
                    "en": "Shishio never gets a single self-pulled turn on Floors 9–10",
                    "zh": "9～10层小鹿男零出手即结束战斗，全自动省心冲榜",
                },
                "stages": [
                    make_fast_early_stage("shishio_f1_6", "玉藻前"),
                    {
                        "stage_key": "shishio_f7_10",
                        "floor_badge": {"vi": "Tầng 7 – 10 (Trọng tâm)", "en": "Floors 7 – 10 (Core)", "zh": "第 7 ～ 10 层（核心）"},
                        "time_badge": {"vi": "10s – 12s / tầng", "en": "10s – 12s / floor", "zh": "10秒 – 12秒 / 层"},
                        "mechanic_note": {
                            "vi": "Thiên Chiếu (>225 Tốc, Công cao nhất) quét dọn Đào Hoa Yêu & quái phụ; Tu Tá Chi Nam (>200 Tốc) khóa thẳng Tiểu Lộc Nam dứt điểm trước khi Boss kịp lên lượt.",
                            "en": "Amaterasu (>225 SPD, Highest ATK) deletes Momo & minions; Susanoo (>200 SPD) finishes Shishio before his Move Bar fills.",
                            "zh": "225+速天照一击秒掉桃花妖与小怪，200+速须佐之男紧接锁定小鹿男完成斩杀。",
                        },
                        "team": {
                            "score_badge": {"vi": "1 Lượt Gọn • Top 100", "en": "1-Turn Clean • Top 100", "zh": "一轮速杀 · 稳进前百"},
                            "title": {
                                "vi": "[TẦNG 7 – 10] Thiên Chiếu 225+ + Tu Tá Chi Nam + Y Tà Na Mỹ + Nhân Phiên + Bất Kiến Nhạc",
                                "en": "[FLOORS 7 – 10] Amaterasu 225+ + Susanoo + Izanami + Inaba Kaguya + Fukengaku",
                                "zh": "【7～10层】225+速天照 + 须佐之男 + 伊邪那美 + 因幡 + 不见岳",
                            },
                            "speed_axis": {
                                "vi": "Thiên Chiếu (>225, Công cao nhất) > Tu Tá Chi Nam (>200) > Nguyên Lại Quang (142) > Y Tà Na Mỹ (<138) > Nhân Phiên Huy Dạ Cơ (<135) > Bất Kiến Nhạc (<130)",
                                "en": "Amaterasu (>225, Highest ATK) > Susanoo (>200) > Yorimitsu (142) > Izanami (<138) > Inaba Kaguya (<135) > Fukengaku (<130)",
                                "zh": "天照 (>225，全队最高攻) > 须佐之男 (>200) > 源赖光 (142) > 伊邪那美 (<138) > 因幡 (<135) > 不见岳 (<130)",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu"],
                            "bondling_setup": BONDLINGS["seductress"],
                            "battle_steps": {
                                "vi": [
                                    "Treo Tự Động hoàn toàn từ Tầng 7 đến hết Tầng 10, không cần đánh dấu mục tiêu thủ công.",
                                    "Nếu chưa có Tu Tá Chi Nam, thay bằng Bản Chân Tam Vĩ Hồ hoặc Thần Đọa Bát Kỳ Đại Xà (Tâm Nhãn + Hoang Khô Lâu) ở mốc Tốc > 200.",
                                ],
                                "en": [
                                    "Run 100% Full Auto across Floors 7–10 with zero manual targeting.",
                                    "Trueself Mio or Fallen God Orochi (Watcher + Odokuro, > 200 SPD) can substitute cleanly for Susanoo.",
                                ],
                                "zh": [
                                    "7～10层全程挂自动无需手动标记。",
                                    "若无须佐之男，可用200+速心荒本真三尾狐或神堕八岐大蛇平替。",
                                ],
                            },
                            "members": [
                                member(1, "天照", [S["possessor"], S["sea_moon"]], [S["odokuro"]], {"vi": "Ẩn Niệm / Hải Nguyệt + Hoang Khô Lâu", "en": "Possessor / Sea Moon + Odokuro", "zh": "隐念 / 海月 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 225, Công cao nhất đội", "en": "100% CRIT, SPD > 225, Highest ATK", "zh": "满暴，速度 > 225，全队最高攻"}, is_green_mark=True),
                                member(2, "须佐之男", [S["watcher"]], [S["odokuro"]], {"vi": "Tâm Nhãn + Hoang Khô Lâu", "en": "Watcher + Odokuro", "zh": "心眼 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Thiên Uy)", "en": "Auto (Skill 3)", "zh": "自动天威"}, {"vi": "100% Chí Mạng, Tốc > 200, hạ thẳng Tiểu Lộc Nam", "en": "100% CRIT, SPD > 200, executes Shishio", "zh": "满暴，速度 > 200，斩杀小鹿男"}),
                                member(3, "伊邪那美", [S["sea_sprite"]], [], {"vi": "Bạng Tinh", "en": "Sea Sprite", "zh": "蚌精"}, {"vi": "Tốc < 138", "en": "Base SPD (< 138)", "zh": "沉底 (<138)"}, {"vi": "Tiên cơ phá giáp", "en": "Pre-emptive DEF Shred", "zh": "先机破防"}, {"vi": "Đứng sân giảm Thủ không tốn lượt", "en": "Passive DEF shred without acting", "zh": "沉底先机破防不出手"}),
                                member(4, "因幡辉夜姬", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Công / Công / ST Chí Mạng", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "STCM tối đa, Tốc < 135", "en": "Max CRIT DMG, SPD < 135", "zh": "极限暴伤，速度 < 135"}),
                                member(5, "不见岳", ["BROKEN"], [], {"vi": "Ngự lẻ Phòng Thủ cao nhất", "en": "Broken Max DEF", "zh": "散件极限防御"}, {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"}, {"vi": "Đứng sân buff Công", "en": "Passive ATK Aura", "zh": "站场增伤"}, {"vi": "Thủ tối đa, Tốc < 130", "en": "Max DEF, SPD < 130", "zh": "极限防御，速度 < 130"}),
                            ],
                        },
                    },
                ],
            },
        ],
    },
    # 9. AOANDON
    {
        "key": "aoandon",
        "order": 9,
        "kind": "speedrun",
        "boss_cn": "青行灯",
        "boss_heroid": 266,
        "boss_avatar": "/cdn-img/shishen/266.png",
        "est_time": {"vi": "~1p15s", "en": "~1m15s", "zh": "~1分15秒"},
        "short_name": {"vi": "Thanh Hành Đăng", "en": "Aoandon", "zh": "青灯百物语"},
        "title": {
            "vi": "Thanh Đăng Bách Vật Ngữ — Tầng 1 – 10 (Chuẩn Bản Global)",
            "en": "Aoandon's Hundred Tales — Floors 1–10 Speedrun (Global Ready)",
            "zh": "青灯百物语 — 1～10层秘闻竞速攻略（国际服通用）",
        },
        "desc": {
            "vi": "Tầng cao khóa sạch Nội Tại phe ta, Xà Ma gây Hỗn Loạn và Thanh Hành Đăng hút cạn Quỷ Hỏa: dùng Nhân Phiên Huy Dạ Cơ mở kết giới Nguyện Lực chủ động + Phường Nguyện Duyên Kết Thần để miễn nhiễm hoàn toàn hút lửa & khóa nội tại!",
            "en": "Upper floors seal all ally Passives, inflict Confusion, and drain Orbs: run fast active-cast Inaba Kaguya (Wish Power cannot be drained!) + Bondweaver Enmusubi so your carries never run dry.",
            "zh": "高层封印己方全部被动、蛇魔群体混乱且青行灯吸火：采用高速主动开结界的因幡辉夜姬（愿力不被吸火！）搭配纺愿缘结神主动增伤，彻底无视被动封印与断火！",
        },
        "gimmick_tag": {"vi": "Khóa Nội Tại & Hút Quỷ Hỏa", "en": "Passive Seal & Orb Drain", "zh": "封印被动 · 吸火混乱"},
        "search_aliases": "thanh hanh dang aoandon thanh dang bach vat ngu hundred tales khoa noi tai hut lua",
        "rules": [
            {
                "vi": "Lưu ý cực quan trọng — Khóa Nội Tại ở Tầng 8 – 10: Các tướng cấp lửa/buff bằng Nội Tại (như Tọa Phu Đồng Tử, Bất Kiến Nhạc) sẽ bị mất nội tại ở tầng cao! Hãy cho Nhân Phiên Huy Dạ Cơ đeo tốc đi đầu bấm Kỹ năng 2 mở Nguyện Lực chủ động.",
                "en": "Critical Floor 8–10 rule — Ally Passives are sealed: Passive units like Zashiki or Fukengaku lose their passives! Run Inaba Kaguya at #1 SPD to actively cast Skill 2 (Wish Power Orbs cannot be drained by Aoandon).",
                "zh": "8～10层核心注意——己方被动失效：座敷、不见岳等纯被动式神在高层会被封被动！将因幡辉夜姬调至一速主动施放二技能，愿力既不吃被动也不会被青行灯吸走。",
            },
            {
                "vi": "Dùng hỗ trợ buff chủ động thay Bất Kiến Nhạc: Phường Nguyện Duyên Kết Thần (hoặc Lưu Quang Truy Nguyệt Thần / Thực Linh) tung chiêu chủ động tăng mạnh ST Chí Mạng mà không phụ thuộc nội tại.",
                "en": "Use active buffers instead of Fukengaku: Bondweaver Enmusubi (or Luminary Oitsuki / Shokurei) grants huge active CRIT DMG buffs unaffected by Passive Seal.",
                "zh": "用主动增伤替代不见岳：纺愿缘结神（或流光追月神/食灵）依靠主动技能提供高额增伤，不受被动封印影响。",
            },
            {
                "vi": "Bạng Tinh chặn Hỗn Loạn đầu trận: Đeo 1 bộ Bạng Tinh trên đội hình giúp chặn đòn Hỗn Loạn của Xà Ma nếu lỡ kéo sang lượt quái.",
                "en": "Sea Sprite blocks Serpent Confusion: Equip 1 Sea Sprite set so stray Serpent Fiend hits cannot confuse your carries.",
                "zh": "携带一套蚌精护盾，防止蛇魔出手造成群体混乱。",
            },
        ],
        "modes": [
            {
                "mode_key": "aoandon_top100",
                "badge": {"vi": "~1p14s – 1p25s • Khắc Chế Hút Lửa", "en": "~1m14s – 1m25s • Drain-Proof Top 100", "zh": "~1分14秒 – 1分25秒 · 防吸火封被动"},
                "title": {
                    "vi": "Phương Án 1: Nhân Phiên Nguyện Lực Chủ Động + SP Duyên + Thiên Chiếu + Tu Tá",
                    "en": "Tier 1: Fast Active Inaba + Bondweaver Enmusubi + Amaterasu + Susanoo",
                    "zh": "方案一：高速因幡主动愿力 + 纺愿缘结神 + 天照 + 须佐",
                },
                "subtitle": {
                    "vi": "100% kỹ năng chủ động + Nguyện Lực không thể bị Thanh Hành Đăng hút mất",
                    "en": "100% active skills + Wish Power immune to both Passive Seal and Orb Drain",
                    "zh": "全员主动技能联动 + 愿力免吸火，彻底克制青灯机制",
                },
                "stages": [
                    make_fast_early_stage("aoandon_f1_6", "玉藻前"),
                    {
                        "stage_key": "aoandon_f7_10",
                        "floor_badge": {"vi": "Tầng 7 – 10 (Chống Khóa Nội Tại)", "en": "Floors 7 – 10 (Anti-Seal)", "zh": "第 7 ～ 10 层（无视封被动）"},
                        "time_badge": {"vi": "11s – 13s / tầng", "en": "11s – 13s / floor", "zh": "11秒 – 13秒 / 层"},
                        "mechanic_note": {
                            "vi": "Nhân Phiên (>230 Tốc, Hỏa Linh) mở Nguyện Lực chủ động ➔ Phường Nguyện Duyên Kết Thần (>222 Tốc) buff Kết Duyên ➔ Thiên Chiếu + Tu Tá Chi Nam xả chiêu bằng Nguyện Lực xóa sổ Thanh Hành Đăng!",
                            "en": "Inaba (>230 SPD, Azure Basan) actively opens Wish Power ➔ Bondweaver Enmusubi (>222 SPD) buffs CRIT DMG ➔ Amaterasu & Susanoo spend Wish Power to delete Aoandon!",
                            "zh": "230+速火灵因幡主动开愿力 ➔ 222+速SP缘结神主动增伤 ➔ 天照与须佐消耗愿力一轮秒杀青行灯！",
                        },
                        "team": {
                            "score_badge": {"vi": "0% Đứt Lửa • Top 100", "en": "0% Orb Starve • Top 100", "zh": "永不断火 · 稳前百"},
                            "title": {
                                "vi": "[TẦNG 7 – 10] Nhân Phiên 230+ + Phường Nguyện Duyên Kết + Thiên Chiếu + Tu Tá + Lưu Quang Truy Nguyệt",
                                "en": "[FLOORS 7 – 10] Inaba 230+ + Bondweaver Enmusubi + Amaterasu + Susanoo + Luminary Oitsuki",
                                "zh": "【7～10层】230+速因幡 + 纺愿缘结神 + 天照 + 须佐之男 + 流光追月",
                            },
                            "speed_axis": {
                                "vi": "Nhân Phiên Huy Dạ Cơ (>230, Khóa KN2) > Phường Nguyện Duyên Kết Thần (>222) > Thiên Chiếu (>195, Công cao nhất) > Tu Tá Chi Nam (>185) > Nguyên Lại Quang (142) > Lưu Quang Truy Nguyệt Thần (<135)",
                                "en": "Inaba Kaguya (>230, Lock S2) > Bondweaver Enmusubi (>222) > Amaterasu (>195, Highest ATK) > Susanoo (>185) > Yorimitsu (142) > Luminary Oitsuki (<135)",
                                "zh": "因幡 (>230，锁二) > 纺愿缘结神 (>222) > 天照 (>195，最高攻) > 须佐 (>185) > 源赖光 (142) > 流光追月 (<135)",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu"],
                            "bondling_setup": BONDLINGS["azure_basan"],
                            "battle_steps": {
                                "vi": [
                                    "Tích xanh lên Thiên Chiếu để Phường Nguyện Duyên Kết Thần tự động buff thẳng vào chủ lực.",
                                    "Nhân Phiên khóa Kỹ năng 2 cấp Nguyện Lực đầu mỗi hồi, Thiên Chiếu + Tu Tá không bao giờ thiếu lửa dù nội tại bị khóa.",
                                ],
                                "en": [
                                    "Place Green Mark on Amaterasu so Bondweaver Enmusubi buffs your lead carry automatically.",
                                    "Lock Inaba on Skill 2 for un-drainable Wish Power every wave—Amaterasu & Susanoo never run out of Orbs.",
                                ],
                                "zh": [
                                    "绿标天照让纺愿缘结神自动定向增伤。",
                                    "因幡锁二技能每波主动补充愿力，天照与须佐全程满火力轰炸。",
                                ],
                            },
                            "members": [
                                member(1, "因幡辉夜姬", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Tốc / Công / ST Chí Mạng", "en": "SPD / ATK / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "Tốc > 230, STCM cao, chủ động mở Nguyện Lực", "en": "SPD > 230, high CDMG, active Wish Power", "zh": "速度 > 230，高暴伤主动供愿力"}),
                                member(2, "纺愿缘结神", [S["fortune_cat"]], [], {"vi": "Chiêu Tài Miêu", "en": "Fortune Cat", "zh": "招财猫"}, {"vi": "Tốc / Máu% / ST Chí Mạng", "en": "SPD / HP% / CRIT DMG", "zh": "速 / 生 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "Tốc > 222, Chí Mạng đầy, buff STCM chủ động", "en": "SPD > 222, 100% CRIT, active CDMG buff", "zh": "速度 > 222，满暴主动增伤"}),
                                member(3, "天照", [S["sea_moon"]], [S["odokuro"]], {"vi": "Hải Nguyệt + Hoang Khô Lâu", "en": "Sea Moon + Odokuro", "zh": "海月火玉 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 195, Công cao nhất, Tích Xanh", "en": "100% CRIT, SPD > 195, Highest ATK, Green Mark", "zh": "满暴，速度 > 195，最高攻，绿标"}, is_green_mark=True),
                                member(4, "须佐之男", [S["watcher"]], [S["odokuro"]], {"vi": "Tâm Nhãn + Hoang Khô Lâu", "en": "Watcher + Odokuro", "zh": "心眼 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Thiên Uy)", "en": "Auto (Skill 3)", "zh": "自动天威"}, {"vi": "100% Chí Mạng, Tốc > 185, trảm Thanh Hành Đăng", "en": "100% CRIT, SPD > 185, executes Aoandon", "zh": "满暴，速度 > 185，斩杀青行灯"}),
                                member(5, "流光追月神", [S["sea_sprite"]], [], {"vi": "Bạng Tinh", "en": "Sea Sprite", "zh": "蚌精"}, {"vi": "Máu% / Máu% / Chí Mạng", "en": "HP% / HP% / CRIT", "zh": "生 / 生 / 暴"}, {"vi": "Khiên Bạng Tinh chống Hỗn Loạn", "en": "Sea Sprite Anti-Confuse Shield", "zh": "蚌精防混乱护盾"}, {"vi": "100% Chí Mạng, Tốc < 135", "en": "100% CRIT, SPD < 135", "zh": "满暴，速度 < 135"}),
                            ],
                        },
                    },
                ],
            },
        ],
    },
    # 10. UMIBOZU
    {
        "key": "umibozu",
        "order": 10,
        "kind": "speedrun",
        "boss_cn": "海坊主",
        "boss_heroid": 247,
        "boss_avatar": "/cdn-img/shishen/247.png",
        "est_time": {"vi": "~1p02s", "en": "~1m02s", "zh": "~1分02秒"},
        "short_name": {"vi": "Hải Phường Chủ", "en": "Umibozu", "zh": "海怪的温柔"},
        "title": {
            "vi": "Hải Quái Đích Ôn Nhu — Tầng 1 – 10 (Chuẩn Bản Global)",
            "en": "Sea Monster's Tenderness — Floors 1–10 Speedrun (Global Ready)",
            "zh": "海怪的温柔 — 1～10层秘闻竞速攻略（国际服通用）",
        },
        "desc": {
            "vi": "Phó bản cơ chế hiền hòa nhất bên cạnh Hà Đồng: Hải Phường Chủ chỉ hồi máu theo sát thương gây ra và không có bất tử hay phản đòn 30%, rất dễ quét sạch 10 tầng trong ~1 phút.",
            "en": "Alongside Kappa, one of the fastest pure-burst Speedrun zones: Umibozu heals on hit with zero invincibility or passive reflection, enabling ~1-minute 10-floor sweeps.",
            "zh": "与河童并列最温柔的纯输出竞速本：无锁血无全局反伤，常规高爆发双AOE即可在1分钟左右轻松打穿十层。",
        },
        "gimmick_tag": {"vi": "Hồi Máu & Quái Mềm • Dễ Đua Top", "en": "Heal on Hit • Pure Burst Zone", "zh": "攻击回血 · 纯暴力速刷本"},
        "search_aliases": "hai phuong chu umibozu hai quai dich on nhu sea monster tenderness",
        "rules": [
            {
                "vi": "Dứt điểm trước khi Hải Phường Chủ ra chiêu: Toàn bộ khả năng hồi máu khủng của Hải Phường Chủ nằm ở lượt hành động của Boss — chỉ cần Tốc > 210 dọn trong lượt 1 là Boss biến thành bao cát.",
                "en": "Kill before Umibozu moves: Umibozu's massive team heal only triggers when he attacks—outspeed with > 210 SPD AoE carries to finish every wave Turn 1.",
                "zh": "抢在海坊主出手前秒杀：海坊主的巨量群奶需出手才能触发，210+速双输出一轮带走即可无视全部机制。",
            },
            {
                "vi": "Kẹp Thiết Thử ở Tầng 1 – 6 để tối ưu Vàng thưởng mà không hề chậm nhịp đua tốc.",
                "en": "Slot Tesso on Floors 1–6 for free +8% bonus Coins with zero time penalty.",
                "zh": "1～6层可顺带携带火灵铁鼠白嫖金币加成，不影响通关秒数。",
            },
            {
                "vi": "Dùng thẳng bộ preset Tầng 7 – 10 của Hà Đồng hoặc Cô Hoạch Điểu sang Hải Phường Chủ không cần chỉnh lại dù chỉ 1 viên ngự.",
                "en": "Reuse your exact Kappa or Ubume Floors 7–10 preset with zero Soul swaps required.",
                "zh": "可直接复用河童或姑获鸟7～10层预设，无需更换任何御魂。",
            },
        ],
        "modes": [
            {
                "mode_key": "umibozu_top100",
                "badge": {"vi": "~58s – 1p10s • Top 100", "en": "~58s – 1m10s • Top 100", "zh": "~58秒 – 1分10秒 · 极速前百"},
                "title": {
                    "vi": "Phương Án 1: Thiên Chiếu + A Tu La Dọn Bàn Siêu Tốc (2 Preset)",
                    "en": "Tier 1: Amaterasu + Asura 1-Turn Nuke (2 Presets)",
                    "zh": "方案一：天照 + 阿修罗一轮极速平推流",
                },
                "subtitle": {
                    "vi": "Hoạt ảnh cực gọn, không một con quái nào kịp ra chiêu từ Tầng 1 đến Tầng 10",
                    "en": "Ultra-short animations—zero enemy actions from Floor 1 through Floor 10",
                    "zh": "极致短动画，1至10层敌方零出手通关",
                },
                "stages": [
                    make_fast_early_stage("umibozu_f1_6", "玉藻前", include_tesso=True),
                    {
                        "stage_key": "umibozu_f7_10",
                        "floor_badge": {"vi": "Tầng 7 – 10 (Trọng tâm)", "en": "Floors 7 – 10 (Core)", "zh": "第 7 ～ 10 层（核心）"},
                        "time_badge": {"vi": "8s – 11s / tầng", "en": "8s – 11s / floor", "zh": "8秒 – 11秒 / 层"},
                        "mechanic_note": {
                            "vi": "Thiên Chiếu (>215 Tốc, Phá Thế + Hoang Khô Lâu) + A Tu La (>195 Tốc, Tâm Nhãn + Hoang Khô Lâu) thổi bay cả 3 hồi P1 – P2 – P3 trong 8–11 giây.",
                            "en": "Amaterasu (>215 SPD, Shadow + Odokuro) + Asura (>195 SPD, Watcher + Odokuro) vaporize Waves 1–3 in 8–11s.",
                            "zh": "215+速破荒天照搭配195+速心荒阿修罗，8～11秒一波带走三轮怪物。",
                        },
                        "team": {
                            "score_badge": {"vi": "~1 Phút • Top 100", "en": "~1 Minute • Top 100", "zh": "一分钟级 · 稳前百"},
                            "title": {
                                "vi": "[TẦNG 7 – 10] Thiên Chiếu 215+ + A Tu La + Y Tà Na Mỹ + Nhân Phiên + Bất Kiến Nhạc",
                                "en": "[FLOORS 7 – 10] Amaterasu 215+ + Asura + Izanami + Inaba Kaguya + Fukengaku",
                                "zh": "【7～10层】215+速天照 + 阿修罗 + 伊邪那美 + 因幡 + 不见岳",
                            },
                            "speed_axis": {
                                "vi": "Thiên Chiếu (>215, Công cao nhất) > A Tu La (>195) > Nguyên Lại Quang (142) > Y Tà Na Mỹ (<138) > Nhân Phiên Huy Dạ Cơ (<135) > Bất Kiến Nhạc (<130)",
                                "en": "Amaterasu (>215, Highest ATK) > Asura (>195) > Yorimitsu (142) > Izanami (<138) > Inaba Kaguya (<135) > Fukengaku (<130)",
                                "zh": "天照 (>215，全队最高攻) > 阿修罗 (>195) > 源赖光 (142) > 伊邪那美 (<138) > 因幡 (<135) > 不见岳 (<130)",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu"],
                            "bondling_setup": BONDLINGS["seductress"],
                            "battle_steps": {
                                "vi": [
                                    "Treo Tự Động hoàn toàn: Y Tà Na Mỹ đứng chậm kích tiên cơ phá giáp, Thiên Chiếu & A Tu La quét 1 lượt xong tầng.",
                                ],
                                "en": [
                                    "100% Full Auto: Base-SPD Izanami applies pre-emptive DEF shred while Amaterasu & Asura clear in 1 turn.",
                                ],
                                "zh": [
                                    "全程全自动：沉底那美提供先机破防，天照与阿修罗一轮清场。",
                                ],
                            },
                            "members": [
                                member(1, "天照", [S["shadow"], S["sea_moon"]], [S["odokuro"]], {"vi": "Phá Thế / Hải Nguyệt + Hoang Khô Lâu", "en": "Shadow / Sea Moon + Odokuro", "zh": "破势 / 海月 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 215, Công cao nhất đội", "en": "100% CRIT, SPD > 215, Highest ATK", "zh": "满暴，速度 > 215，全队最高攻"}, is_green_mark=True),
                                member(2, "阿修罗", [S["watcher"]], [S["odokuro"]], {"vi": "Tâm Nhãn + Hoang Khô Lâu", "en": "Watcher + Odokuro", "zh": "心眼 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 195 (thay bằng Bản Chân Tam Vĩ / SP Đại Xà)", "en": "100% CRIT, SPD > 195 (Trueself Mio / SP Orochi OK)", "zh": "满暴，速度 > 195（可换本真三尾/SP大蛇）"}),
                                member(3, "伊邪那美", [S["sea_sprite"]], [], {"vi": "Bạng Tinh", "en": "Sea Sprite", "zh": "蚌精"}, {"vi": "Tốc < 138", "en": "Base SPD (< 138)", "zh": "沉底 (<138)"}, {"vi": "Tiên cơ phá giáp", "en": "Pre-emptive DEF Shred", "zh": "先机破防"}, {"vi": "Không cần tới lượt", "en": "Zero turn animation", "zh": "不出手省动画"}),
                                member(4, "因幡辉夜姬", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Công / Công / ST Chí Mạng", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "STCM tối đa, Tốc < 135", "en": "Max CRIT DMG, SPD < 135", "zh": "极限暴伤，速度 < 135"}),
                                member(5, "不见岳", ["BROKEN"], [], {"vi": "Ngự lẻ Phòng Thủ cao nhất", "en": "Broken Max DEF", "zh": "散件极限防御"}, {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"}, {"vi": "Đứng sân buff Công", "en": "Passive ATK Aura", "zh": "站场增伤"}, {"vi": "Thủ tối đa, Tốc < 130", "en": "Max DEF, SPD < 130", "zh": "极限防御，速度 < 130"}),
                            ],
                        },
                    },
                ],
            },
        ],
    },
    # 11. ARAKAWA (BLITZ / BÁCH CHIẾN)
    {
        "key": "arakawa",
        "order": 11,
        "kind": "blitz",
        "boss_cn": "荒川之主",
        "boss_heroid": 248,
        "boss_avatar": "/cdn-img/shishen/248.png",
        "est_time": {"vi": "~15s • 2 Kéo 3", "en": "~15s • 2+3 Carry", "zh": "~15秒 · 二带三"},
        "short_name": {"vi": "Hoang Xuyên Chi Chủ", "en": "Lord Arakawa", "zh": "荒川之怒"},
        "title": {
            "vi": "Hoang Xuyên Chi Nộ — Phó Bản Bách Chiến Kéo 3 Phôi (Chuẩn Global)",
            "en": "Arakawa's Fury — Blitz Challenge 2-Core + 3-Fodder Carry (Global Ready)",
            "zh": "荒川之怒 · 百战 — 十层二带三满奖励速刷攻略（国际服通用）",
        },
        "desc": {
            "vi": "Luật Bách Chiến: Mỗi Thức Thần thắng Tầng 10 chỉ tính điểm 1 lần/ngày. Sử dụng bộ khung 2 Trụ Cột kéo 3 Phôi đổi lượt (Thiên Chiếu + Nhân Phiên hoặc Lộc Minh + Họa Tân Thần) giúp gom đủ mốc thưởng ngày chỉ sau vài ván!",
            "en": "Blitz Rule: Each unique Shikigami clearing Floor 10 counts once per day. Run a 2-Core + 3-Rotating-Fodder shell (Amaterasu + Inaba or Warden Otakemaru + Magatsuhi) to cap daily Blitz milestones in minutes!",
            "zh": "百战规则：每日在十层获胜的式神不可重复计入次数。采用「双核心二带三换狗粮」体系（天照+因幡 或 麓丸+祸津神），几局即可轻松拿满每日百战勾玉与皮肤券奖励！",
        },
        "gimmick_tag": {"vi": "Kéo 3 Tướng Mới Mỗi Ván", "en": "Rotate 3 Units Per Run", "zh": "每局轮换3名未出战式神"},
        "search_aliases": "hoang xuyen chi no arakawa fury bach chien blitz keo phoi",
        "rules": [
            {
                "vi": "Mẹo ăn điểm Bách Chiến nhanh gấp 3 lần: Nếu dùng 2 trụ cột mạnh kéo 3 Thức Thần phôi mỗi trận ở Tầng 10, mỗi ván thắng đầu tiên tính đủ 5/5 điểm, các ván sau chỉ cần thay 3 vị trí phôi là +3 Thức Thần/ván!",
                "en": "3x faster Blitz progression: Keep 2 strong carries fixed and swap 3 unbuilt Shikigami slots after every Floor-10 clear to earn +3 unique Shikigami clears per run!",
                "zh": "三倍效率刷满百战：固定2名强力核心不变，每局仅替换其余3个位置的式神（N卡/R卡白板均可），每局稳定+3百战人数！",
            },
            {
                "vi": "Tránh kích hoạt cú cắn phản kích của Hoang Xuyên: Hoang Xuyên Tầng 10 nhảy lên cắn sốc sát thương khi phe ta dùng Quỷ Hỏa thông thường — dùng Nguyện Lực của Nhân Phiên hoặc Lộc Minh hóa Quy Ảnh (0 lửa) là khắc chế tuyệt đối.",
                "en": "Avoid triggering Arakawa's counter-chomp: Floor-10 Arakawa punishes normal Orb spending—Inaba's Wish Power and transformed Warden Otakemaru (0 Orbs) bypass his trigger!",
                "zh": "规避十层荒川吞噬反击：荒川针对常规鬼火施法触发高伤反击，使用因幡愿力或麓丸变身归骸免火输出即可完美规避。",
            },
            {
                "vi": "Bắt buộc Thức Thần khác tên (không tính trùng bản sao): Hai con Sơn Thố chỉ tính 1 lần trong ngày, hãy lọc danh sách Thức Thần R/SR chưa đánh trong giao diện chọn tướng Bách Chiến.",
                "en": "Unique Shikigami IDs only: Duplicate copies of the same Shikigami only count once per day—use the in-game 'Unused Today' filter when swapping your 3 fodder slots.",
                "zh": "同名式神当日不重复计数：换阵时直接在式神录勾选「今日未出战」筛选，依次塞满3个陪跑位即可。",
            },
        ],
        "modes": [
            {
                "mode_key": "arakawa_blitz_safe",
                "badge": {"vi": "100% Thắng • 2 Trụ Kéo 3 Phôi", "en": "100% Win • 2-Core + 3-Fodder", "zh": "100%稳过 · 麓祸二带三"},
                "title": {
                    "vi": "Phương Án 1: Lộc Minh Đại Nhạc Hoàn + Họa Tân Thần Kéo 3 Phôi Bất Kỳ",
                    "en": "Tier 1: Warden Otakemaru + Magatsuhi Carrying Any 3 Rotating Units",
                    "zh": "方案一：麓铭大岳丸 + 蚌精祸津神二带三无脑挂机流",
                },
                "subtitle": {
                    "vi": "3 phôi nằm xuống càng tốt — lập tức kích Lộc Minh hóa Quy Ảnh miễn đóng băng và quét sạch Hoang Xuyên!",
                    "en": "Fodder dying actually helps—3 deaths instantly transform Warden Otakemaru into immune Snakeling form to solo Floor 10!",
                    "zh": "三名白板阵亡反而瞬间触发麓丸变身归骸免疫冰冻，零火群攻稳定清光十层荒川！",
                },
                "stages": [
                    {
                        "stage_key": "arakawa_f10_carry3",
                        "floor_badge": {"vi": "Tầng 10 Bách Chiến (2 Kéo 3)", "en": "Floor 10 Blitz (2 Carry 3)", "zh": "第 10 层百战（二带三）"},
                        "time_badge": {"vi": "+3 Tướng / ván (~25s)", "en": "+3 Units / run (~25s)", "zh": "+3人数 / 局（~25秒）"},
                        "mechanic_note": {
                            "vi": "Giữ cố định Lộc Minh Đại Nhạc Hoàn + Họa Tân Thần (hoặc SP Tửu Thôn), 3 ô còn lại thay bằng bất kỳ Thức Thần N/R/SR/SSR nào chưa xuất chiến hôm nay!",
                            "en": "Keep Warden Otakemaru + Magatsuhi fixed, and swap the 3 remaining slots every match with any 'Unused Today' Shikigami!",
                            "zh": "固定麓铭大岳丸与祸津神不动，其余3个席位每把更换为「今日未出战」的任意1级白板式神即可！",
                        },
                        "team": {
                            "score_badge": {"vi": "Bách Chiến • 2 Kéo 3", "en": "Blitz Carry • 2+3", "zh": "百战低保神器 · 二带三"},
                            "title": {
                                "vi": "[TẦNG 10 BÁCH CHIẾN] Lộc Minh Đại Nhạc Hoàn + Họa Tân Thần + 3 Ô Đổi Thức Thần Mỗi Trận",
                                "en": "[FLOOR 10 BLITZ] Warden Otakemaru + Magatsuhi + 3 Rotating Unused Shikigami Slots",
                                "zh": "【十层百战】麓铭大岳丸 + 蚌精祸津神 + 三个每日轮换陪跑位",
                            },
                            "speed_axis": {
                                "vi": "Lộc Minh Đại Nhạc Hoàn (>135) > An Bội Tình Minh (128, Tinh + Thủ) > Họa Tân Thần (<126) > 3 Thức Thần Đổi Lượt Bất Kỳ",
                                "en": "Warden Otakemaru (>135) > Seimei (128, Star + Protect) > Magatsuhi (<126) > 3 Rotating Unused Shikigami",
                                "zh": "麓铭大岳丸 (>135) > 晴明 (128，星+盾) > 祸津神 (<126) > 任意三名轮换未出战式神",
                            },
                            "champion_setup": CHAMPIONS["seimei"],
                            "bondling_setup": BONDLINGS["tomb_guard"],
                            "battle_steps": {
                                "vi": [
                                    "Vào trận bật Tự Động hoàn toàn: 1 trong 3 phôi có thể đeo sẵn 1 bộ Hỏa Linh cấp 1 nếu muốn Lộc Minh ra chiêu ngay hồi đầu.",
                                    "Ở P3 dù Hoang Xuyên hạ gục cả 3 phôi, Lộc Minh lập tức hóa Quy Ảnh miễn đóng băng, hồi máu và tự quét sạch Hoang Xuyên không tốn 1 giọt lửa!",
                                    "Xong trận bấm chuẩn bị lại, tháo 3 phôi vừa thắng ra và lắp 3 Thức Thần 'Hôm nay chưa ra trận' mới vào.",
                                ],
                                "en": [
                                    "Full Auto: Optionally put an un-leveled Azure Basan preset on 1 fodder slot for faster Wave 1-2 AoE.",
                                    "On Wave 3, if Arakawa KOs your 3 fodder units, Otakemaru instantly transforms into immune Snakeling state and solos Arakawa for 0 Orbs!",
                                    "After each win, swap out the 3 fodder slots for 3 fresh 'Unused Today' Shikigami.",
                                ],
                                "zh": [
                                    "进场全程挂自动：可给其中一个狗粮位预设套一套火灵方便前两波开大。",
                                    "P3荒川击杀狗粮后立刻触发麓丸变身归骸，免疫雪女冰冻且零火群攻稳杀荒川。",
                                    "每局结算后仅把3个陪跑位换成新的「今日未出战」式神继续下一把。",
                                ],
                            },
                            "members": [
                                member(1, "麓铭大岳丸", [S["kyokotsu"], S["nightwing"]], [S["odokuro"]], {"vi": "Cuồng Cốt / Bức Dực + Hoang Khô Lâu", "en": "Kyokotsu / Nightwing + Odokuro", "zh": "狂骨 / 蝠翼 + 荒骷髅"}, {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Tự động (Hóa Quy Ảnh)", "en": "Auto (Snakeling)", "zh": "自动妖术（变身归骸）"}, {"vi": "100% Chí Mạng, Tốc > 135, gánh trọn Tầng 10 một mình", "en": "100% CRIT, SPD > 135, solos Floor 10 effortlessly", "zh": "满暴，速度 > 135，归骸形态单刷十层"}, is_green_mark=True),
                                member(2, "祸津神", [S["sea_sprite"]], [], {"vi": "Bạng Tinh", "en": "Sea Sprite", "zh": "蚌精"}, {"vi": "Máu% / Máu% / Chí Mạng", "en": "HP% / HP% / CRIT", "zh": "生 / 生 / 暴"}, {"vi": "Khiên bảo kê & tăng ST", "en": "Shield & DMG Amp", "zh": "护盾防冻兼增伤"}, {"vi": "100% Chí Mạng, chống đóng băng hồi đầu", "en": "100% CRIT, blocks Wave-1 freeze", "zh": "满暴蚌精防开局冰冻"}),
                                member(3, "座敷童子", [S["azure"]], [], {"vi": "Hỏa Linh (Phôi đổi mỗi trận #1)", "en": "Azure Basan (Rotating Slot #1)", "zh": "火灵（轮换陪跑位 #1）"}, {"vi": "Cấp 1 bất kỳ", "en": "Lv.1 Any", "zh": "1级白板均可"}, {"vi": "Đổi tướng mới mỗi trận", "en": "Swap After Each Win", "zh": "每局更换未出战式神"}, {"vi": "Vị trí đổi lượt 1 — thay bằng tướng chưa đánh hôm nay", "en": "Rotating Slot #1 — swap for Unused Today unit", "zh": "轮换位1：每把替换为未出战式神"}, custom_name={"vi": "Ô Đổi Tướng #1 (Đeo Hỏa Linh)", "en": "Rotating Slot #1 (Azure Basan)", "zh": "轮换式神位 #1（套火灵）"}),
                                member(4, "山兔", ["BROKEN"], [], {"vi": "Trống ngự (Phôi đổi mỗi trận #2)", "en": "Unequipped (Rotating Slot #2)", "zh": "空御魂（轮换陪跑位 #2）"}, {"vi": "Cấp 1 bất kỳ", "en": "Lv.1 Any", "zh": "1级白板"}, {"vi": "Đổi tướng mới mỗi trận", "en": "Swap After Each Win", "zh": "每局更换未出战式神"}, {"vi": "Vị trí đổi lượt 2 — chết càng nhanh Lộc Minh hóa hình càng sớm", "en": "Rotating Slot #2 — dying speeds up Otakemaru transform", "zh": "轮换位2：阵亡可加速麓丸变身"}, custom_name={"vi": "Ô Đổi Tướng #2 (Trống Ngự)", "en": "Rotating Slot #2 (Empty)", "zh": "轮换式神位 #2（空御魂）"}),
                                member(5, "三尾狐", ["BROKEN"], [], {"vi": "Trống ngự (Phôi đổi mỗi trận #3)", "en": "Unequipped (Rotating Slot #3)", "zh": "空御魂（轮换陪跑位 #3）"}, {"vi": "Cấp 1 bất kỳ", "en": "Lv.1 Any", "zh": "1级白板"}, {"vi": "Đổi tướng mới mỗi trận", "en": "Swap After Each Win", "zh": "每局更换未出战式神"}, {"vi": "Vị trí đổi lượt 3 — gom +3 điểm Bách Chiến mỗi ván", "en": "Rotating Slot #3 — earns +3 Blitz count per clear", "zh": "轮换位3：每把轻松+3百战计数"}, custom_name={"vi": "Ô Đổi Tướng #3 (Trống Ngự)", "en": "Rotating Slot #3 (Empty)", "zh": "轮换式神位 #3（空御魂）"}),
                            ],
                        }
                    }
                ],
            },
            {
                "mode_key": "arakawa_blitz_fast",
                "badge": {"vi": "~15s / ván • Đua Hạng Bách Chiến", "en": "~15s / run • Blitz Ranking", "zh": "~15秒 / 局 · 百战冲榜速刷"},
                "title": {
                    "vi": "Phương Án 2: Thiên Chiếu + Nhân Phiên Kéo 3 Phôi Dọn 1 Lượt",
                    "en": "Tier 2: High-Spec Amaterasu + Inaba Kaguya 2-Carry-3 Speed Clear",
                    "zh": "方案二：高配天照 + 因幡辉夜姬二带三极速流",
                },
                "subtitle": {
                    "vi": "Dành cho người có Thiên Chiếu ngự khỏe muốn vừa kéo 3 phôi vừa lấy thời gian đẹp đua bảng Bách Chiến",
                    "en": "For endgame Amaterasu owners who want 15s Floor-10 clears while rotating 3 fodder slots",
                    "zh": "适合高面板天照玩家，兼顾二带三拿奖励与百战竞速排名",
                },
                "stages": [
                    {
                        "stage_key": "arakawa_f10_amaterasu",
                        "floor_badge": {"vi": "Tầng 10 Đua Tốc Bách Chiến", "en": "Floor 10 Fast Blitz", "zh": "第 10 层极速二带三"},
                        "time_badge": {"vi": "14s – 18s / ván", "en": "14s – 18s / run", "zh": "14秒 – 18秒 / 局"},
                        "mechanic_note": {
                            "vi": "Thiên Chiếu (>225 Tốc) dùng Nguyện Lực từ Nhân Phiên dọn thẳng Hoang Xuyên trước khi Boss kịp cắn phản kích.",
                            "en": "Amaterasu (>225 SPD) spends Inaba's Wish Power to wipe Arakawa before he can counter-attack.",
                            "zh": "225+速天照消耗因幡愿力先手两连大招清场，不触发荒川鬼火反击。",
                        },
                        "team": {
                            "score_badge": {"vi": "15s / Ván • 2 Kéo 3", "en": "15s / Run • 2+3", "zh": "15秒一局 · 极速二带三"},
                            "title": {
                                "vi": "[TẦNG 10 NHANH] Thiên Chiếu 225+ + Nhân Phiên Hỏa Linh + 3 Ô Đổi Thức Thần Mỗi Trận",
                                "en": "[FAST FLOOR 10] Amaterasu 225+ + Azure Basan Inaba + 3 Rotating Unused Slots",
                                "zh": "【十层速刷】225+速天照 + 火灵因幡 + 三个每日轮换陪跑位",
                            },
                            "speed_axis": {
                                "vi": "Thiên Chiếu (>225) > Nguyên Lại Quang (142) > Nhân Phiên Huy Dạ Cơ (<135) > 3 Thức Thần Đổi Lượt (<125)",
                                "en": "Amaterasu (>225) > Yorimitsu (142) > Inaba Kaguya (<135) > 3 Rotating Fodder (<125)",
                                "zh": "天照 (>225) > 源赖光 (142) > 因幡 (<135) > 三名轮换陪跑式神 (<125)",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu"],
                            "bondling_setup": BONDLINGS["tomb_guard"],
                            "battle_steps": {
                                "vi": [
                                    "1 trong 3 phôi có thể mang Bạng Tinh để chặn băng đầu hồi, Thiên Chiếu kết hợp Nguyên Lại Quang dọn sạch P3.",
                                ],
                                "en": [
                                    "Optionally put Sea Sprite on 1 rotating slot while Amaterasu + Yorimitsu burst through Wave 3.",
                                ],
                                "zh": [
                                    "其中一个轮换位可套蚌精防开局减速，天照配合源赖光血之契迅速斩杀荒川。",
                                ],
                            },
                            "members": [
                                member(1, "天照", [S["sea_moon"], S["possessor"]], [S["odokuro"]], {"vi": "Hải Nguyệt / Ẩn Niệm + Hoang Khô Lâu", "en": "Sea Moon / Possessor + Odokuro", "zh": "海月 / 隐念 + 荒骷髅"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动三技能"}, {"vi": "100% Chí Mạng, Tốc > 225, Công×STCM cao", "en": "100% CRIT, SPD > 225, high ATK×CDMG", "zh": "满暴，速度 > 225，高面板主C"}, is_green_mark=True),
                                member(2, "因幡辉夜姬", [S["azure"]], [], {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {"vi": "Công / Công / ST Chí Mạng", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"}, {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁二技能"}, {"vi": "STCM tối đa, cấp Nguyện Lực không kích nội tại Hoang Xuyên", "en": "Max CRIT DMG, Wish Power avoids Arakawa trigger", "zh": "极限暴伤供愿力"}),
                                member(3, "铁鼠", [S["sea_sprite"]], [], {"vi": "Bạng Tinh (Ô Đổi Tướng #1)", "en": "Sea Sprite (Rotating Slot #1)", "zh": "蚌精（轮换陪跑位 #1）"}, {"vi": "Tùy ý", "en": "Any", "zh": "任意"}, {"vi": "Đổi tướng mỗi trận", "en": "Swap After Win", "zh": "每局更换"}, {"vi": "Thay bằng Thức Thần chưa đánh hôm nay", "en": "Swap for Unused Today unit", "zh": "替换为今日未出战式神"}, custom_name={"vi": "Ô Đổi Tướng #1 (Bạng Tinh)", "en": "Rotating Slot #1 (Sea Sprite)", "zh": "轮换式神位 #1（套蚌精）"}),
                                member(4, "山兔", ["BROKEN"], [], {"vi": "Trống ngự (Ô Đổi Tướng #2)", "en": "Empty (Rotating Slot #2)", "zh": "空御魂（轮换陪跑位 #2）"}, {"vi": "Cấp 1 bất kỳ", "en": "Lv.1 Any", "zh": "1级白板"}, {"vi": "Đổi tướng mỗi trận", "en": "Swap After Win", "zh": "每局更换"}, {"vi": "Thay bằng Thức Thần chưa đánh hôm nay", "en": "Swap for Unused Today unit", "zh": "替换为今日未出战式神"}, custom_name={"vi": "Ô Đổi Tướng #2 (Trống Ngự)", "en": "Rotating Slot #2 (Empty)", "zh": "轮换式神位 #2（空御魂）"}),
                                member(5, "三尾狐", ["BROKEN"], [], {"vi": "Trống ngự (Ô Đổi Tướng #3)", "en": "Empty (Rotating Slot #3)", "zh": "空御魂（轮换陪跑位 #3）"}, {"vi": "Cấp 1 bất kỳ", "en": "Lv.1 Any", "zh": "1级白板"}, {"vi": "Đổi tướng mỗi trận", "en": "Swap After Win", "zh": "每局更换"}, {"vi": "Thay bằng Thức Thần chưa đánh hôm nay", "en": "Swap for Unused Today unit", "zh": "替换为今日未出战式神"}, custom_name={"vi": "Ô Đổi Tướng #3 (Trống Ngự)", "en": "Rotating Slot #3 (Empty)", "zh": "轮换式神位 #3（空御魂）"}),
                            ],
                        }
                    }
                ],
            },
        ],
    },
    # 12. KAMAITACHI (BLITZ / BÁCH CHIẾN)
    {
        "key": "kamaitachi",
        "order": 12,
        "kind": "blitz",
        "boss_cn": "镰鼬",
        "boss_heroid": 261,
        "boss_avatar": "/cdn-img/shishen/261.png",
        "est_time": {"vi": "~16s • 2 Kéo 3", "en": "~16s • 2+3 Carry", "zh": "~16秒 · 二带三"},
        "short_name": {"vi": "Liêm Dứu", "en": "Kamaitachi", "zh": "夏之风物诗"},
        "title": {
            "vi": "Hạ Chi Phong Vật Thi — Phó Bản Bách Chiến Kéo 3 Phôi (Chuẩn Global)",
            "en": "Summer Wind Poem — Blitz Challenge 2-Core + 3-Fodder Carry (Global Ready)",
            "zh": "夏之风物诗 · 百战 — 十层二带三克制多动扣火攻略（国际服通用）",
        },
        "desc": {
            "vi": "Xà Ma chém trừ sạch Quỷ Hỏa còn 3 anh em Liêm Dứu kéo tốc đa động gõ choáng liên hồi: dùng Quý (ra chiêu không tốn lửa — Liêm Dứu càng đa động càng bị Thu Thần nổ chết!) + Họa Tân Thần kéo 3 phôi siêu nhàn!",
            "en": "Serpent Fiends drain all Orbs while 3 Kamaitachi brothers chain extra turns: counter with 0-Orb Shiki (every extra turn Kamaitachi takes detonates Autumn damage!) + Magatsuhi carrying 3 fodder units!",
            "zh": "蛇魔攻击扣光鬼火且三只镰鼬疯狂多动拉条眩晕：采用免火施法的季（镰鼬越是多动越疯狂触发秋神扣血自毙！）搭配祸津神护盾二带三无脑通关！",
        },
        "gimmick_tag": {"vi": "Trừ Lửa & Đa Động • 2 Kéo 3", "en": "Orb Drain & Extra Turns • 2+3", "zh": "扣火多动 · 二带三"},
        "search_aliases": "liem duu kamaitachi ha chi phong vat thi summer wind poem bach chien blitz da dong",
        "rules": [
            {
                "vi": "Quý là thiên địch số 1 của Liêm Dứu Bách Chiến: Kỹ năng của Quý tốn 0 Quỷ Hỏa (vô hiệu hóa Xà Ma trừ lửa), và mỗi lần 3 anh em Liêm Dứu nhảy đa động sẽ tự ăn sát thương Thu Thần liên tiếp cho tới chết!",
                "en": "Shiki hard-counters Kamaitachi Blitz: Her skills cost 0 Orbs (ignoring Orb drain), and every extra turn the Kamaitachi brothers take triggers her Autumn field damage until they KO themselves!",
                "zh": "季是镰鼬百战天敌：技能零鬼火消耗彻底无视蛇魔扣火，且三兄弟每次多动再动都会吃满秋神追加伤害自己动死自己！",
            },
            {
                "vi": "Giữ cố định 2 vị trí Quý + Họa Tân Thần (hoặc Lộc Minh + Họa Tân Thần) và xoay vòng 3 ô phôi 'Hôm nay chưa xuất chiến' để gom +3 mốc Bách Chiến mỗi ván.",
                "en": "Keep Shiki + Magatsuhi fixed and swap the 3 remaining slots with 'Unused Today' Shikigami after every win for +3 Blitz clears per match.",
                "zh": "固定季与祸津神两个位置不动，每把仅更换其余3个未出战式神席位，轻松拿满全档百战奖励。",
            },
            {
                "vi": "Nếu muốn đua Bảng Xếp Hạng Thời Gian Bách Chiến (1 ván nhanh nhất với đội hình mạnh nhất): mang 5 tướng chính Thiên Chiếu + Tu Tá + SP Diện Linh Khí + Nhân Phiên + Bất Kiến Nhạc đánh đúng 1 ván lấy thành tích ~12s!",
                "en": "For Blitz Speed Leaderboard ranking: run 1 full 5-unit power match (Void Menreiki + Amaterasu + Susanoo + Inaba + Fukengaku) once to post a ~12s record, then return to 2+3 fodder runs!",
                "zh": "冲百战竞速榜小技巧：每天可先用一套五人满配（空面+天照+须佐+因幡+不见岳）打一把12秒刷出最快纪录，随后切回二带三刷满人数奖励。",
            },
        ],
        "modes": [
            {
                "mode_key": "kama_blitz_shiki",
                "badge": {"vi": "0 Tốn Lửa • 2 Kéo 3 Nhàn Nhất", "en": "0-Orb Counter • 2 Carry 3", "zh": "零火天敌 · 季祸二带三"},
                "title": {
                    "vi": "Phương Án 1: Quý + Họa Tân Thần Kéo 3 Phôi Đổi Lượt (Tự Động 100%)",
                    "en": "Tier 1: Shiki + Magatsuhi Carrying Any 3 Rotating Fodder Slots",
                    "zh": "方案一：季 + 蚌精祸津神二带三克制多动挂机流",
                },
                "subtitle": {
                    "vi": "Liêm Dứu càng kéo tốc đa động càng nổ Thu Thần chết lẹ, không bao giờ sợ hết lửa",
                    "en": "Kamaitachi's extra turns trigger Shiki's Autumn blasts repeatedly with 0 Orbs needed",
                    "zh": "镰鼬越拉条多动死得越快，全程零火消耗稳拿满额百战奖励",
                },
                "stages": [
                    {
                        "stage_key": "kama_f10_shiki",
                        "floor_badge": {"vi": "Tầng 10 Bách Chiến (2 Kéo 3)", "en": "Floor 10 Blitz (2 Carry 3)", "zh": "第 10 层百战（二带三）"},
                        "time_badge": {"vi": "+3 Tướng / ván (~22s)", "en": "+3 Units / run (~22s)", "zh": "+3人数 / 局（~22秒）"},
                        "mechanic_note": {
                            "vi": "Quý (>210 Tốc, 0% Chí Mạng) mở kết giới Thu Thần ngay đầu hồi; Họa Tân Thần dựng khiên chống choáng, 3 ô còn lại thay phôi mới sau mỗi trận thắng.",
                            "en": "Shiki (>210 SPD, 0% CRIT) opens her Autumn domain Turn 1 while Magatsuhi shields against stuns; rotate 3 fresh fodder units every win.",
                            "zh": "210+速零暴季开局展开秋神结界，蚌精祸津神防晕护航，其余3席每把轮换未出战白板。",
                        },
                        "team": {
                            "score_badge": {"vi": "Khắc Chế Đa Động • 2+3", "en": "Anti-Extra-Turn • 2+3", "zh": "多动克星 · 二带三"},
                            "title": {
                                "vi": "[TẦNG 10 BÁCH CHIẾN] Quý 0% Chí Mạng + Họa Tân Thần Bạng Tinh + 3 Ô Đổi Thức Thần Mỗi Trận",
                                "en": "[FLOOR 10 BLITZ] 0-CRIT Shiki + Sea Sprite Magatsuhi + 3 Rotating Unused Slots",
                                "zh": "【十层百战】零暴季 + 蚌精祸津神 + 三个每日轮换陪跑位",
                            },
                            "speed_axis": {
                                "vi": "Quý (>210) > An Bội Tình Minh (128, Tinh + Thủ) > Họa Tân Thần (<126) > 3 Thức Thần Đổi Lượt Bất Kỳ",
                                "en": "Shiki (>210) > Seimei (128, Star + Protect) > Magatsuhi (<126) > 3 Rotating Unused Shikigami",
                                "zh": "季 (>210) > 晴明 (128，星+盾) > 祸津神 (<126) > 任意三名轮换未出战式神",
                            },
                            "champion_setup": CHAMPIONS["seimei"],
                            "bondling_setup": BONDLINGS["seductress"],
                            "battle_steps": {
                                "vi": [
                                    "Vào trận bật Tự Động: Quý không cần bất kỳ viên Quỷ Hỏa nào từ đồng đội nên cả 3 phôi đều để trống ngự hồn thoải mái.",
                                    "Sau mỗi chiến thắng Tầng 10, thay 3 vị trí phôi bằng 3 Thức Thần 'Hôm nay chưa ra trận' mới để gom đủ mốc thưởng.",
                                ],
                                "en": [
                                    "Full Auto: Because Shiki requires 0 Orbs, all 3 rotating fodder slots can stay completely unequipped.",
                                    "Swap the 3 fodder slots for fresh 'Unused Today' Shikigami after each clear.",
                                ],
                                "zh": [
                                    "全程挂自动：季完全不需要队友供火，三个轮换陪跑位全部空御魂直接上阵即可。",
                                    "每局获胜后替换3名「今日未出战」式神即可快速刷满当日百战档位。",
                                ],
                            },
                            "members": [
                                member(1, "季", [S["tomb_guard"], S["possessor"]], [S["songstress"]], {"vi": "Trấn Mộ Thú / Ẩn Niệm + Ca Cơ", "en": "Tomb Guard / Possessor + Songstress", "zh": "镇墓兽 / 隐念 + 歌姬"}, {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"}, {"vi": "Tự động (0 Quỷ Hỏa)", "en": "Auto (0 Orbs)", "zh": "自动妖术（免鬼火）"}, {"vi": "0% Chí Mạng, Tốc > 210, dồn tối đa Công & STCM", "en": "0% CRIT, SPD > 210, max ATK & CRIT DMG", "zh": "零暴击，速度 > 210，极限攻暴伤"}, is_green_mark=True),
                                member(2, "祸津神", [S["sea_sprite"]], [], {"vi": "Bạng Tinh", "en": "Sea Sprite", "zh": "蚌精"}, {"vi": "Máu% / Máu% / Chí Mạng", "en": "HP% / HP% / CRIT", "zh": "生 / 生 / 暴"}, {"vi": "Khiên chặn choáng & trừ lửa", "en": "Anti-Stun Shield", "zh": "护盾防锤晕"}, {"vi": "100% Chí Mạng, có thể thay bằng Lộc Minh hoặc SP Tửu Bạng Tinh", "en": "100% CRIT (Warden Otakemaru or SP Shuten also works)", "zh": "满暴（可换麓丸或蚌精鬼吞）"}),
                                member(3, "座敷童子", ["BROKEN"], [], {"vi": "Trống ngự (Ô Đổi Tướng #1)", "en": "Empty (Rotating Slot #1)", "zh": "空御魂（轮换陪跑位 #1）"}, {"vi": "Cấp 1 bất kỳ", "en": "Lv.1 Any", "zh": "1级白板"}, {"vi": "Đổi tướng mỗi trận", "en": "Swap After Win", "zh": "每局更换"}, {"vi": "Thay bằng Thức Thần chưa đánh hôm nay", "en": "Swap for Unused Today unit", "zh": "替换为今日未出战式神"}, custom_name={"vi": "Ô Đổi Tướng #1 (Trống Ngự)", "en": "Rotating Slot #1 (Empty)", "zh": "轮换式神位 #1（空御魂）"}),
                                member(4, "山兔", ["BROKEN"], [], {"vi": "Trống ngự (Ô Đổi Tướng #2)", "en": "Empty (Rotating Slot #2)", "zh": "空御魂（轮换陪跑位 #2）"}, {"vi": "Cấp 1 bất kỳ", "en": "Lv.1 Any", "zh": "1级白板"}, {"vi": "Đổi tướng mỗi trận", "en": "Swap After Win", "zh": "每局更换"}, {"vi": "Thay bằng Thức Thần chưa đánh hôm nay", "en": "Swap for Unused Today unit", "zh": "替换为今日未出战式神"}, custom_name={"vi": "Ô Đổi Tướng #2 (Trống Ngự)", "en": "Rotating Slot #2 (Empty)", "zh": "轮换式神位 #2（空御魂）"}),
                                member(5, "三尾狐", ["BROKEN"], [], {"vi": "Trống ngự (Ô Đổi Tướng #3)", "en": "Empty (Rotating Slot #3)", "zh": "空御魂（轮换陪跑位 #3）"}, {"vi": "Cấp 1 bất kỳ", "en": "Lv.1 Any", "zh": "1级白板"}, {"vi": "Đổi tướng mỗi trận", "en": "Swap After Win", "zh": "每局更换"}, {"vi": "Thay bằng Thức Thần chưa đánh hôm nay", "en": "Swap for Unused Today unit", "zh": "替换为今日未出战式神"}, custom_name={"vi": "Ô Đổi Tướng #3 (Trống Ngự)", "en": "Rotating Slot #3 (Empty)", "zh": "轮换式神位 #3（空御魂）"}),
                            ],
                        }
                    }
                ],
            },
        ],
    },
]

ALL_ZONES = [YOTO_ZONE, *OTHER_ZONES]

# Strict Validation Pass
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
VI_DIAC_RE = re.compile(
    r"[àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ"
    r"ÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴĐ]"
)

errors = []


def check_i18n_node(node, path="root"):
    if isinstance(node, dict):
        if set(node.keys()) == {"vi", "en", "zh"}:
            for lg in ("vi", "en", "zh"):
                val = node[lg]
                texts = val if isinstance(val, list) else [val]
                for s in texts:
                    assert isinstance(s, str), f"Non-string at {path}.{lg}"
                    if lg in ("vi", "en") and CJK_RE.search(s):
                        errors.append(f"CJK leak in {lg} at {path}: {s}")
                    if lg in ("en", "zh") and VI_DIAC_RE.search(s):
                        errors.append(f"VI diacritic leak in {lg} at {path}: {s}")
        else:
            if "cn_key" in node:
                if node["cn_key"] not in HERO_BY_CN:
                    errors.append(f"Missing hero cn_key at {path}: {node['cn_key']}")
            for ik in ("four_icons", "two_icons"):
                for ic in node.get(ik, []):
                    if ic == "BROKEN":
                        continue
                    rel = ic.lstrip("/")
                    disk1 = os.path.join(PUBLIC_DIR, *rel.split("/"))
                    disk2 = os.path.join(ROOT, "data", "img_cache", *rel.replace("cdn-img/", "").split("/"))
                    if not (os.path.isfile(disk1) or os.path.isfile(disk2)):
                        errors.append(f"Missing icon file at {path}.{ik}: {ic}")
            for k, v in node.items():
                if k == "cn_key":
                    continue
                check_i18n_node(v, f"{path}.{k}")
    elif isinstance(node, list):
        for idx, item in enumerate(node):
            check_i18n_node(item, f"{path}[{idx}]")


check_i18n_node(ALL_ZONES)
if errors:
    print("VALIDATION FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

PAYLOAD = {
    "version": "2026.12.31",
    "count": len(ALL_ZONES),
    "zones": ALL_ZONES,
}

json_out_path = os.path.join(PUBLIC_DIR, "data", "secret_zones_i18n.json")
with open(json_out_path, "w", encoding="utf-8") as f:
    json.dump(PAYLOAD, f, ensure_ascii=False, indent=2)

js_out_path = os.path.join(PUBLIC_DIR, "secret_zones_data.js")
with open(js_out_path, "w", encoding="utf-8") as f:
    f.write("// Auto-generated 12-Dungeon Weekly Secret Zone Speedrun & Blitz Compendium (VI / EN / ZH)\n")
    f.write("window.ONMYOJI_SECRET_ZONES = ")
    json.dump(ALL_ZONES, f, ensure_ascii=False)
    f.write(";\n")

total_stages = sum(len(m["stages"]) for z in ALL_ZONES for m in z["modes"])
print(f"SUCCESS: Generated {len(ALL_ZONES)} Secret Zone dungeons ({total_stages} stage formations), 0 i18n leaks, 0 missing assets!")
