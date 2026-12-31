# -*- coding: utf-8 -*-
"""
Từ điển Ngự Hồn (70 bộ chuẩn) & Khế Linh (8 loại) biên tập thủ công 100% chuẩn thuật ngữ
Âm Dương Sư Việt Nam & Onmyoji Global English — Tuyệt đối không dùng dịch máy thô.
"""

SOUL_2PC_EXACT = {
    "攻击加成15%": {"vi": "Tấn Công +15%", "en": "ATK Bonus +15%", "zh": "攻击加成15%"},
    "暴击15%": {"vi": "Chí Mạng +15%", "en": "CRIT +15%", "zh": "暴击15%"},
    "生命加成15%": {"vi": "Máu +15%", "en": "HP Bonus +15%", "zh": "生命加成15%"},
    "防御加成30%": {"vi": "Phòng Thủ +30%", "en": "DEF Bonus +30%", "zh": "防御加成30%"},
    "效果命中15%": {"vi": "Chính Xác +15%", "en": "Effect HIT +15%", "zh": "效果命中15%"},
    "效果抵抗15%": {"vi": "Kháng Hiệu Ứng +15%", "en": "Effect RES +15%", "zh": "效果抵抗15%"},
    "暴击伤害20%": {"vi": "ST Chí Mạng +20%", "en": "CRIT DMG +20%", "zh": "暴击伤害20%"},
    "BOSS": {"vi": "Nội tại Boss 2 món", "en": "2-Piece Boss Passive", "zh": "首领二件套唯一被动"},
}

# Hiệu ứng 4 món (hoặc nội tại Boss 2 món) chuẩn xác 100% cho toàn bộ 70 bộ Ngự Hồn thực tế
CURATED_SOUL_EFFECTS = {
    300002: {
        "vi": "Khi gây sát thương, có 15% tỷ lệ cơ bản (tăng lên 30% nếu mục tiêu đang bị Giảm Tốc) gây Đóng Băng 1 lượt; khi bị tấn công, làm kẻ tấn công giảm 30 Tốc độ trong 1 lượt.",
        "en": "When dealing damage, has a 15% base chance (30% if the target is Slowed) to Freeze the target for 1 turn. When attacked, reduces the attacker's SPD by 30 for 1 turn.",
    },
    300003: {
        "vi": "Khi chịu đòn chí mạng, bản thân có 100% và đồng đội có 30% tỷ lệ nhận Khiên hấp thụ sát thương bằng 10% Máu tối đa trong 1 lượt (giảm 60% tỷ lệ kích hoạt với kẻ địch bị Khiêu Khích).",
        "en": "When taking a critical hit, grants self a Shield equal to 10% Max HP for 1 turn (100% chance) and grants each ally the same Shield (30% chance). Trigger chance is reduced by 60% against Taunted attackers.",
    },
    300004: {
        "vi": "Chuyển hóa 20% sát thương gây ra thành Máu hồi phục cho bản thân.",
        "en": "Converts 20% of damage dealt into HP recovery for the wearer.",
    },
    300006: {
        "vi": "Khi kết thúc lượt, nếu tỷ lệ Máu hiện tại thấp hơn 30%, tự hồi lượng Máu bằng 15% Máu tối đa.",
        "en": "At the end of the turn, if HP is below 30%, restores HP equal to 15% of Max HP.",
    },
    300007: {
        "vi": "Khi bất kỳ đồng đội nào chịu hiệu ứng khống chế hoặc bị trục xuất, tăng cho đồng đội đó 30 Tốc độ trong 2 lượt (không thể giải trừ, cộng dồn tối đa 2 tầng).",
        "en": "Whenever an ally suffers a control effect or banishment, increases their SPD by 30 for 2 turns (undispellable, stacks up to 2 times).",
    },
    300008: {
        "vi": "Khi gây sát thương, có 25% tỷ lệ cơ bản gắn ngẫu nhiên một hiệu ứng xấu lên mục tiêu (Choáng, Trầm Mặc, Giảm 40% Hồi Máu hoặc Hỗn Loạn) trong 1 lượt.",
        "en": "When dealing damage, has a 25% base chance to inflict a random debuff (Stun, Silence, 40% Heal Down, or Confuse) for 1 turn.",
    },
    300009: {
        "vi": "Giảm 30% sát thương phải nhận.",
        "en": "Reduces all damage taken by 30%.",
    },
    300010: {
        "vi": "Khi bắt đầu lượt, có 50% tỷ lệ nhận được 2 điểm Quỷ Hỏa.",
        "en": "At the start of the wearer's turn, has a 50% chance to gain 2 Orbs.",
    },
    300011: {
        "vi": "Khi gây sát thương, có 23% tỷ lệ cơ bản khiến mục tiêu rơi vào trạng thái Ngủ trong 1 lượt.",
        "en": "When dealing damage, has a 23% base chance to inflict Sleep on the target for 1 turn.",
    },
    300012: {
        "vi": "Khi kết thúc lượt, có 20% tỷ lệ nhận thêm 1 lượt hành động mới.",
        "en": "At the end of the wearer's turn, has a 20% chance to immediately gain an extra turn.",
    },
    300013: {
        "vi": "Khi gây sát thương, có 20% tỷ lệ đẩy lùi 30% thanh hành động của mục tiêu (tăng thêm 10% tỷ lệ kích hoạt nếu mục tiêu đang có hiệu ứng có lợi hoặc ấn ký).",
        "en": "When dealing damage, has a 20% chance to knock back the target's Move Bar by 30% (increases by +10% if the target holds buffs or marks).",
    },
    300014: {
        "vi": "Khi nhận sát thương, có 30% tỷ lệ phản lại 100% lượng sát thương vừa nhận (giảm 60% tỷ lệ kích hoạt đối với kẻ địch bị Khiêu Khích).",
        "en": "When taking damage, has a 30% chance to reflect 100% of the damage received (trigger chance reduced by 60% against Taunted attackers).",
    },
    300015: {
        "vi": "Khi gây sát thương, có 10% tỷ lệ cơ bản gây Choáng mục tiêu 1 lượt (nếu phe địch chưa có ai bị Choáng, tỷ lệ cơ bản tăng lên 20%).",
        "en": "When dealing damage, has a 10% base chance to Stun the target for 1 turn (increases to 20% base chance if no enemy is currently Stunned).",
    },
    300018: {
        "vi": "Khi nhận sát thương từ kẻ địch, có 35% tỷ lệ dùng đánh thường phản kích (giảm 60% tỷ lệ kích hoạt đối với kẻ địch bị Khiêu Khích).",
        "en": "When taking damage from an enemy, has a 35% chance to counterattack with a normal attack (trigger chance reduced by 60% against Taunted attackers).",
    },
    300019: {
        "vi": "Khi bắt đầu trận đấu, nhận ngay 3 điểm Quỷ Hỏa.",
        "en": "At the start of battle, immediately generates 3 Orbs.",
    },
    300020: {
        "vi": "Khi tấn công mục tiêu đang chịu hiệu ứng khống chế, tăng 45% sát thương gây ra.",
        "en": "Increases damage dealt by 45% when attacking targets suffering from control effects.",
    },
    300021: {
        "vi": "Hiệu ứng duy nhất. Khi đồng đội bị tấn công đơn mục tiêu, có 50% tỷ lệ đỡ đòn hộ, giảm 20% sát thương của đòn đó và chia sẻ 50% sát thương còn lại (tối đa 1 lần mỗi đợt tấn công).",
        "en": "Unique Effect. When an ally is targeted by a single-target attack, has a 50% chance to guard them, reducing damage by 20% and sharing 50% of the remaining damage.",
    },
    300022: {
        "vi": "Khi gây sát thương, cứ mỗi 15% Máu mục tiêu đã mất sẽ giúp đòn đánh tăng thêm 10% sát thương.",
        "en": "When dealing damage, increases damage dealt by 10% for every 15% HP the target has lost.",
    },
    300023: {
        "vi": "Khi bất kỳ đồng đội nào nhận sát thương, có 25% tỷ lệ trừ 1 điểm Quỷ Hỏa của kẻ gây sát thương (tối đa 1 lần mỗi đợt tấn công; giảm 60% tỷ lệ với mục tiêu bị Khiêu Khích).",
        "en": "Whenever any ally takes damage, has a 25% chance to deduct 1 Orb from the attacker (once per attack; reduced by 60% against Taunted attackers).",
    },
    300024: {
        "vi": "Tăng 20% lượng hồi máu cơ bản (nếu mục tiêu có tỷ lệ Máu dưới 20%, hiệu quả hồi máu tăng lên 50%).",
        "en": "Increases base healing done by 20% (increases to 50% when healing allies below 20% HP).",
    },
    300026: {
        "vi": "Khi gây sát thương, có 50% tỷ lệ bỏ qua 45% Phòng Thủ của mục tiêu.",
        "en": "When attacking, has a 50% chance to ignore 45% of the target's DEF.",
    },
    300027: {
        "vi": "Khi hạ gục mục tiêu, nhận ngay 3 điểm Quỷ Hỏa.",
        "en": "Gains 3 Orbs upon defeating an enemy target.",
    },
    300029: {
        "vi": "Khi bất kỳ mục tiêu nào (không phải quái vật phụ) tử trận, bản thân hồi 20% Máu tối đa và tăng vĩnh viễn 20% sát thương (tối đa 120%) cho đến hết trận.",
        "en": "Whenever any non-monster unit falls, heals self for 20% Max HP and permanently increases damage dealt by 20% (up to 120%).",
    },
    300030: {
        "vi": "Khi gây sát thương lên mục tiêu có tỷ lệ Máu trên 70%, tăng 40% sát thương gây ra.",
        "en": "Increases damage dealt by 40% against targets with more than 70% HP.",
    },
    300031: {
        "vi": "Mỗi 1% Máu bản thân đã mất sẽ giúp tăng thêm 0,5% ST Chí Mạng.",
        "en": "Gains +0.5% CRIT DMG for every 1% of own HP lost.",
    },
    300032: {
        "vi": "Khi hồi máu cho đồng đội, cấp thêm Khiên không thể giải trừ trong 2 lượt, hấp thụ sát thương bằng 30% lượng hồi máu cơ bản.",
        "en": "When healing allies, grants an undispellable Shield for 2 turns equal to 30% of the base healing amount.",
    },
    300033: {
        "vi": "Khi Kháng thành công hiệu ứng xấu, lập tức phản kích kẻ thi triển với +50% sát thương. Nếu chịu khống chế khi chưa bị khống chế, tăng 25% thanh hành động.",
        "en": "Upon resisting a debuff, counterattacks the caster with +50% damage. Suffering a control effect while uncontrolled advances Move Bar by 25%.",
    },
    300034: {
        "vi": "Khi bắt đầu trận đấu, toàn bộ đồng đội nhận Khiên không thể giải trừ trong 1 lượt, hấp thụ sát thương bằng 10% Máu tối đa của người mang ngự.",
        "en": "At battle start, grants all allies an undispellable Shield for 1 turn equal to 10% of the wearer's Max HP.",
    },
    300035: {
        "vi": "Khi gây sát thương, có 25% tỷ lệ cơ bản khiến mục tiêu rơi vào trạng thái Hỗn Loạn trong 1 lượt.",
        "en": "When dealing damage, has a 25% base chance to Confuse the target for 1 turn.",
    },
    300036: {
        "vi": "Khi gây chí mạng, có 40% tỷ lệ gây thêm sát thương bỏ qua Phòng Thủ bằng 10% Máu tối đa của mục tiêu (tối đa không vượt quá 120% Tấn Công của bản thân).",
        "en": "On critical hits, has a 40% chance to deal bonus DEF-ignoring damage equal to 10% of target's Max HP (capped at 120% of wearer's ATK).",
    },
    300039: {
        "vi": "Khi nhận sát thương, có 25% tỷ lệ cơ bản gây Choáng kẻ tấn công trong 1 lượt (giảm 60% tỷ lệ kích hoạt với kẻ địch bị Khiêu Khích).",
        "en": "When taking damage, has a 25% base chance to Stun the attacker for 1 turn (reduced by 60% against Taunted attackers).",
    },
    300048: {
        "vi": "Khi gây sát thương, mỗi 1 điểm Quỷ Hỏa hiện có sẽ giúp tăng thêm 8% sát thương gây ra.",
        "en": "When dealing damage, increases damage dealt by 8% for each Orb currently held.",
    },
    300049: {
        "vi": "Khi Kháng thành công hiệu ứng khống chế, có 50% tỷ lệ phản ngược hiệu ứng khống chế đó về kẻ thi triển (chắc chắn trúng).",
        "en": "Upon resisting a control effect, has a 50% chance to reflect that control effect back onto the caster (guaranteed hit).",
    },
    300050: {
        "vi": "Nội tại duy nhất. Khi gây sát thương lên quái vật, gắn 1 tầng ấn Thổ Tri Thù làm giảm 10% Tốc độ và gây thêm 10% sát thương gián tiếp cuối lượt, duy trì 1 lượt (tối đa 3 tầng).",
        "en": "Unique Passive. Dealing damage to monsters inflicts 1 stack of Tsuchigumo Poison (reduces SPD by 10% and deals 10% indirect damage for 1 turn, max 3 stacks).",
    },
    300051: {
        "vi": "Nội tại duy nhất. Khi bị quái vật tấn công, có 50% tỷ lệ tăng 30% thanh hành động cho bản thân (tối đa kích hoạt 1 lần mỗi đợt tấn công).",
        "en": "Unique Passive. When attacked by monsters, has a 50% chance to advance own Move Bar by 30% (triggers up to once per attack).",
    },
    300052: {
        "vi": "Nội tại duy nhất. Tăng 10% sát thương gây lên quái vật; nếu vừa bị quái vật tấn công trước đó, mức tăng sát thương nâng lên thành 25% trong 1 lượt.",
        "en": "Unique Passive. Increases damage dealt to monsters by 10%; increases to 25% for 1 turn after taking damage from a monster.",
    },
    300053: {
        "vi": "Nội tại duy nhất. Đầu trận chiến với quái vật nhận 60% Giảm Sát Thương; mỗi lần nhận sát thương sẽ chuyển hóa 6% Giảm Sát Thương thành +1,5% Sát Thương gây ra (tối đa 10 lần).",
        "en": "Unique Passive. Grants 60% Damage Reduction at battle start against monsters; each hit taken converts 6% reduction into +1.5% damage dealt.",
    },
    300054: {
        "vi": "Nội tại duy nhất. Đầu trận chiến với quái vật nhận Khiên Tị Hộ miễn nhiễm 1 lần hiệu ứng khống chế. Sau khi vỡ, Tị Hộ tự tái tạo sau 5 lượt.",
        "en": "Unique Passive. Grants Shelter at battle start against monsters to block 1 control effect; regenerates 5 turns after being consumed.",
    },
    300055: {
        "vi": "Khi Máu hiện tại đầy 100% bằng Máu tối đa, tăng 45% sát thương gây ra.",
        "en": "Increases damage dealt by 45% while the wearer is at full 100% HP.",
    },
    300056: {
        "vi": "Khi hành động, tăng 25% sát thương gây ra; mỗi đồng đội không phải vật triệu hồi nhiều hơn quân số phe địch sẽ cộng thêm 4% sát thương (tối đa lên tới 45%).",
        "en": "Increases damage dealt by 25% during action, plus an extra +4% for each non-summoned ally outnumbering the enemy team (up to 45% total).",
    },
    300057: {
        "vi": "Hiệu ứng duy nhất. Bắt đầu trận đấu nhận 2 tầng Linh Nguyên (mỗi tầng tăng 8% Phòng Thủ toàn đội); khi đồng đội dùng kỹ năng thiếu Quỷ Hỏa, tiêu hao Linh Nguyên thay thế.",
        "en": "Unique Effect. Starts battle with 2 Spirit Essence stacks (+8% team DEF per stack), which substitute for missing Orbs when allies cast skills.",
    },
    300058: {
        "vi": "Hiệu ứng duy nhất. Khi đồng đội không phải vật triệu hồi tử trận, nhận 30% Tấn Công, Phòng Thủ và Máu ban đầu của họ trong 2 lượt (tối đa 5 tầng, không quá 150% chỉ số gốc).",
        "en": "Unique Effect. When a non-summoned ally falls, gains 30% of their initial ATK, DEF, and HP for 2 turns (up to 5 stacks, capped at 150% of own base stats).",
    },
    300059: {
        "vi": "Mỗi lượt lần đầu chịu hiệu ứng khống chế từ địch sẽ nhận 1 tầng Dạ Hành (+80% Kháng Hiệu Ứng, tối đa 3 tầng); tự xóa khi bắt đầu lượt ở trạng thái có thể hành động.",
        "en": "First time suffering an enemy control effect each turn grants 1 Nightwalk stack (+80% Effect RES, max 3); cleared when starting a turn uncontrolled.",
    },
    300060: {
        "vi": "Lần đầu tiên Máu xuống dưới 30%, đưa giới hạn Máu tối đa về 1 điểm và nhận 3 tầng Vũ Lộ (mỗi lần chịu sát thương tiêu hao 1 tầng để hấp thụ toàn bộ sát thương đợt đó).",
        "en": "First time HP drops below 30%, sets Max HP to 1 and grants 3 Raindrop stacks; each hit consumes 1 stack to absorb all damage from that action.",
    },
    300073: {
        "vi": "Khi gắn hiệu ứng xấu lên mục tiêu, bỏ qua 30% tổng Kháng Hiệu Ứng của mục tiêu.",
        "en": "Ignores 30% of the target's total Effect RES when inflicting debuffs.",
    },
    300074: {
        "vi": "Sau khi kết thúc lượt nhận 1 tầng Binh Nhận (tối đa 3 tầng); mỗi tầng giúp bỏ qua 75 điểm Phòng Thủ của mục tiêu khi gây sát thương (tối đa 225 Phòng Thủ).",
        "en": "Gains 1 Blade stack after each turn (max 3 stacks); each stack ignores 75 DEF when dealing damage (up to 225 DEF ignored).",
    },
    300075: {
        "vi": "Lần đầu chịu sát thương chí tử mỗi hồi, xóa mọi trạng thái, hồi 100% Máu và tự Đóng Băng 1 lượt (+100% Phòng Thủ, miễn hiệu ứng xấu); hết băng còn sống sẽ hồi lại 100% Máu.",
        "en": "Upon taking lethal damage for the first time each wave, cleanses all statuses, restores 100% HP, and Freezes self for 1 turn (+100% DEF, debuff immune).",
    },
    300076: {
        "vi": "Hiệu ứng duy nhất. Cuối lượt nếu bản thân chỉ đánh thường hoặc không thể hành động, tăng cho toàn đội 15% Sát Thương và 15% Kháng Hiệu Ứng trong 2 lượt (bản thân nhận gấp đôi).",
        "en": "Unique Effect. If the wearer only used a normal attack or was unable to act during their turn, grants all allies +15% DMG and +15% Effect RES for 2 turns (doubled for self).",
    },
    300077: {
        "vi": "Nội tại duy nhất. Cứ sau mỗi 5 lần gây sát thương lên quái vật, lần sát thương thứ 6 sẽ gây thêm sát thương bỏ qua Phòng Thủ bằng 20% Máu tối đa của quái (tối đa 255% Tấn Công).",
        "en": "Unique Passive. Every 6th hit dealt to monsters inflicts bonus DEF-ignoring damage equal to 20% of the monster's Max HP (capped at 255% of wearer's ATK).",
    },
    300079: {
        "vi": "Bắt đầu lượt nhận 1 tầng Niệm Hỏa (tối đa 3 tầng, mỗi tầng +15% Kháng Hiệu Ứng); khi thi triển kỹ năng sẽ ưu tiên dùng Niệm Hỏa thay cho số Quỷ Hỏa tương ứng.",
        "en": "Gains 1 Wisp stack at turn start (max 3 stacks, +15% Effect RES per stack); casting skills consumes Wisp stacks in place of an equal number of Orbs.",
    },
    300080: {
        "vi": "Cuối lượt giải trừ ngẫu nhiên 1 hiệu ứng xấu cho đồng đội; nếu trong lượt bản thân không gây sát thương thì giải trừ thêm 2 hiệu ứng xấu nữa.",
        "en": "Dispels 1 random debuff from allies at turn end; dispels 2 additional debuffs if the wearer dealt no damage during that turn.",
    },
    300081: {
        "vi": "Đầu trận nhận Sức Mạnh Ác Lâu (+80% Sát Thương gây ra và 80% Giảm Sát Thương nhận vào), nhưng hiệu ứng này tạm thời bị phong ấn trong 8 lượt đầu của người mang ngự.",
        "en": "Grants Akuro Might (+80% damage dealt and 80% damage reduction), which remains sealed during the wearer's first 8 turns.",
    },
    300082: {
        "vi": "Bắt đầu lượt nhận 1 lớp Bối Giáp chặn được 1 lần sát thương; khi Bối Giáp còn tồn tại, bản thân được tăng 25% sát thương gây ra.",
        "en": "Gains a Shell Armor at turn start that blocks 1 instance of damage; increases damage dealt by 25% while Shell Armor holds.",
    },
    300083: {
        "vi": "Khi đủ Quỷ Hỏa, Nguyện Lực hoặc Nghĩa Hỏa, thi triển kỹ năng sẽ tiêu hao thêm 1 điểm tương ứng để tăng 40% sát thương gây ra.",
        "en": "When Orbs, Wish Power, or Righteous Fire are sufficient, casting a skill consumes 1 extra point to increase damage dealt by 40%.",
    },
    300084: {
        "vi": "Mỗi khi chịu sát thương tự hồi lại 10% lượng sát thương đó. Đầu trận và đầu lượt nhận 1 lớp Vỏ Ốc giúp giới hạn đòn đánh vượt quá 60% Máu tối đa xuống còn đúng 60% Máu tối đa.",
        "en": "Heals for 10% of damage taken. Gains Conch Shell at battle/turn start: caps any single hit exceeding 60% Max HP down to 60% Max HP, then consumes the shell.",
    },
    300085: {
        "vi": "Cuối lượt nhận 1 tầng Mộ Hỏa; đủ 4 tầng sẽ xóa số tầng để nhận ngay 1 lượt hành động mới kèm giảm 1 điểm Quỷ Hỏa tiêu hao trong lượt đó.",
        "en": "Gains 1 Flame stack at turn end; at 4 stacks, consumes all stacks to grant an extra turn with skill Orb cost reduced by 1.",
    },
    300086: {
        "vi": "Tăng 20% sát thương gây ra; nếu liên tiếp gây sát thương lên cùng một mục tiêu, mức tăng sát thương lần lượt nâng lên 40%, 60% rồi quay lại chu kỳ từ 20%.",
        "en": "Increases damage dealt by 20%; consecutive hits on the same target escalate the bonus to 40%, then 60%, before cycling back to 20%.",
    },
    300087: {
        "vi": "Hiệu ứng duy nhất. Nếu Chí Mạng ban đầu của người mang ngự vượt quá 120%, toàn bộ đồng đội không phải vật triệu hồi được giảm 15% ST Chí Mạng phải nhận.",
        "en": "Unique Effect. If the wearer's initial CRIT exceeds 120%, reduces critical damage taken by all non-summoned allies by 15%.",
    },
    300088: {
        "vi": "Người mang ngự nhận 20% tỷ lệ Hiệp Chiến (đánh thường hỗ trợ khi đồng đội đánh thường).",
        "en": "Grants the wearer a 20% Co-op chance to assist when allies use normal attacks.",
    },
    300089: {
        "vi": "Hiệu ứng duy nhất. Trong lượt của bản thân, mỗi mục tiêu bị gắn hiệu ứng khống chế sẽ giúp toàn đội (không tính vật triệu hồi) tăng 5% sát thương trong 2 lượt (tối đa 40%).",
        "en": "Unique Effect. Inflicting control effects during the wearer's turn boosts all non-summoned allies' damage by 5% per controlled target for 2 turns (up to 40%).",
    },
    300090: {
        "vi": "Sau khi kết thúc lượt, đẩy thêm 1 nấc thanh Quỷ Hỏa và hồi Máu cho đồng đội có tỷ lệ Máu thấp nhất bằng 700% Phòng Thủ của người mang ngự.",
        "en": "After ending a turn, advances the Orb Bar by 1 cell and heals the lowest-HP non-summoned ally for 700% of the wearer's DEF.",
    },
    300091: {
        "vi": "Nội tại duy nhất. Trong lượt khi khống chế hoặc trục xuất quái vật, mỗi mục tiêu trúng hiệu ứng giúp toàn đội tăng 15 Tốc độ trong 1 lượt (tối đa cộng thêm 90 Tốc độ).",
        "en": "Unique Passive. Controlling or banishing monsters during the wearer's turn grants all non-summoned allies +15 SPD per target hit for 1 turn (up to +90 SPD).",
    },
    300092: {
        "vi": "Sau mỗi lần kết thúc lượt của bản thân, tăng vĩnh viễn 15% sát thương gây ra (cộng dồn tối đa lên tới 45%).",
        "en": "Permanently increases damage dealt by 15% after each of the wearer's turns (stacks up to 45%).",
    },
    300093: {
        "vi": "Hiệu ứng duy nhất. Khi đồng đội bị tấn công sẽ nhận Hải Đồ Hộ Vệ 1 lượt: giảm 30% sát thương đòn đánh (tối đa 35% Máu tối đa người mang ngự) và hoãn lượng máu mất đến khi hết hiệu ứng.",
        "en": "Unique Effect. Attacked allies gain Sea Chart Guard for 1 turn, deferring 30% of incoming damage (up to 35% of wearer's Max HP) until the buff expires.",
    },
    300094: {
        "vi": "Nội tại duy nhất. Khi chiến đấu với quái vật, gây sát thương sẽ gắn Quang Chước; lần sát thương tiếp theo kích nổ Quang Chước giúp tăng 20% sát thương.",
        "en": "Unique Passive. Against monsters, dealing damage inflicts Solar Burn; hitting a burned monster consumes it to deal +20% damage.",
    },
    300095: {
        "vi": "Khi chiến đấu với quái vật, nhận ngay 50 điểm Bỏ Qua Phòng Thủ khi bắt đầu trận đấu.",
        "en": "Against monsters, grants +50 DEF Ignore at the start of battle.",
    },
    300096: {
        "vi": "Nội tại duy nhất. Khi chiến đấu với quái vật, thi triển kỹ năng sẽ cộng thêm cho Âm Dương Sư lượng Chí Mạng bằng 15% Chí Mạng của người mang ngự.",
        "en": "Unique Passive. Against monsters, casting a skill increases the Onmyoji's CRIT by 15% of the wearer's CRIT.",
    },
    300097: {
        "vi": "Nội tại duy nhất. Khi phe ta có vật triệu hồi trên sân, giảm 30% tổng Kháng Hiệu Ứng của quái vật phe địch (không vượt quá 50% Kháng ban đầu của người mang ngự).",
        "en": "Unique Passive. While an allied summon is on the field, reduces enemy monsters' total Effect RES by 30% (capped at 50% of wearer's initial Effect RES).",
    },
    300098: {
        "vi": "Đầu trận và đầu mỗi lượt nhận Duyên Thủ: chặn 500 điểm sát thương mỗi khi bị quái vật tấn công (vỡ sau khi đã chặn tổng cộng 300% Phòng Thủ ban đầu).",
        "en": "Grants Fate Guard at battle and turn start: blocks 500 damage per monster hit until total blocked damage reaches 300% of initial DEF.",
    },
    300099: {
        "vi": "Nội tại duy nhất. Khi chiến đấu với quái vật, sau khi kết thúc lượt sẽ kéo 10% thanh hành động cho Âm Dương Sư (giới hạn 1 lần trước mỗi lượt của Âm Dương Sư).",
        "en": "Unique Passive. Against monsters, advances the Onmyoji's Move Bar by 10% at turn end (once per Onmyoji turn).",
    },
}

CURATED_BONDLING_EFFECTS = {
    "100": {
        "vi": "Khi Máu của Âm Dương Sư xuống dưới 70% Máu tối đa, triệu hồi Trấn Mộ Thú giúp toàn bộ đồng đội tăng vĩnh viễn 30% ST Chí Mạng (kích hoạt tối đa 1 lần mỗi trận).",
        "en": "When Onmyoji HP drops below 70%, summons Tomb Guard to permanently increase all allies' CRIT DMG by 30% (once per battle).",
    },
    "101": {
        "vi": "Bắt đầu trận đấu nhận ngay 2 điểm Quỷ Hỏa; sau khi Âm Dương Sư kết thúc lượt sẽ gây 3 đợt sát thương toàn thể bằng 100% Tấn Công của Âm Dương Sư.",
        "en": "Generates 2 Orbs at battle start; after the Onmyoji's turn, deals 3 waves of AoE damage equal to 100% of Onmyoji ATK.",
    },
    "102": {
        "vi": "Khi Âm Dương Sư dùng kỹ năng sẽ tăng 100% Chí Mạng trong 2 lượt; kỹ năng đơn mục tiêu tăng thêm 50% sát thương và gọi Tư Cầu bồi thêm 1 đòn bằng 150% Tấn Công.",
        "en": "Grants +100% CRIT for 2 turns when Onmyoji casts a skill; single-target skills gain +50% DMG and trigger a 150% ATK follow-up hit.",
    },
    "103": {
        "vi": "Tăng 5% Vàng nhận được trong Thám Hiểm. Cuối lượt Âm Dương Sư sẽ hồi 12% Máu tối đa và tăng 30% Phòng Thủ trong 2 lượt cho đồng đội thấp máu nhất.",
        "en": "Increases Exploration coin gain by 5%. After Onmyoji's turn, heals the lowest-HP ally for 12% Max HP and grants +30% DEF for 2 turns.",
    },
    "104": {
        "vi": "Đồng đội có Tấn Công cao nhất cứ mỗi 5 lần gây chí mạng sẽ bồi thêm sát thương chuẩn bằng 50% Tấn Công Âm Dương Sư; khi Âm Dương Sư gây sát thương sẽ đánh toàn thể 3 lần.",
        "en": "Every 5 critical hits dealt by your highest-ATK ally triggers bonus true damage equal to 50% Onmyoji ATK.",
    },
    "105": {
        "vi": "Khi đồng đội chịu sát thương chí tử, hồi lại Máu về mức 20% và Âm Dương Sư gánh phần sát thương dư (tối đa 3 lần). Khi Máu Âm Dương Sư từ 50% trở xuống, tăng 30% sát thương toàn đội trong 2 lượt.",
        "en": "When an ally takes lethal damage, restores their HP to 20% while Onmyoji shares excess damage (up to 3 times). Below 50% Onmyoji HP, boosts team DMG by 30% for 2 turns.",
    },
    "106": {
        "vi": "Tiên cơ: Ban Chúc Phúc Ánh Trăng giúp Âm Dương Sư tăng 30 Tốc độ; sau mỗi lượt của Âm Dương Sư sẽ kéo 20% thanh hành động cho đồng đội đứng đầu thanh hành động.",
        "en": "Upper Hand: Grants Moon Blessing (+30 Onmyoji SPD); after each Onmyoji turn, advances the frontmost ally's Move Bar by 20%.",
    },
    "107": {
        "vi": "Tăng 30% Chính Xác. Cứ mỗi 2 lượt hành động của Âm Dương Sư sẽ triệu hồi Linh Hồ tấn công toàn bộ kẻ địch 2 lần (mỗi lần 100% Tấn Công) và cộng thêm 30% Chính Xác.",
        "en": "Increases Effect HIT by 30%. Every 2 Onmyoji turns, summons Spirit Fox to strike all enemies twice for 100% ATK and grants +30% Effect HIT.",
    },
}
