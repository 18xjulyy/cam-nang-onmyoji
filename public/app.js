/* ==========================================================================
   Onmyoji Editorial Atelier v2 — Pure Single-Language Client Architecture
   Strict Rule: Active language ('vi' | 'en' | 'zh') displays 100% pure text
   in that exact language ONLY across all UI controls and game datasets.
   ========================================================================== */

(() => {
  "use strict";

  const ICONS = {
    overview: `<img class="nav-game-icon" src="/assets/icons/collection_icon.png" alt="" />`,
    encounter: `<img class="nav-game-icon" src="/assets/icons/boss_icon.png" alt="" />`,
    guild: `<img class="nav-game-icon" src="/assets/icons/guild_raid_icon.png" alt="" />`,
    kirin: `<img class="nav-game-icon" src="/assets/icons/guild_kirin_icon.png" alt="" />`,
    guildraid: `<img class="nav-game-icon" src="/assets/icons/guild_raid_icon.png" alt="" />`,
    riftboss: `<img class="nav-game-icon" src="/assets/icons/rift_boss_icon.png" alt="" />`,
    secretzone: `<img class="nav-game-icon" src="/assets/icons/secret_zone_icon.png" alt="" />`,
    uber: `<img class="nav-game-icon" src="/assets/icons/event_icon.png" alt="" />`,
    shikigami: `<img class="nav-game-icon" src="/assets/icons/units.png" alt="" />`,
    souls: `<img class="nav-game-icon" src="/assets/icons/souls_icon.png" alt="" />`,
    pvp: `<img class="nav-game-icon" src="/assets/icons/pvp_icon.png" alt="" />`,
    builder: `<img class="nav-game-icon" src="/assets/icons/onmyouji_arts.png" alt="" />`,
    cg: `<img class="nav-game-icon" src="/assets/icons/talisman_missions.png" alt="" />`,
    shards: `<img class="nav-game-icon" src="/assets/icons/guild_icon.png" alt="" />`,
    shardCrystal: `<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2L4.5 9.5 12 22l7.5-12.5L12 2zm0 3.4l4.3 4.3-4.3 7.3-4.3-7.3L12 5.4z"/></svg>`,
    copy: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>`,
    external: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7M9 7h8v8"/></svg>`,
    speed: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M13 3L4 14h7l-1 7 9-11h-7l1-7Z"/></svg>`,
    steps: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/></svg>`,
    arrowRight: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>`,
    author: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4.5 20c1.6-3.6 4.4-5.4 7.5-5.4s5.9 1.8 7.5 5.4"/></svg>`,
    video: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><polygon points="10,9 16,12 10,15" fill="currentColor" stroke="none"/></svg>`,
    expand: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></svg>`,
    facebook: `<svg viewBox="0 0 24 24" fill="currentColor"><path d="M22 12.06C22 6.5 17.52 2 12 2S2 6.5 2 12.06c0 5.02 3.66 9.18 8.44 9.94v-7.03H7.9v-2.91h2.54V9.84c0-2.52 1.49-3.91 3.78-3.91 1.09 0 2.24.2 2.24.2v2.47h-1.26c-1.24 0-1.63.78-1.63 1.57v1.89h2.78l-.45 2.91h-2.33V22c4.78-.76 8.43-4.92 8.43-9.94Z"/></svg>`,
    google: `<svg viewBox="0 0 24 24"><path fill="#4285F4" d="M21.8 12.23c0-.72-.06-1.4-.19-2.05H12v3.88h5.5a4.7 4.7 0 0 1-2.04 3.08v2.56h3.3c1.93-1.78 3.04-4.4 3.04-7.47Z"/><path fill="#34A853" d="M12 22.2c2.76 0 5.07-.91 6.76-2.48l-3.3-2.56c-.91.61-2.08.98-3.46.98-2.66 0-4.91-1.8-5.72-4.21H2.87v2.64A10.2 10.2 0 0 0 12 22.2Z"/><path fill="#FBBC05" d="M6.28 13.93a6.12 6.12 0 0 1 0-3.86V7.43H2.87a10.2 10.2 0 0 0 0 9.14l3.41-2.64Z"/><path fill="#EA4335" d="M12 5.86c1.5 0 2.84.52 3.9 1.53l2.93-2.93C17.06 2.81 14.75 1.8 12 1.8A10.2 10.2 0 0 0 2.87 7.43l3.41 2.64C7.09 7.66 9.34 5.86 12 5.86Z"/></svg>`,
    userShield: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><circle cx="12" cy="10" r="2.5"/><path d="M8.5 16c.9-1.5 2.1-2.2 3.5-2.2s2.6.7 3.5 2.2"/></svg>`,
    tradeBell: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="M16 3l4 4-4 4"/><path d="M20 7H4"/><path d="M8 21l-4-4 4-4"/><path d="M4 17h16"/></svg>`,
  };

  const ADMIN_FB_URL = "https://www.facebook.com/share/19NyKgmiDV/";
  const SUPABASE_URL = "https://nsupwllvnvessxdvtcqj.supabase.co";
  const SUPABASE_PUBLISHABLE_KEY = "sb_publishable_rkPKu-NwBR13tDd6TL81vQ_0fUw4GTp";

  const UI = {
    vi: {
      pageTitle: "Cẩm Nang Onmyoji",
      brandTitle: "Cẩm Nang Onmyoji",
      brandSubtitle: "Chiến Thuật & Đội Hình",
      navGroup: "DANH MỤC",
      navOverview: "Tổng Quan",
      navEncounter: "Phùng Ma 7 Ngày",
      navGuild: "Boss Hội",
      navKirin: "Săn Kỳ Lân Hội",
      navGuildRaid: "Boss Hội & Thoái Trị",
      navRiftBoss: "Hiệp Gian Ám Vực",
      navSecretZone: "Đua Tốc Bí Mật",
      navUber: "Siêu Quỷ Vương",
      uberNavBadge: "Sắp mở",
      uberKicker: "SỰ KIỆN TRỌNG ĐIỂM • SẮP RA MẮT",
      uberTitle: "Siêu Quỷ Vương — Đang Chuẩn Bị Cập Nhật",
      uberDesc: "Chuyên mục tổng hợp giáo án chinh phạt Siêu Quỷ Vương sẽ tự động mở khóa ngay khi kỳ sự kiện mới khởi tranh trên máy chủ, bao gồm đầy đủ đội hình theo từng bậc sao và danh sách Thức Thần Đặc Công mỗi ngày.",
      uberMod1Title: "Đội Hình Dọn Nhanh 1★ – 4★",
      uberMod1Desc: "Các biến thể đội hình dọn quái diện rộng tiết kiệm thể lực, kết thúc trong 1 lượt mà không cần đổi ngự hồn phức tạp.",
      uberMod2Title: "Đội Hình Công Phá 5★ – 6★ & Quỷ Vương Độc Nhất",
      uberMod2Desc: "Giáo án đơn mục tiêu & sát thương gián tiếp chuyên trị các hệ Quỷ Vương có cơ chế miễn nhiễm khống chế hoặc phản đòn.",
      uberMod3Title: "Lịch Thức Thần Đặc Công 7 Ngày",
      uberMod3Desc: "Bảng tra cứu Thức Thần được tăng 125%–150% Công và ST Chí Mạng theo từng ngày để xoay tua chủ lực tối ưu điểm chiến công.",
      uberMod4Title: "Mã Đội Hình & Cấu Hình Anh Kiệt / Khế Linh",
      uberMod4Desc: "Tích hợp mã sao chép 1 chạm, trục tốc độ chuẩn xác và video thực chiến mới nhất cho từng ngày sự kiện.",
      navShikigami: "Thức Thần & Kỹ Năng",
      navSouls: "Ngự Hồn & Khế Linh",
      navPvp: "Đấu Kỹ & Cờ Tự Động",
      navBuilder: "Xếp Đội & Trục Tốc",
      navCg: "Phim CG & Cốt Truyện",
      navShards: "Cầu & Đổi Mảnh",
      mobOverview: "Tổng Quan",
      mobEncounter: "Phùng Ma",
      mobShikigami: "Thức Thần",
      mobSouls: "Ngự Hồn",
      mobPvp: "Đấu Kỹ",
      mobShards: "Đổi Mảnh",
      localClock: "Giờ Việt Nam",
      serverClock: "Giờ Máy Chủ",
      ytSubKicker: "KÊNH YOUTUBE CHÍNH THỨC",
      ytSubChannelName: "Trạm Cốt Truyện Game",
      ytSubDesc: "Xem trọn bộ 69 Phim CG & Cốt truyện Âm Dương Sư Vietsub 1080p.",
      ytSubBtn: "Đăng Ký Nhanh",
      ytSubCgBtn: "Kho CG",
      ytLeftDockLabel: "Đăng Ký YouTube",
      modeEncounter: "Phùng Ma",
      modeKirin: "Kỳ Lân Hội",
      modeGuildRaid: "Thoái Trị & Âm Giới",
      modeRift: "Ám Vực",
      modeDuel: "Đấu Kỹ",
      modeDraft: "Đấu Kỹ Chọn Tướng",
      modeDemon: "Bách Quỷ Dịch",
      statusOpen: "Đang mở",
      statusClosed: "Tạm đóng",
      searchPlaceholder: "Tìm thức thần, ngự hồn, boss tuần...",
      searchEmpty: "Không tìm thấy kết quả phù hợp.",
      kindHero: "Thức Thần",
      kindSoul: "Ngự Hồn",
      kindBoss: "Boss Phùng Ma",
      kindGuild: "Boss Hội",
      kindKirin: "Săn Kỳ Lân Hội",
      kindGuildRaid: "Boss Hội & Thoái Trị",
      kindRift: "Hiệp Gian Ám Vực",
      kindSecret: "Đua Tốc Bí Mật",
      guildSelectKicker: "TỔNG HỢP BOSS ÂM DƯƠNG LIÊU • TÌM KIẾM TRONG 1 MỤC (14 GIÁO ÁN)",
      guildTabAll: "Tất cả Boss Hội",
      guildTabKirin: "Săn Kỳ Lân",
      guildTabRift: "Hiệp Gian Ám Vực",
      guildTabDefense: "Boss Defense • Thứ 7",
      guildBadgeKirin: "Kỳ Lân Hội",
      guildBadgeRift: "Hiệp Gian Ám Vực",
      guildBadgeDefense: "Boss Defense T7",
      guildSearchPlaceholder: "Tìm nhanh Boss Hội hoặc Thức Thần (Boss Defense, Tiểu Quỷ, Thiết Thử, Niên Thú, Kỳ Lân, Hiệp Gian Ám Vực, Thần Long...)",
      guildEmptyFilter: "Không tìm thấy giáo án Boss Hội phù hợp từ khóa.",
      raidGlobalBadge: "100% Chuẩn Bản Global",
      raidDefenseBannerKicker: "BOSS ÂM DƯƠNG LIÊU • THỦ LĨNH THOÁI TRỊ THỨ 7 (THIẾT THỬ • NIÊN THÚ • TIỂU QUỶ)",
      raidGateBannerKicker: "HOẠT ĐỘNG ÂM DƯƠNG LIÊU • ÂM GIỚI CHI MÔN 70 TẦNG & ĐẠO QUÁN ĐỘT PHÁ",
      raidRegionSelectKicker: "CHỌN BOSS HỘI THOÁI TRỊ, ÂM GIỚI 70 TẦNG HOẶC ĐẠO QUÁN (5 GIÁO ÁN)",
      raidKindAll: "Tất cả",
      raidKindDefense: "Thủ Lĩnh Thoái Trị",
      raidKindRaid: "Âm Giới & Đạo Quán",
      raidTagDefense: "Boss Hội T7",
      raidTagRaid: "Âm Giới / Đạo Quán",
      raidSearchPlaceholder: "Tìm Boss Hội (Thiết Thử, Niên Thú, Tiểu Quỷ, Âm Giới, Đạo Quán, Linh Lộc, Tu Tá, Bình Tướng Môn...)",
      raidEmptyFilter: "Không tìm thấy giáo án Boss Hội phù hợp từ khóa.",
      raidModeKicker: "CHỌN PHƯƠNG ÁN ĐỘI HÌNH MỚI NHẤT CHUẨN GLOBAL",
      raidStageKicker: "CHỌN BIẾN THỂ ĐỘI HÌNH & MỐC TỐC ĐỘ",
      raidRulesTitle: "3 Mẹo Vận Hành & Lắp 2 Đội Thoái Trị Không Trùng Ngự Trên Global",
      raidCopySummaryBtn: "Sao chép tóm tắt đội hình",
      kirinCoopTag: "Mượn Hiệp Chiến",
      kirinGlobalBadge: "100% Chuẩn Bản Global",
      kirinBannerKicker: "SĂN BẮN ÂM DƯƠNG LIÊU • KỲ LÂN THEO NGÀY (T2 – T5 MÁY CHỦ)",
      kirinUnivBannerKicker: "SĂN BẮN ÂM DƯƠNG LIÊU • TỔ HỢP 4 KỲ LÂN 5+1 HIỆP CHIẾN",
      kirinRegionSelectKicker: "CHỌN KỲ LÂN THEO NGÀY HOẶC TỔ HỢP 1 ĐỘI ĐÁNH CẢ 4 NGÀY (5 GIÁO ÁN)",
      kirinKindAll: "Tất cả",
      kirinKindUniversal: "Tổ Hợp 4 Kỳ Lân",
      kirinKindElemental: "Hỏa • Phong • Thủy • Lôi",
      kirinTagUniversal: "Đa Dụng 4 Ngày",
      kirinTagElemental: "Kỳ Lân Ngày",
      kirinSearchPlaceholder: "Tìm Kỳ Lân hoặc chủ lực (Hỏa, Phong, Thủy, Lôi, Lộc Minh, Miêu Xuyên, Tu Tá, Thiên Chiếu...)",
      kirinEmptyFilter: "Không tìm thấy giáo án Săn Kỳ Lân Hội phù hợp từ khóa.",
      kirinModeKicker: "CHỌN PHƯƠNG ÁN ĐỘI HÌNH THEO KHO THỨC THẦN & QUY MÔ HỘI",
      kirinStageKicker: "CHỌN BIẾN THỂ ĐỘI HÌNH & MỐC CHỈ SỐ",
      kirinRulesTitle: "3 Nguyên Tắc Mượn Hiệp Chiến Ô #6 & Ăn Ngự Tiểu Kỳ Lân (Global)",
      kirinCopySummaryBtn: "Sao chép tóm tắt đội hình",
      riftGlobalBadge: "100% Chuẩn Bản Global",
      riftBannerKicker: "BOSS ÂM DƯƠNG LIÊU • HIỆP GIAN ÁM VỰC (T7 • CN • T2)",
      riftUltraBannerKicker: "BOSS ÂM DƯƠNG LIÊU • HIỆP GIAN ÁM VỰC & CỰC • X2 MÁU",
      riftRegionSelectKicker: "CHỌN VÙNG ÁM VỰC & TỔ HỢP 1 ĐỘI ĐÁNH CẢ 4 VÙNG (5 GIÁO ÁN)",
      riftKindAll: "Tất cả",
      riftKindUniversal: "Tổ Hợp 4 Vùng & Cực",
      riftKindRealm: "Khắc Chế Từng Vùng",
      riftTagUniversal: "Đa Dụng 4 Vùng",
      riftTagRealm: "Khắc Chế Vùng",
      riftSearchPlaceholder: "Tìm vùng Ám Vực hoặc chủ lực (Thần Long, Bạch Hồ, Hắc Báo, Khổng Tước, Bình Tướng Môn, Cát Diệp, Thiên Chiếu...)",
      riftEmptyFilter: "Không tìm thấy giáo án Hiệp Gian Ám Vực phù hợp từ khóa.",
      riftModeKicker: "CHỌN PHƯƠNG ÁN ĐỘI HÌNH THEO KHO THỨC THẦN GLOBAL",
      riftStageKicker: "CHỌN MỤC TIÊU (THỦ LĨNH • PHÓ TƯỚNG • TINH ANH)",
      riftRulesTitle: "3 Nguyên Tắc Khắc Chế Cơ Chế Ám Vực & Đạt Trần Thưởng Cá Nhân (Global)",
      riftCopySummaryBtn: "Sao chép tóm tắt đội hình",
      riftMapHudKicker: "BẢN ĐỒ HIỆP GIAN ÁM VỰC TRONG GAME • BẤM CHỌN CON BOSS BẠN CẦN ĐÁNH",
      riftAttemptsHudLabel: "Lượt cá nhân:",
      riftAttemptsChief: "Thủ Lĩnh 2/2",
      riftAttemptsDeputy: "Phó Tướng 4/4",
      riftAttemptsElite: "Tinh Anh 6/6",
      riftSealLinkChief: "▲ Liên kết Phong Ấn: Hạ 2 Phó Tướng → Xóa sạch 2 hộ vệ hai bên Thủ Lĩnh ▲",
      riftSealLinkDeputy: "▲ Liên kết Phong Ấn: Hạ 6 Tinh Anh → Giảm mạnh máu quái phụ Phó Tướng ▲",
      riftNodeViewing: "● Đang xem đội này",
      riftNodeClickHint: "Xem đội đánh mục tiêu này →",
      riftTargetBannerPrefix: "ĐỘI HÌNH ĐÁNH MỤC TIÊU:",
      riftPickRosterLabel: "Chọn đội theo kho thức thần của bạn:",
      riftTagChiefShort: "Thủ Lĩnh",
      riftTagDeputyShort: "Phó Tướng",
      riftTagEliteShort: "Tinh Anh",
      riftTagMinionShort: "Quái Nhỏ",
      riftSerpentBarTitle: "Quái Nhỏ (Xà Ma Ám Vực) • Vòng lặp 0/100",
      riftSerpentBarDesc: "Mỗi đợt tiêu diệt Quái Nhỏ trên bản đồ sẽ tăng cộng dồn chỉ số Công & Thủ cho toàn bộ thành viên Âm Dương Liêu.",
      secretGlobalBadge: "100% Chuẩn Bản Global",
      secretBannerKicker: "PHÓ BẢN BÍ MẬT • ĐUA TỐC BẢNG XẾP HẠNG TUẦN",
      secretBlitzBannerKicker: "PHÓ BẢN BÍ MẬT • THỬ THÁCH BÁCH CHIẾN ĐỔI TƯỚNG HÀNG NGÀY",
      secretBannerTitle: "Yêu Đao Chi Bí Tịch — Giáo Án Đua Tốc Tầng 1 – 10 (Bản Global)",
      secretBannerDesc: "Tổng hợp các biến thể đua tốc Yêu Đao Cơ mới nhất đã lọc bỏ hoàn toàn thức thần độc quyền máy chủ Trung để 100% sử dụng được trên bản Quốc Tế (Global): khắc chế phản sát thương 30% & Kính Cơ, kèm mốc chỉ số và nạp 1 chạm vào bàn Xếp Đội.",
      secretDungeonSelectKicker: "CHỌN PHÓ BẢN BÍ MẬT LUÂN PHIÊN HÀNG TUẦN (12 PHÓ BẢN)",
      secretKindAll: "Tất cả",
      secretKindSpeed: "Đua Tốc",
      secretKindBlitz: "Bách Chiến",
      secretTagSpeed: "Đua Tốc",
      secretTagBlitz: "Bách Chiến",
      secretSearchPlaceholder: "Tìm phó bản đua tốc (Yêu Đao, Vũ Nữ, Sơn Thố, Hồng Diệp, Hoang Xuyên...)",
      secretEmptyFilter: "Không tìm thấy phó bản bí mật phù hợp từ khóa.",
      secretModeKicker: "CHỌN PHƯƠNG ÁN ĐUA TỐC THEO KHO NGỰ HỒN",
      secretStageKicker: "CHỌN CỤM TẦNG (TẦNG 1 – TẦNG 10)",
      secretRulesTitle: "3 Mẹo Cắt Giây & Chống Tự Phản Chết Trên Máy Chủ Global",
      secretZoneRulesTitle: "3 Nguyên Tắc Khắc Chế Cơ Chế & Tối Ưu Thời Gian Trên Bản Global",
      secretCopySummaryBtn: "Sao chép tóm tắt đội hình",
      drawerHeader: "Hồ Sơ Thức Thần & Kỹ Năng",
      todaySpotlightKicker: "TIÊU ĐIỂM PHÙNG MA HÔM NAY",
      openFormationBtn: "Mở Sơ Đồ Đội Hình",
      copyCodeBtn: "Sao chép mã đội hình",
      watchVideoBtn: "Mở video gốc",
      watchDriveVideoBtn: "Mở video gốc",
      driveVietsubBadge: "Bản Vietsub",
      authorLabel: "Tác giả:",
      videoLinkLabel: "Link video gốc:",
      copyLinkBtn: "Sao chép link",
      wideVideoBtn: "Khung rộng",
      normalVideoBtn: "Khung chuẩn",
      hideVideoBtn: "Thu gọn video",
      showVideoBtn: "Hiện video thao tác",
      loadBuilderBtn: "Nạp vào Xếp Đội",
      scheduleKicker: "LỊCH HOẠT ĐỘNG MÁY CHỦ",
      scheduleTitle: "Khung Giờ Chiến Đấu Hàng Ngày",
      metaShowcaseKicker: "THỨC THẦN CHỦ LỰC",
      metaShowcaseTitle: "Đội Ngũ Thức Thần Trọng Tâm 2026",
      viewAllShikigami: "Xem toàn bộ thức thần",
      collabTag: "Collab",
      todayTag: "Hôm nay",
      thisWeekTag: "Tuần này",
      nextWeekTag: "Tuần sau",
      ultraTag: "Cực",
      normalTag: "Thường",
      buffStepperKicker: "CHU KỲ 7 TỪ TỐ BIẾN DỊ TUẦN",
      buffStepperTitle: "Chọn Hiệu Ứng Tuần Của Boss Cực",
      greenMark: "Dấu Xanh",
      brokenShort: "Lẻ",
      speedAxisOnlyTitle: "Trục Tốc Độ Chuẩn",
      championSkillsTitle: "Anh Kiệt / Âm Dương Sư & Kỹ Năng Sử Dụng",
      bondlingCardTitle: "Khế Linh & Thuộc Tính Ấn",
      phaseStepsTitle: "Quy Trình Thao Tác Chiến Đấu Theo Pha",
      clickHeroHint: "Bấm ảnh thức thần để xem kỹ năng",
      filterAll: "Tất cả",
      filterMetaOnly: "Chủ lực 2026",
      heroSearchPlaceholder: "Lọc theo tên thức thần...",
      soulSearchPlaceholder: "Lọc theo tên hoặc hiệu ứng ngự hồn...",
      recommendedSouls: "Ngự hồn đề xuất",
      viewSkillSheet: "Chi tiết kỹ năng",
      tabSouls: "Ngự Hồn",
      tabBondlings: "Khế Linh",
      tabChampions: "Anh Kiệt & Âm Dương Sư",
      bonus2pc: "Bộ 2 món",
      effect4pc: "Hiệu ứng 4 món",
      activeSkillsLabel: "Kỹ năng mang theo",
      passiveSkillLabel: "Nội tại cốt lõi",
      tacticalNoteLabel: "Lưu ý vận hành",
      pvpTabDuel: "Đấu Kỹ Danh Sĩ",
      pvpTabDraft: "Sách Chọn Tướng",
      pvpTabDemon: "Đội Hình Bách Quỷ Dịch",
      trapTier: "Bẫy Tự Động",
      scoreLabel: "Điểm ưu tiên",
      orbUnit: "Lửa",
      passiveTag: "Bị động",
      skillUpgradesTitle: "Hiệu ứng nâng cấp kỹ năng",
      featuredBossTeams: "Xuất hiện trong đội hình Phùng Ma",
      featuredGuildTeams: "Xuất hiện trong đội hình Boss Hội",
      featuredKirinTeams: "Xuất hiện trong đội hình Săn Kỳ Lân Hội",
      featuredRaidTeams: "Xuất hiện trong đội hình Boss Hội & Thoái Trị",
      featuredRiftTeams: "Xuất hiện trong đội hình Hiệp Gian Ám Vực",
      featuredPvpTeams: "Góp mặt trong đội hình Đấu Kỹ",
      preAwakeBtn: "Trước Thức Tỉnh",
      postAwakeBtn: "Sau Thức Tỉnh",
      ascendedBadge: "Hoàn Chỉnh (Không Cần Thức Tỉnh)",
      statsCompareTitle: "Chỉ Số Cơ Bản Lv.40 • 6★ (Trước & Sau Thức Tỉnh)",
      statsSingleTitle: "Chỉ Số Cơ Bản Lv.40 • 6★",
      statColName: "Thuộc tính",
      statColPre: "Trước Thức Tỉnh",
      statColPost: "Sau Thức Tỉnh",
      statColValue: "Chỉ số",
      statAtk: "Tấn Công",
      statHp: "Máu Tối Đa",
      statDef: "Phòng Thủ",
      statSpd: "Tốc Độ",
      statCrit: "Chí Mạng",
      statCritDmg: "ST Chí Mạng",
      statEffHit: "Chính Xác",
      statEffRes: "Kháng Hiệu Ứng",
      awakeMatsLabel: "Nguyên liệu Thức Tỉnh",
      skillsPanelTitle: "Bộ Kỹ Năng Chính Thức",
      awakeEnhancedBadge: "Cường hóa Thức Tỉnh",
      awakeUnlockedBadge: "Mở khóa Thức Tỉnh",
      awakeLockedHint: "Kỹ năng này chỉ mở khóa sau khi Thức Tỉnh (chuyển sang chế độ Sau Thức Tỉnh để xem chi tiết).",
      bondSectionTitle: "Bond & Liên Kết Phối Hợp",
      bondLoadoutLabel: "Ngự Hồn & Chỉ Số 2 / 4 / 6 Chuẩn",
      bondBondlingLabel: "Khế Linh (Bondling) Tương Thích",
      bondDemonLabel: "Bond Hệ Tộc (Bách Quỷ Kỳ Cục)",
      bondPartnersLabel: "Bond Đồng Đội & Nhân Vật Liên Kết",
      loadingSkills: "Đang tải bộ kỹ năng chi tiết...",
      noSkillsData: "Chưa có dữ liệu kỹ năng chi tiết.",
      coreUnitTag: "Chủ lực",
      goldCostUnit: "Vàng",
      builderKicker: "MÔ PHỎNG TRỤC TỐC ĐỘ",
      builderTitle: "Bàn Xếp Đội Hình & Thứ Tự Hành Động",
      builderLoadPresetLabel: "Nạp nhanh từ đội hình Boss mẫu:",
      builderSelectPreset: "— Chọn đội hình mẫu để nạp —",
      builderExportBtn: "Sao chép bản phối đội hình",
      builderSlotPrefix: "Vị trí",
      builderSpeedInput: "Tốc độ",
      builderOnmyojiName: "Anh Kiệt / Âm Dương Sư",
      builderSize5Btn: "5 Thức Thần (Đội chuẩn)",
      builderSize6Btn: "6 Thức Thần (Ca Kỹ / Kỳ Lân)",
      speedTimelineTitle: "Thứ Tự Ra Chiêu Thực Tế (Từ Nhanh Đến Chậm)",
      cgSearchPlaceholder: "Tìm phim CG theo tên thức thần, cốt truyện...",
      cgSynopsisLabel: "Bối Cảnh & Tóm Tắt Cốt Truyện",
      cgDialogueLabel: "Bản Dịch Lời Thoại Tiêu Biểu",
      cgTranscriptLabel: "Phụ Đề Lời Thoại Theo Giây (Bấm Để Tua)",
      cgNoSpeechHint: "Phim CG âm nhạc / hành động (không có lời thoại)",
      cgSubLiveBadge: "VIETSUB ĐỒNG BỘ",
      cgSubOnBtn: "Phụ đề: Bật",
      cgSubOffBtn: "Phụ đề: Tắt",
      cgFullscreenBtn: "Toàn màn hình",
      cgDownloadSrtBtn: "Tải .SRT",
      cgFeaturedHeroesLabel: "Thức Thần Xuất Hiện",
      cgDirectMp4Btn: "Mở video HD gốc",
      cgWatchYoutubeBtn: "Xem trên YouTube",
      cgPlaylistBtn: "Danh sách phát YouTube",
      cgSourceYoutubeBtn: "Nguồn phát: YouTube Vietsub 1080p",
      cgSourceDriveBtn: "Nguồn phát: Bản Vietsub HD",
      cgSourceDirectBtn: "Nguồn phát: Máy chủ gốc",
      cgWatchDriveBtn: "Mở video HD gốc",
      cgYoutubeBadge: "YouTube Vietsub",
      cgDriveBadge: "Bản Vietsub",
      cgWatchFromDossier: "Xem Phim CG Có Vietsub",
      shardBannerKicker: "ÂM DƯƠNG LIÊU • KHẾ ƯỚC THỨC THẦN",
      shardBannerTitle: "Sàn Cầu Nguyện & Trao Đổi Mảnh Thức Thần",
      shardBannerDesc: "Mô phỏng bảng Cầu Nguyện trong game: đăng mảnh đang cầu kèm tiến độ (12/50, 0/60), tự động ghép cặp hai chiều với kho mảnh cá nhân và xuất ảnh Bảng Đổi Mảnh HD để đăng hội nhóm.",
      shardTabBoard: "Sàn Cầu Nguyện Cộng Đồng",
      shardTabVault: "Kho Mảnh Cá Nhân & Tạo Ảnh HD",
      shardPostBtn: "+ Đăng Cầu & Đổi Mảnh",
      shardEditModalTitle: "Đăng Cầu Nguyện & Trao Đổi Mảnh Thức Thần",
      shardAutoMatchBtn: "Ghép Cặp Khớp Kho Mảnh",
      shardMatch2Way: "⇄ KHỚP ĐỔI 2 CHIỀU",
      shardMatchHave: "★ CÓ MẢNH BẠN CẦN",
      shardMatchWant: "◆ CẦN MẢNH BẠN DƯ",
      shardMineTag: "Bài của bạn",
      shardWishingLabel: "ĐANG CẦU NGUYỆN",
      shardOfferingLabel: "KHO MẢNH MANG ĐỔI",
      shardNoOffersHint: "Thương lượng mảnh theo yêu cầu",
      shardRemainPrefix: "Còn thiếu",
      shardPieceUnit: "mảnh",
      shardCompleteTag: "Đã đủ mảnh",
      shardServerAll: "Tất cả máy chủ",
      shardServerGlobal: "Quốc Tế (Global)",
      shardServerAsia: "Châu Á / VN",
      shardServerCn: "Trung Quốc (CN)",
      shardServerJp: "Nhật Bản (JP)",
      shardServerTwhk: "Đài - Hồng (TW/HK)",
      shardGuildAll: "Mọi quy tắc Hội",
      shardGuildMove: "Mình sang Hội bạn",
      shardGuildStay: "Bạn sang Hội mình",
      shardGuildFlex: "Thương lượng Hội",
      shardGuildFriend3: "Bạn thân 3 hoa (Không đổi Hội)",
      shardRatioPrefix: "Tỷ lệ",
      shardRatioFlex: "Thỏa thuận",
      shardSearchPlaceholder: "Tìm theo tên thức thần cần cầu, mảnh mang đổi hoặc tên người chơi...",
      shardContactBtn: "Liên Hệ Đổi Mảnh",
      shardCopyIgnBtn: "Chép Tên / ID",
      shardShareBtn: "Chia sẻ thẻ",
      shardEditBtn: "Sửa bài",
      shardDeleteBtn: "Đã đủ / Xóa",
      shardPlusOneBtn: "+1 Mảnh hôm nay",
      shardEmptyBoardTitle: "Chưa có bài cầu nguyện nào khớp bộ lọc hiện tại",
      shardEmptyBoardDesc: "Hãy bấm «+ Đăng Cầu & Đổi Mảnh» để mở thẻ cầu nguyện đầu tiên giống trong Âm Dương Liêu, hoặc thiết lập Kho Mảnh Cá Nhân để xuất ảnh đăng hội nhóm!",
      shardVaultProfileTitle: "Thông Tin Âm Dương Sư & Quy Tắc Giao Dịch",
      shardIgnLabel: "Tên Ingame & ID (*)",
      shardIgnPlaceholder: "VD: 18xjuly #204918",
      shardGuildNameLabel: "Tên Âm Dương Liêu (Hội)",
      shardGuildNamePlaceholder: "VD: Bách Quỷ Dạ Hành",
      shardServerLabel: "Máy chủ",
      shardGuildRuleLabel: "Quy tắc di chuyển Hội",
      shardRatioLabel: "Tỷ lệ trao đổi",
      shardContactLabel: "Link Facebook / Zalo / Discord liên hệ",
      shardContactPlaceholder: "https://www.facebook.com/...",
      shardNoteLabel: "Ghi chú thêm (giờ online, mảnh ưu tiên...)",
      shardNotePlaceholder: "VD: Online 20h mỗi tối, xin mảnh đều đặn không trễ ngày...",
      shardVaultWishesTitle: "Mục Tiêu Đang Cầu Nguyện (Tối Đa 4 Thức Thần)",
      shardAddWishBtn: "+ Thêm mục tiêu cầu",
      shardVaultOffersTitle: "Kho Mảnh Dư Mang Đổi (Bấm Avatar Để Thêm)",
      shardOffersSelectedLabel: "Mảnh đã chọn mang đổi (nhập số lượng mảnh đang có):",
      shardOffersEmptyHint: "Kho mảnh mang đổi đang trống — hãy bấm vào avatar thức thần ở trên để tự tạo kho riêng cho tài khoản của bạn.",
      shardClearOffersBtn: "Xóa hết kho mảnh",
      shardPreviewKicker: "XEM TRƯỚC BẢNG ĐỔI MẢNH CHUẨN TRONG GAME",
      shardPreviewTitle: "Bảng Cầu Nguyện & Đổi Mảnh Thức Thần",
      shardExportPngBtn: "Tải Ảnh Bảng Đổi Mảnh HD (.PNG)",
      shardCopyPostBtn: "Sao chép bài đăng Facebook",
      shardPublishVaultBtn: "Đăng thẳng lên Sàn Cầu Nguyện Web",
      shardLoadFromVaultBtn: "Nạp nhanh từ Kho Mảnh Cá Nhân",
      shardSubmitPostBtn: "Đăng Lên Sàn Cầu Nguyện",
      shardSelectWantLabel: "Chọn Thức Thần Cần Cầu Nguyện (*)",
      shardCurMaxLabel: "Tiến độ mảnh hiện tại / Tổng mảnh cần ghép",
      shardWishFromDossierBtn: "Cầu & Đổi Mảnh Thức Thần Này",
      toastShardSaved: "Đã đăng thẻ Cầu & Đổi Mảnh thành công!",
      toastShardDeleted: "Đã xóa bài cầu mảnh.",
      toastShardIgnReq: "Vui lòng nhập Tên Ingame / ID của bạn!",
      toastShardOffersReq: "Vui lòng chọn ít nhất 1 mảnh mang đổi trong Kho Mảnh trước khi đăng hoặc giao dịch!",
      toastNeedVaultBeforeTrade: "Vui lòng tạo Kho Mảnh Cá Nhân (Tên Ingame + ít nhất 1 mảnh dư) trước khi đổi mảnh!",
      vaultGateTitle: "Bước 1/2: Tạo Kho Mảnh Cá Nhân Trước Khi Đổi Mảnh",
      vaultGateDesc: "Để chống spam và đính kèm hồ sơ mảnh đối ứng cho chủ bài xem, bạn chỉ cần nhập Tên Ingame & bấm chọn ít nhất 1 mảnh đang dư bên dưới rồi bấm nút tiếp tục.",
      vaultGateResumeTradeBtn: "✓ Lưu Kho Mảnh & Mở Lại Kèo Đổi Ngay",
      vaultGateResumePostBtn: "✓ Lưu Kho Mảnh & Tiếp Tục Đăng Bài",
      vaultGateCancelBtn: "Để sau",
      tradeYourVaultHas: "★ Kho bạn có",
      tradeYourVaultZero: "Kho bạn: 0",
      tradeNoMatchingShardBtn: "Thiếu mảnh chủ bài cầu",
      tradeMissingWantedBanner: "Bạn hiện không có mảnh nào mà chủ bài đang cầu trong Kho Mảnh Cá Nhân (Kho bạn: 0) nên không thể gửi yêu cầu đổi. Nếu bạn đang có mảnh này trong game, hãy cập nhật vào Kho Mảnh trước.",
      tradeUpdateVaultBtn: "+ Cập nhật Kho Mảnh Cá Nhân",
      tradeSameHeroBlocked: "Trùng mảnh giao",
      toastRequesterMissingShard: "Bạn không có đủ số lượng mảnh chủ bài đang cầu trong Kho Mảnh Cá Nhân!",
      toastOwnerAcceptRequesterEmpty: "Người gửi hiện không có đủ mảnh này trong Kho Mảnh Cá Nhân để chốt kèo!",
      toastSameHeroSwap: "Không thể đổi hai mảnh cùng một Thức Thần cho nhau!",
      tradeVaultAttachedNote: "✓ Tự động đính kèm hồ sơ Kho Mảnh của bạn để chủ bài đối chiếu",
      shardModalVaultManagedNote: "✓ Kho mảnh mang đổi được quản lý riêng tại tab Kho Mảnh Cá Nhân và tự động dùng để đối chiếu khi giao dịch.",
      toastHeroInWishesConflict: "Thức Thần này đang nằm trong mục tiêu cầu mảnh của bạn nên không thêm vào Kho Mảnh Dư!",
      tradeReqVaultSnapshotTitle: "KHO MẢNH HIỆN CÓ CỦA NGƯỜI GỬI",
      toastPosterReady: "Đã xuất ảnh Bảng Đổi Mảnh HD (.PNG)!",
      shardPosterHeader: "BẢNG CẦU NGUYỆN & TRAO ĐỔI MẢNH THỨC THẦN",
      shardPosterFooter: "Tạo tự động tại Cẩm Nang Onmyoji",
      authSignInBtn: "Đăng nhập",
      authSignOutBtn: "Thoát",
      authModalKicker: "XÁC THỰC TÀI KHOẢN ÂM DƯƠNG SƯ",
      authModalTitle: "Đăng Nhập Để Cầu & Đổi Mảnh Trực Tuyến",
      authModalDesc: "Đăng nhập 1 chạm bằng tài khoản Google hoặc Facebook thật để đăng thẻ cầu mảnh, chống giả mạo ID và đồng bộ Kho Mảnh giữa Điện thoại & Máy tính.",
      authGoogleBtn: "Tiếp tục với Google",
      authFacebookBtn: "Tiếp tục với Facebook",
      authBenefit1: "Đồng bộ Kho Mảnh Cá Nhân & tiến độ xin mảnh (+1/ngày) trên mọi thiết bị.",
      authBenefit2: "Gắn nhãn tài khoản xác thực chính chủ (Google / Facebook), chống spam sàn.",
      authBenefit3: "Xem sàn và xuất ảnh Bảng Đổi Mảnh HD (.PNG) vẫn luôn mở tự do không cần đăng nhập.",
      authProviderPendingGoogle: "Đăng nhập Google đang chờ Admin bật Client ID trên bảng điều khiển Supabase Auth.",
      authProviderPendingFacebook: "Đăng nhập Facebook đang chờ Admin bật App ID trên bảng điều khiển Supabase Auth.",
      authCloudSyncedText: "Đã đồng bộ Kho Mảnh đám mây theo tài khoản của bạn",
      authCloudGuestText: "Đang lưu tạm trên thiết bị này — Đăng nhập để đồng bộ Điện thoại & PC",
      authSyncLoginBtn: "Đăng nhập đồng bộ",
      toastSignedOut: "Đã đăng xuất tài khoản.",
      toastQuotaReached: "Mỗi tài khoản chỉ đăng tối đa 6 thẻ cầu mảnh cùng lúc!",
      shardTabInbox: "Yêu Cầu Giao Dịch",
      tradeTopbarBtn: "Giao dịch",
      shardStockLeftPrefix: "Còn",
      shardStockLockedPrefix: "Đã chốt",
      shardStockPendingPrefix: "đặt",
      shardStockSoldOut: "Đã chốt hết",
      tradeSendBtn: "⇄ Gửi Yêu Cầu Trade",
      tradeModalTitle: "Gửi Yêu Cầu Đổi Mảnh Trực Tiếp",
      tradeYouGiveLabel: "Mảnh bạn giao cho chủ bài",
      tradeSelectTakeLabel: "Chọn mảnh bạn muốn nhận từ kho chủ bài (*)",
      tradeFlexibleOption: "Thương lượng mảnh bất kỳ",
      tradeQtyLabel: "Số lượng mảnh muốn đổi",
      tradeMsgLabel: "Lời nhắn gửi chủ bài",
      tradeMsgPlaceholder: "VD: Mình online mỗi tối và có thể sang Hội bạn ngay hôm nay nhé...",
      tradeSubmitBtn: "Gửi Yêu Cầu & Báo Cho Chủ Bài",
      tradeInboxIncomingTitle: "Yêu Cầu Đổi Mảnh Gửi Tới Bạn",
      tradeInboxOutgoingTitle: "Yêu Cầu Bạn Đã Gửi Đi",
      tradeInboxEmptyIn: "Chưa có yêu cầu đổi mảnh nào gửi tới bài của bạn.",
      tradeInboxEmptyOut: "Bạn chưa gửi yêu cầu đổi mảnh nào.",
      tradeGiveVerb: "Giao bạn:",
      tradeTakeVerb: "Nhận về:",
      tradeYouGiveOutVerb: "Bạn giao:",
      tradeStatusPending: "⏳ Chờ phản hồi",
      tradeStatusAccepted: "✓ Đã chốt giao dịch",
      tradeStatusDeclined: "Đã từ chối",
      tradeStatusCancelled: "Đã hủy kèo",
      tradeAcceptBtn: "✓ Chấp nhận & Khóa mảnh",
      tradeDeclineBtn: "Từ chối",
      tradeRestoreBtn: "Hủy kèo & Cộng lại kho",
      tradeCancelReqBtn: "Thu hồi yêu cầu",
      tradeEnablePushBtn: "Bật thông báo đẩy trên trình duyệt",
      tradePushEnabledTag: "● Đang bật thông báo thời gian thực",
      toastTradeReqSent: "Đã gửi yêu cầu đổi mảnh! Chủ bài sẽ nhận được thông báo ngay.",
      toastTradeAccepted: "Đã chốt giao dịch! Tự động cộng số mảnh nhận được vào thanh tiến độ cầu & trừ kho mảnh 2 chiều.",
      toastTradeDeclined: "Đã từ chối yêu cầu giao dịch.",
      toastTradeRestored: "Đã hủy kèo, trừ lại tiến độ cầu và hoàn lại số mảnh vào kho trống!",
      toastTradeInsufficient: "Số mảnh còn trống trong kho không đủ để chốt yêu cầu này!",
      shardAllWishesFullTag: "✓ Đã lấp đủ mảnh cầu",
      toastWishAlreadyFull: "Mục tiêu cầu Thức Thần này đã được lấp đủ mảnh!",
      toastTradeActionError: "Không thể xử lý yêu cầu lúc này, vui lòng tải lại trang và thử lại!",
      cgFavFilter: "★ Đã lưu",
      cgFavAddBtn: "★ Lưu CG",
      cgFavSavedBtn: "★ Đã lưu CG",
      cgViewsUnit: "lượt xem",
      toastCgFavSaved: "Đã lưu phim CG vào tủ phim cá nhân!",
      toastCgFavRemoved: "Đã bỏ lưu phim CG khỏi tủ phim cá nhân.",
      notifNewTradeToast: "Có yêu cầu đổi mảnh mới gửi tới bài cầu nguyện của bạn!",
      notifAcceptedToast: "Yêu cầu đổi mảnh của bạn vừa được chủ bài chấp nhận!",
      toastCopied: "Đã sao chép vào bộ nhớ tạm!",
      toastSynced: "Đã đồng bộ dữ liệu mới nhất!",
      toastLoadedBuilder: "Đã nạp đội hình vào bàn mô phỏng!",
      ariaTheme: "Đổi giao diện Sáng / Tối",
      ariaSync: "Đồng bộ dữ liệu",
      ariaClose: "Đóng",
      ariaMenu: "Đóng / Mở thanh danh mục",
      ariaNotice: "Xem thông báo trang & liên hệ Admin",
      welcomeKicker: "THÔNG BÁO TRANG",
      welcomeTitle: "Chào mừng mọi người đến với Cẩm Nang Onmyoji!",
      welcomeIntro: "Chào mừng các đại nhân ghé thăm Cẩm Nang Onmyoji! Trang web được xây dựng nhằm tổng hợp miễn phí đội hình Phùng Ma 7 ngày, toàn bộ Thức Thần & Collab, Ngự Hồn, Khế Linh cùng giáo án Đấu Kỹ trực quan, dễ tra cứu nhất.",
      welcomeContact: "Trong quá trình sử dụng, nếu mọi người cần bổ sung thêm thông tin đội hình, góp ý tính năng hoặc phát hiện lỗi cần chỉnh sửa, xin vui lòng liên hệ trực tiếp với Admin qua Facebook. Tỳ Mộc & Tửu Thôn xin đa tạ mọi người!",
      welcomeBannerDesc: "Chào mừng các đại nhân đến với trang tổng hợp chiến thuật & đội hình Onmyoji! Nếu mọi người cần bổ sung thông tin, góp ý hoặc báo sửa lỗi, hãy nhắn trực tiếp cho Admin qua Facebook nhé.",
      welcomeFbBtn: "Liên hệ Admin qua Facebook",
      welcomeDetailBtn: "Xem lời chào",
      welcomeEnterBtn: "Bắt đầu khám phá",
      gpOrigHdBadge: "Video HD Gốc",
      gpSourceNativeBtn: "Nguồn phát: Trình phát HD Web",
      gpSourceBiliBtn: "Dự phòng: Bilibili",
      gpSourceDriveBtn: "Dự phòng: Google Drive",
      gpQualityLabel: "Độ phân giải:",
      gpLiveSubOnBtn: "Phụ đề nổi: Bật",
      gpLiveSubOffBtn: "Phụ đề nổi: Tắt",
      gpSpeedPrefix: "Tốc độ:",
      gpSynopsisKicker: "LƯU Ý CỐT LÕI & CHỐNG LỖI THAO TÁC",
      gpTranscriptKicker: "PHỤ ĐỀ & THAO TÁC THEO GIÂY (BẤM ĐỂ TUA)",
      gpFullscreenBtn: "Toàn màn hình",
    },
    en: {
      pageTitle: "Onmyoji Handbook",
      brandTitle: "Onmyoji Handbook",
      brandSubtitle: "Strategy & Lineups",
      navGroup: "DIRECTORY",
      navOverview: "Overview",
      navEncounter: "7-Day Encounter",
      navGuild: "Guild Bosses",
      navKirin: "Guild Kirin Hunt",
      navGuildRaid: "Guild Boss & Raids",
      navRiftBoss: "Rift Boss (Shadows)",
      navSecretZone: "Secret Zone Speed",
      navUber: "Uber Boss",
      uberNavBadge: "Coming Soon",
      uberKicker: "MAJOR SEASONAL EVENT • COMING SOON",
      uberTitle: "Uber Boss Compendium — Coming Soon",
      uberDesc: "Our dedicated Uber Boss event hub will unlock automatically as soon as the new season goes live, featuring tier-by-tier clear formations and daily Bonus Shikigami rotations.",
      uberMod1Title: "1★ – 4★ Fast AoE Clear Lineups",
      uberMod1Desc: "High-efficiency 1-turn wave-clearing setups designed to conserve fatigue without constant Soul swapping.",
      uberMod2Title: "5★ – 6★ Elite Single-Target Boss Killers",
      uberMod2Desc: "Specialized single-target burst and indirect-damage teams tailored against high-modifier 6-Star bosses.",
      uberMod3Title: "7-Day Featured Bonus Shikigami Schedule",
      uberMod3Desc: "Daily lookup table of Shikigami receiving +125%–150% ATK and CRIT DMG bonuses to maximize event points.",
      uberMod4Title: "One-Click Lineup Codes & Champion Loadouts",
      uberMod4Desc: "Ready-to-paste lineup codes, exact turn-order speed axes, and verified clear videos for every event day.",
      navShikigami: "Shikigami & Skills",
      navSouls: "Souls & Bondlings",
      navPvp: "PvP & Auto-Chess",
      navBuilder: "Team & Speed Builder",
      navCg: "Story CG Cinematics",
      navShards: "Shard Exchange",
      mobOverview: "Overview",
      mobEncounter: "Bosses",
      mobShikigami: "Shikigami",
      mobSouls: "Souls",
      mobPvp: "PvP",
      mobShards: "Shards",
      localClock: "Vietnam Time",
      serverClock: "Server Time",
      ytSubKicker: "OFFICIAL YOUTUBE CHANNEL",
      ytSubChannelName: "Tram Cot Truyen Game",
      ytSubDesc: "Watch all 69 Full HD 1080p Subtitled Onmyoji CGs & Story Arcs.",
      ytSubBtn: "Quick Subscribe",
      ytSubCgBtn: "CG Vault",
      ytLeftDockLabel: "Subscribe YouTube",
      modeEncounter: "Encounter",
      modeKirin: "Guild Kirin",
      modeGuildRaid: "Boss Defense & Gate",
      modeRift: "Rift Boss",
      modeDuel: "Celebrity Duel",
      modeDraft: "Draft Duel",
      modeDemon: "Demon Duel",
      statusOpen: "Live",
      statusClosed: "Closed",
      searchPlaceholder: "Search shikigami, souls, weekly bosses...",
      searchEmpty: "No matching entries found.",
      kindHero: "Shikigami",
      kindSoul: "Soul Set",
      kindBoss: "Encounter Boss",
      kindGuild: "Guild Boss",
      kindKirin: "Guild Kirin Hunt",
      kindGuildRaid: "Guild Boss & Raids",
      kindRift: "Rift Boss (Shadows)",
      kindSecret: "Secret Zone Speed",
      guildSelectKicker: "UNIFIED GUILD BOSS COMPENDIUM • ALL-IN-ONE SEARCH (14 GUIDES)",
      guildTabAll: "All Guild Bosses",
      guildTabKirin: "Kirin Hunt",
      guildTabRift: "Rift Shadows",
      guildTabDefense: "Boss Defense • Sat",
      guildBadgeKirin: "Kirin Hunt",
      guildBadgeRift: "Rift Shadows",
      guildBadgeDefense: "Boss Defense",
      guildSearchPlaceholder: "Search any Guild Boss or Shikigami (Boss Defense, Plunderer, Coin Spirit, Nian, Kirin, Rift Shadows, Dragon...)",
      guildEmptyFilter: "No Guild Boss guide matches your search.",
      raidGlobalBadge: "100% Global Server Ready",
      raidDefenseBannerKicker: "GUILD BOSS DEFENSE • SATURDAY RAID (COIN SPIRIT • NIAN • PLUNDERER IMP)",
      raidGateBannerKicker: "GUILD ACTIVITIES • NETHERWORLD GATE 70F & GUILD DOJO RAID",
      raidRegionSelectKicker: "SELECT GUILD BOSS DEFENSE, NETHERWORLD GATE 70F, OR DOJO RAID (5 GUIDES)",
      raidKindAll: "All",
      raidKindDefense: "Boss Defense (Sat)",
      raidKindRaid: "Netherworld & Dojo",
      raidTagDefense: "Boss Defense",
      raidTagRaid: "Gate / Dojo",
      raidSearchPlaceholder: "Search Guild Boss (Coin Spirit, Nian, Imp, Netherworld Gate, Dojo, SP Suzuka, Susanoo, Masakado...)",
      raidEmptyFilter: "No Guild Boss & Raid lineup matches your search.",
      raidModeKicker: "SELECT LATEST GLOBAL-COMPATIBLE LINEUP TIER",
      raidStageKicker: "SELECT BUILD VARIANT & SPEED BENCHMARK",
      raidRulesTitle: "3 Core Zero-Conflict & Speed-Bridge Rules on Global Server",
      raidCopySummaryBtn: "Copy Lineup Summary",
      kirinCoopTag: "Co-op Borrow",
      kirinGlobalBadge: "100% Global Server Ready",
      kirinBannerKicker: "GUILD HUNT • ELEMENTAL KIRIN RAID (MON – THU EST)",
      kirinUnivBannerKicker: "GUILD HUNT • ALL-4-KIRINS 5+1 CO-OP COMPENDIUM",
      kirinRegionSelectKicker: "SELECT DAILY ELEMENTAL KIRIN OR ALL-4-DAYS UNIVERSAL GUIDE (5 GUIDES)",
      kirinKindAll: "All",
      kirinKindUniversal: "All 4 Kirins",
      kirinKindElemental: "Fire • Wind • Water • Thunder",
      kirinTagUniversal: "All-4-Days Meta",
      kirinTagElemental: "Daily Kirin",
      kirinSearchPlaceholder: "Search Kirin or Carry (Fire, Wind, Water, Lightning, Otakemaru, Nekogawa, Susanoo, Amaterasu...)",
      kirinEmptyFilter: "No Guild Kirin lineup matches your search.",
      kirinModeKicker: "SELECT LINEUP TIER BY GLOBAL ROSTER & GUILD CLEAR SPEED",
      kirinStageKicker: "SELECT BUILD VARIANT & STAT BENCHMARK",
      kirinRulesTitle: "3 Core Co-op Slot #6 & Mini-Kirin Split Rules on Global Server",
      kirinCopySummaryBtn: "Copy Lineup Summary",
      riftGlobalBadge: "100% Global Server Ready",
      riftBannerKicker: "GUILD RAID • RIFT SHADOWS (FRI • SAT • SUN EST)",
      riftUltraBannerKicker: "GUILD RAID • RIFT SHADOWS & ULTRA 2X-HP META",
      riftRegionSelectKicker: "SELECT RIFT REALM OR ALL-4-REALMS UNIVERSAL GUIDE (5 GUIDES)",
      riftKindAll: "All",
      riftKindUniversal: "All 4 Realms & Ultra",
      riftKindRealm: "Realm Counters",
      riftTagUniversal: "All-Realms Meta",
      riftTagRealm: "Realm Counter",
      riftSearchPlaceholder: "Search Rift Realm or Carry (Dragon, Fox, Leopard, Peacock, Masakado, Kuzunoha, Amaterasu...)",
      riftEmptyFilter: "No Rift Boss lineup matches your search.",
      riftModeKicker: "SELECT LINEUP TIER BY GLOBAL ROSTER & SOUL QUALITY",
      riftStageKicker: "SELECT TARGET TIER (CHIEF BOSS • DEPUTY • ELITE)",
      riftRulesTitle: "3 Core Realm-Counter & Personal Reward-Cap Rules on Global Server",
      riftCopySummaryBtn: "Copy Lineup Summary",
      riftMapHudKicker: "IN-GAME RIFT'S SHADOW BATTLE MAP • TAP THE EXACT BOSS NODE YOU ARE FIGHTING",
      riftAttemptsHudLabel: "Your Attempts:",
      riftAttemptsChief: "Chief 2/2",
      riftAttemptsDeputy: "Deputy 4/4",
      riftAttemptsElite: "Elite 6/6",
      riftSealLinkChief: "▲ Seal Link: Defeat 2 Deputies → Removes the Chief Boss's 2 side guards ▲",
      riftSealLinkDeputy: "▲ Seal Link: Defeat 6 Elites → Weakens Deputy escort minions ▲",
      riftNodeViewing: "● Viewing This Team",
      riftNodeClickHint: "View lineup for this node →",
      riftTargetBannerPrefix: "ACTIVE LINEUP TARGET:",
      riftPickRosterLabel: "Choose preset by your Shikigami roster:",
      riftTagChiefShort: "Boss",
      riftTagDeputyShort: "Deputy",
      riftTagEliteShort: "Elite",
      riftTagMinionShort: "Minion",
      riftSerpentBarTitle: "Shadow Serpents (Map Minions) • Waves 0/100",
      riftSerpentBarDesc: "Each round of Shadow Serpent minions defeated grants a stacking Guild-wide ATK & DEF bonus across the realm.",
      secretGlobalBadge: "100% Global Server Ready",
      secretBannerKicker: "SECRET ZONE • WEEKLY TIME-ATTACK LADDER",
      secretBlitzBannerKicker: "SECRET ZONE • DAILY ROTATING SHIKIGAMI BLITZ CHALLENGE",
      secretBannerTitle: "Yoto's Blade Secret — Floors 1–10 Speedrun Guide (Global)",
      secretBannerDesc: "Latest Yoto Hime Secret Zone speedrun presets filtered 100% for Shikigami & Champions available on the Global server: engineered against 30% damage reflection & Mirror Lady, with exact stat benchmarks and 1-click Team Builder import.",
      secretDungeonSelectKicker: "SELECT WEEKLY ROTATING SECRET ZONE CHALLENGE (12 ZONES)",
      secretKindAll: "All",
      secretKindSpeed: "Speedrun",
      secretKindBlitz: "Blitz",
      secretTagSpeed: "Speedrun",
      secretTagBlitz: "Blitz",
      secretSearchPlaceholder: "Search Secret Zone (Yoto, Ame Onna, Yamausagi, Momiji, Arakawa...)",
      secretEmptyFilter: "No Secret Zone challenge matches your search.",
      secretModeKicker: "SELECT SPEEDRUN TIER BY SOUL QUALITY",
      secretStageKicker: "SELECT FLOOR BRACKET (FLOORS 1 – 10)",
      secretRulesTitle: "3 Core Anti-Reflect & Time-Saving Rules on Global Server",
      secretZoneRulesTitle: "3 Core Anti-Gimmick & Time-Saving Rules on Global Server",
      secretCopySummaryBtn: "Copy Lineup Summary",
      drawerHeader: "Shikigami Dossier & Official Skills",
      todaySpotlightKicker: "TODAY'S ACTIVE ENCOUNTER SPOTLIGHT",
      openFormationBtn: "Open Formation Board",
      copyCodeBtn: "Copy Lineup Code",
      watchVideoBtn: "Open Original Video",
      watchDriveVideoBtn: "Open Original Video",
      driveVietsubBadge: "Subtitled",
      authorLabel: "Author:",
      videoLinkLabel: "Original Video:",
      copyLinkBtn: "Copy Link",
      wideVideoBtn: "Theater Size",
      normalVideoBtn: "Standard Size",
      hideVideoBtn: "Collapse Video",
      showVideoBtn: "Show Gameplay Video",
      loadBuilderBtn: "Load in Builder",
      scheduleKicker: "SERVER SCHEDULE TELEMETRY",
      scheduleTitle: "Daily Combat Windows",
      metaShowcaseKicker: "META VANGUARD",
      metaShowcaseTitle: "2026 Tier-0 Featured Shikigami",
      viewAllShikigami: "Browse all Shikigami",
      collabTag: "Collab",
      todayTag: "Today",
      thisWeekTag: "This Week",
      nextWeekTag: "Next Week",
      ultraTag: "Ultra",
      normalTag: "Standard",
      buffStepperKicker: "7-WEEK ULTRA MUTATION ROTATION",
      buffStepperTitle: "Select Weekly Ultra Boss Modifier",
      greenMark: "Green Mark",
      brokenShort: "Brk",
      speedAxisOnlyTitle: "Turn-Order Speed Axis",
      championSkillsTitle: "Champion / Onmyoji & Equipped Skills",
      bondlingCardTitle: "Bondling & Skill Imprints",
      phaseStepsTitle: "Phase-by-Phase Battle Execution",
      clickHeroHint: "Click portrait to inspect skills",
      filterAll: "All",
      filterMetaOnly: "2026 Meta",
      heroSearchPlaceholder: "Filter shikigami by name...",
      soulSearchPlaceholder: "Filter souls by name or effect...",
      recommendedSouls: "Recommended Souls",
      viewSkillSheet: "Inspect Skills",
      tabSouls: "Soul Sets",
      tabBondlings: "Bondlings",
      tabChampions: "Champions & Onmyoji",
      bonus2pc: "2-Piece Bonus",
      effect4pc: "4-Piece Effect",
      activeSkillsLabel: "Equipped Active Skills",
      passiveSkillLabel: "Core Passive",
      tacticalNoteLabel: "Operational Note",
      pvpTabDuel: "Celebrity 3000+ Lineups",
      pvpTabDraft: "Draft Duel Tier Book",
      pvpTabDemon: "Demon Duel Synergies",
      trapTier: "Auto Trap",
      scoreLabel: "Draft Score",
      orbUnit: "Orbs",
      passiveTag: "Passive",
      skillUpgradesTitle: "Skill Level Upgrades",
      featuredBossTeams: "Featured in Encounter Lineups",
      featuredGuildTeams: "Featured in Guild Boss Lineups",
      featuredKirinTeams: "Featured in Guild Kirin Lineups",
      featuredRaidTeams: "Featured in Guild Boss & Raid Lineups",
      featuredRiftTeams: "Featured in Rift Boss Lineups",
      featuredPvpTeams: "Featured in Celebrity PvP Lineups",
      preAwakeBtn: "Pre-Awakened",
      postAwakeBtn: "Post-Awakened",
      ascendedBadge: "Fully Ascended (No Awakening Required)",
      statsCompareTitle: "Lv.40 • 6★ Base Stats (Pre vs. Post-Awakening)",
      statsSingleTitle: "Lv.40 • 6★ Base Stats",
      statColName: "Attribute",
      statColPre: "Pre-Awakened",
      statColPost: "Post-Awakened",
      statColValue: "Base Value",
      statAtk: "ATK",
      statHp: "Max HP",
      statDef: "DEF",
      statSpd: "SPD",
      statCrit: "CRIT",
      statCritDmg: "CRIT DMG",
      statEffHit: "Effect HIT",
      statEffRes: "Effect RES",
      awakeMatsLabel: "Awakening Materials",
      skillsPanelTitle: "Official Skill Kit",
      awakeEnhancedBadge: "Awakening Enhanced",
      awakeUnlockedBadge: "Unlocked on Awakening",
      awakeLockedHint: "This skill unlocks upon Awakening (switch to Post-Awakened to inspect full details).",
      bondSectionTitle: "Bonds, Bondling & Team Synergies",
      bondLoadoutLabel: "Optimal Souls & Slot 2 / 4 / 6 Main Stats",
      bondBondlingLabel: "Best-in-Slot Bondling Pairing",
      bondDemonLabel: "Demon Duel Trait Bonds",
      bondPartnersLabel: "Character Bonds & Best Synergy Teammates",
      loadingSkills: "Loading official skill data...",
      noSkillsData: "No skill details available.",
      coreUnitTag: "Core Carry",
      goldCostUnit: "Gold",
      builderKicker: "SPEED AXIS SIMULATOR",
      builderTitle: "Interactive Lineup & Turn-Order Planner",
      builderLoadPresetLabel: "Quick-load from Encounter Boss preset:",
      builderSelectPreset: "— Select a boss preset to load —",
      builderExportBtn: "Copy Lineup Build Sheet",
      builderSlotPrefix: "Slot",
      builderSpeedInput: "Speed",
      builderOnmyojiName: "Champion / Onmyoji",
      builderSize5Btn: "5 Shikigami (Standard)",
      builderSize6Btn: "6 Shikigami (Songstress / Kirin)",
      speedTimelineTitle: "Computed Turn-Order Timeline (Fastest to Slowest)",
      cgSearchPlaceholder: "Search CG cinematics by Shikigami or arc...",
      cgSynopsisLabel: "Story Context & Translated Synopsis",
      cgDialogueLabel: "Translated Iconic CG Dialogue",
      cgTranscriptLabel: "Time-Synced Subtitle Script (Click to Seek)",
      cgNoSpeechHint: "Instrumental / Action CG (No Spoken Dialogue)",
      cgSubLiveBadge: "ENGSUB SYNCED",
      cgSubOnBtn: "Subtitles: ON",
      cgSubOffBtn: "Subtitles: OFF",
      cgFullscreenBtn: "Fullscreen",
      cgDownloadSrtBtn: "Save .SRT",
      cgFeaturedHeroesLabel: "Featured Shikigami",
      cgDirectMp4Btn: "Open Direct HD Video",
      cgWatchYoutubeBtn: "Watch on YouTube",
      cgPlaylistBtn: "YouTube Playlist",
      cgSourceYoutubeBtn: "Source: YouTube 1080p",
      cgSourceDriveBtn: "Source: Subtitled HD",
      cgSourceDirectBtn: "Source: Original CDN",
      cgWatchDriveBtn: "Open Original HD Video",
      cgYoutubeBadge: "YouTube HD",
      cgDriveBadge: "Subtitled HD",
      cgWatchFromDossier: "Watch Subtitled Story CG",
      shardBannerKicker: "ONMYOJI GUILD • CONTRACT SHARD WISH",
      shardBannerTitle: "Guild Wish & Shikigami Shard Exchange",
      shardBannerDesc: "In-game Guild Wish experience: post wanted shards with live progress bars (12/50, 0/60), auto-match 2-way trades against your shard vault, and export HD trade posters for community groups.",
      shardTabBoard: "Community Wish Board",
      shardTabVault: "My Shard Vault & HD Trade Poster",
      shardPostBtn: "+ Post Shard Wish",
      shardEditModalTitle: "Post Shikigami Shard Wish & Trade Offer",
      shardAutoMatchBtn: "Auto-Match My Vault",
      shardMatch2Way: "⇄ 2-WAY DIRECT MATCH",
      shardMatchHave: "★ HAS SHARD YOU WANT",
      shardMatchWant: "◆ WANTS YOUR SHARD",
      shardMineTag: "Your Listing",
      shardWishingLabel: "WISHING FOR",
      shardOfferingLabel: "OFFERING SHARDS",
      shardNoOffersHint: "Open to flexible shard offers",
      shardRemainPrefix: "Missing",
      shardPieceUnit: "shards",
      shardCompleteTag: "Completed",
      shardServerAll: "All Servers",
      shardServerGlobal: "Global",
      shardServerAsia: "Asia",
      shardServerCn: "China (CN)",
      shardServerJp: "Japan (JP)",
      shardServerTwhk: "TW / HK",
      shardGuildAll: "All Guild Rules",
      shardGuildMove: "Can Join Your Guild",
      shardGuildStay: "Please Join My Guild",
      shardGuildFlex: "Guild Negotiable",
      shardGuildFriend3: "Tier-3 Bond Friend (No Guild Move)",
      shardRatioPrefix: "Ratio",
      shardRatioFlex: "Negotiable",
      shardSearchPlaceholder: "Filter by wanted shard, offered shard, or player IGN...",
      shardContactBtn: "Contact to Trade",
      shardCopyIgnBtn: "Copy IGN / ID",
      shardShareBtn: "Share Card",
      shardEditBtn: "Edit",
      shardDeleteBtn: "Done / Delete",
      shardPlusOneBtn: "+1 Daily Shard",
      shardEmptyBoardTitle: "No active shard wishes match your current filter",
      shardEmptyBoardDesc: "Click «+ Post Shard Wish» to publish an in-game style wish card, or open My Shard Vault to export an HD trade image for Facebook & Discord groups!",
      shardVaultProfileTitle: "Onmyoji Profile & Trading Preferences",
      shardIgnLabel: "In-Game Name & ID (*)",
      shardIgnPlaceholder: "e.g. 18xjuly #204918",
      shardGuildNameLabel: "Guild Name",
      shardGuildNamePlaceholder: "e.g. Night Parade",
      shardServerLabel: "Server",
      shardGuildRuleLabel: "Guild Movement Rule",
      shardRatioLabel: "Trade Ratio",
      shardContactLabel: "Facebook / Discord Contact Link",
      shardContactPlaceholder: "https://www.facebook.com/...",
      shardNoteLabel: "Trade Note (daily wish time, priority...)",
      shardNotePlaceholder: "e.g. Daily wish right after reset, never miss a day...",
      shardVaultWishesTitle: "Wanted Shards (Up to 4 Targets)",
      shardAddWishBtn: "+ Add Wish Target",
      shardVaultOffersTitle: "Excess Shards for Trade (Click Portrait to Add)",
      shardOffersSelectedLabel: "Selected Shards to Offer (set available quantity):",
      shardOffersEmptyHint: "Your offered shard vault is empty — click any Shikigami portrait above to build your personal trade inventory.",
      shardClearOffersBtn: "Clear All Shards",
      shardPreviewKicker: "IN-GAME STYLE SHARD BOARD PREVIEW",
      shardPreviewTitle: "Shikigami Shard Wish & Trade Sheet",
      shardExportPngBtn: "Download HD Trade Poster (.PNG)",
      shardCopyPostBtn: "Copy Group Post Text",
      shardPublishVaultBtn: "Publish Directly to Wish Board",
      shardLoadFromVaultBtn: "Quick-Fill from My Shard Vault",
      shardSubmitPostBtn: "Publish to Wish Board",
      shardSelectWantLabel: "Select Wanted Shikigami (*)",
      shardCurMaxLabel: "Current Shards / Required Total",
      shardWishFromDossierBtn: "Wish & Trade Shards for This Shikigami",
      toastShardSaved: "Shard wish published to the board!",
      toastShardDeleted: "Shard listing removed.",
      toastShardIgnReq: "Please enter your In-Game Name / ID!",
      toastShardOffersReq: "Please add at least 1 offered shard to your Shard Vault before posting or trading!",
      toastNeedVaultBeforeTrade: "Please set up your Personal Shard Vault (IGN + at least 1 offered shard) before trading!",
      vaultGateTitle: "Step 1/2: Set Up Your Personal Shard Vault Before Trading",
      vaultGateDesc: "To prevent empty spam requests and share your trade inventory with the listing owner, enter your IGN & select at least 1 excess shard below, then click continue.",
      vaultGateResumeTradeBtn: "✓ Save Vault & Resume Trade Request",
      vaultGateResumePostBtn: "✓ Save Vault & Continue Posting",
      vaultGateCancelBtn: "Dismiss",
      tradeYourVaultHas: "★ Your vault:",
      tradeYourVaultZero: "Your vault: 0",
      tradeNoMatchingShardBtn: "Missing Wanted Shard",
      tradeMissingWantedBanner: "You do not have any of the shards the owner is wishing for in your Personal Shard Vault (Your vault: 0), so you cannot send a trade request. If you own this shard in-game, add it to your Vault first.",
      tradeUpdateVaultBtn: "+ Update My Shard Vault",
      tradeSameHeroBlocked: "Same shard",
      toastRequesterMissingShard: "You do not have enough of the owner's requested shard in your Personal Shard Vault!",
      toastOwnerAcceptRequesterEmpty: "The requester does not currently have enough of this shard in their Personal Shard Vault!",
      toastSameHeroSwap: "Cannot trade the exact same Shikigami shard for itself!",
      tradeVaultAttachedNote: "✓ Your Personal Shard Vault inventory will be attached for the owner to verify",
      shardModalVaultManagedNote: "✓ Your offered shard inventory is managed separately in Personal Shard Vault and linked automatically during trades.",
      toastHeroInWishesConflict: "This Shikigami is currently in your wish targets and cannot be added to excess shards!",
      tradeReqVaultSnapshotTitle: "REQUESTER'S AVAILABLE SHARD VAULT",
      toastPosterReady: "HD Shard Trade Poster (.PNG) downloaded!",
      shardPosterHeader: "SHIKIGAMI SHARD WISH & EXCHANGE SHEET",
      shardPosterFooter: "Generated via Onmyoji Handbook",
      authSignInBtn: "Sign In",
      authSignOutBtn: "Sign Out",
      authModalKicker: "ONMYOJI ACCOUNT VERIFICATION",
      authModalTitle: "Sign In to Post & Sync Shard Trades",
      authModalDesc: "Sign in with your real Google or Facebook account to publish shard wishes, prevent impersonation, and sync your Shard Vault across Mobile & Desktop.",
      authGoogleBtn: "Continue with Google",
      authFacebookBtn: "Continue with Facebook",
      authBenefit1: "Automatically sync your Shard Vault and daily +1 wish progress across devices.",
      authBenefit2: "Displays a verified Google / Facebook badge on your listings to prevent spam.",
      authBenefit3: "Browsing listings and exporting HD Trade Posters (.PNG) remain 100% free without login.",
      authProviderPendingGoogle: "Google Sign-In is awaiting Admin Client ID activation in Supabase Auth.",
      authProviderPendingFacebook: "Facebook Sign-In is awaiting Admin App ID activation in Supabase Auth.",
      authCloudSyncedText: "Cloud-synced Shard Vault linked to your account",
      authCloudGuestText: "Saved locally on this device — Sign in to sync across Mobile & PC",
      authSyncLoginBtn: "Sign in to sync",
      toastSignedOut: "Signed out successfully.",
      toastQuotaReached: "Maximum 6 active shard wish cards allowed per account!",
      shardTabInbox: "Trade Requests",
      tradeTopbarBtn: "Trades",
      shardStockLeftPrefix: "Left",
      shardStockLockedPrefix: "Locked",
      shardStockPendingPrefix: "req",
      shardStockSoldOut: "All Taken",
      tradeSendBtn: "⇄ Request Trade",
      tradeModalTitle: "Send Direct Shard Trade Request",
      tradeYouGiveLabel: "Shard you will give the owner",
      tradeSelectTakeLabel: "Select available shard you want to receive (*)",
      tradeFlexibleOption: "Negotiate flexible shard",
      tradeQtyLabel: "Number of shards to trade",
      tradeMsgLabel: "Message to listing owner",
      tradeMsgPlaceholder: "e.g. Online daily, can join your guild tonight after reset...",
      tradeSubmitBtn: "Send Request & Notify Owner",
      tradeInboxIncomingTitle: "Incoming Trade Requests to You",
      tradeInboxOutgoingTitle: "Trade Requests You Sent",
      tradeInboxEmptyIn: "No incoming trade requests on your listings yet.",
      tradeInboxEmptyOut: "You have not sent any trade requests yet.",
      tradeGiveVerb: "Gives you:",
      tradeTakeVerb: "Wants:",
      tradeYouGiveOutVerb: "You give:",
      tradeStatusPending: "⏳ Pending",
      tradeStatusAccepted: "✓ Accepted & Reserved",
      tradeStatusDeclined: "Declined",
      tradeStatusCancelled: "Cancelled",
      tradeAcceptBtn: "✓ Accept & Reserve Shards",
      tradeDeclineBtn: "Decline",
      tradeRestoreBtn: "Cancel Deal & Restore Stock",
      tradeCancelReqBtn: "Withdraw Request",
      tradeEnablePushBtn: "Enable Browser Push Alerts",
      tradePushEnabledTag: "● Real-time alerts active",
      toastTradeReqSent: "Trade request sent! The owner is notified in real time.",
      toastTradeAccepted: "Trade accepted! Added received shards to your wish progress bar & deducted stock on both sides.",
      toastTradeDeclined: "Trade request declined.",
      toastTradeRestored: "Deal cancelled, wish progress rolled back, and shards restored to stock!",
      toastTradeInsufficient: "Not enough remaining available shards in stock for this request!",
      shardAllWishesFullTag: "✓ All Wishes Filled",
      toastWishAlreadyFull: "This Shikigami wish target is already completely filled!",
      toastTradeActionError: "Could not process this trade request right now, please refresh and try again!",
      cgFavFilter: "★ Saved",
      cgFavAddBtn: "★ Save CG",
      cgFavSavedBtn: "★ Saved CG",
      cgViewsUnit: "views",
      toastCgFavSaved: "Saved CG to your personal library!",
      toastCgFavRemoved: "Removed CG from your saved library.",
      notifNewTradeToast: "New shard trade request arrived on your listing!",
      notifAcceptedToast: "Your shard trade request was accepted!",
      toastCopied: "Copied to clipboard!",
      toastSynced: "Database synchronized!",
      toastLoadedBuilder: "Preset loaded into Team Builder!",
      ariaTheme: "Toggle Light / Dark Theme",
      ariaSync: "Sync Database",
      ariaClose: "Close",
      ariaMenu: "Toggle Navigation Sidebar",
      ariaNotice: "Site Announcement & Contact Admin",
      welcomeKicker: "SITE ANNOUNCEMENT",
      welcomeTitle: "Welcome Everyone to the Onmyoji Handbook!",
      welcomeIntro: "Welcome, Onmyoji Masters! This community handbook brings together verified 7-Day Encounter Boss lineups, the complete Shikigami & Collab codex, Souls, Bondlings, and PvP strategies in one clean hub.",
      welcomeContact: "If you need additional lineup information, have feature suggestions, or spot any bugs or errors that need fixing, please contact the Admin directly on Facebook below. Ibaraki & Shuten thank you for visiting!",
      welcomeBannerDesc: "Welcome to the Onmyoji strategy & lineup hub! Need extra game info, lineup updates, or want to report a bug for fixing? Reach out directly to the Admin on Facebook.",
      welcomeFbBtn: "Contact Admin on Facebook",
      welcomeDetailBtn: "Read Notice",
      welcomeEnterBtn: "Start Exploring",
      gpOrigHdBadge: "Original HD Video",
      gpSourceNativeBtn: "Source: Web HD Player",
      gpSourceBiliBtn: "Backup: Bilibili",
      gpSourceDriveBtn: "Backup: Google Drive",
      gpQualityLabel: "Quality:",
      gpLiveSubOnBtn: "Overlay Sub: On",
      gpLiveSubOffBtn: "Overlay Sub: Off",
      gpSpeedPrefix: "Speed:",
      gpSynopsisKicker: "CORE MECHANIC & ANTI-FAIL RULES",
      gpTranscriptKicker: "TIMESTAMPED ACTIONS & SUBTITLES (CLICK TO SEEK)",
      gpFullscreenBtn: "Fullscreen",
    },
    zh: {
      pageTitle: "阴阳师指南",
      brandTitle: "阴阳师指南",
      brandSubtitle: "战术与阵容库",
      navGroup: "导航目录",
      navOverview: "战术总览",
      navEncounter: "逢魔七日首领",
      navGuild: "阴阳寮首领",
      navKirin: "狩猎战 · 麒麟",
      navGuildRaid: "寮退治 · 阴界 · 道馆",
      navRiftBoss: "狭间暗域",
      navSecretZone: "秘闻竞速",
      navUber: "超鬼王征伐",
      uberNavBadge: "即将上线",
      uberKicker: "大型限时活动 · 即将上线",
      uberTitle: "超鬼王全星级攻略专区 — 即将开放",
      uberDesc: "超鬼王活动开启后将第一时间同步更新全星级速刷阵容、高星黑名单克制解法以及每日特攻式神轮换表。",
      uberMod1Title: "1★ – 4★ 群体一轮速刷阵容",
      uberMod1Desc: "低疲劳高效清场方案，减少频繁预设切换，快速清理中低星鬼王。",
      uberMod2Title: "5★ – 6★ 极恶词缀单体攻坚",
      uberMod2Desc: "针对高星特殊黑名单词缀（免疫、反击、扣火）定制的单体爆发与间伤阵容。",
      uberMod3Title: "七日特攻式神轮换日历",
      uberMod3Desc: "每日特攻加成式神速查表，充分利用攻击与暴伤加成最大化战功收益。",
      uberMod4Title: "一键阵容码与英杰契灵配置",
      uberMod4Desc: "同步提供游戏内一键导入阵容码、精准配速轴与每日实测冲分视频。",
      navShikigami: "式神与技能图鉴",
      navSouls: "御魂与契灵",
      navPvp: "斗技与百鬼弈",
      navBuilder: "阵容与配速模拟",
      navCg: "剧情CG剧场",
      navShards: "祈愿与换片",
      mobOverview: "总览",
      mobEncounter: "逢魔",
      mobShikigami: "式神",
      mobSouls: "御魂",
      mobPvp: "斗技",
      mobShards: "换片",
      localClock: "越南时间",
      serverClock: "服务器时间",
      ytSubKicker: "官方 YOUTUBE 频道",
      ytSubChannelName: "游戏剧情驿站",
      ytSubDesc: "观看全套 69 部 1080p 高清阴阳师剧情 CG 与主线故事。",
      ytSubBtn: "一键快速订阅",
      ytSubCgBtn: "CG 影院",
      ytLeftDockLabel: "订阅频道",
      modeEncounter: "逢魔之时",
      modeKirin: "狩猎战麒麟",
      modeGuildRaid: "首领退治 & 阴界",
      modeRift: "狭间暗域",
      modeDuel: "名士斗技",
      modeDraft: "协同 / 百鬼弈",
      modeDemon: "平安京麻将棋",
      statusOpen: "开放中",
      statusClosed: "未开放",
      searchPlaceholder: "搜索式神、御魂、逢魔首领...",
      searchEmpty: "未找到匹配条目。",
      kindHero: "式神",
      kindSoul: "御魂",
      kindBoss: "逢魔首领",
      kindGuild: "阴阳寮首领",
      kindKirin: "狩猎战 · 麒麟",
      kindGuildRaid: "寮退治 · 阴界 · 道馆",
      kindRift: "狭间暗域",
      kindSecret: "秘闻竞速",
      guildSelectKicker: "阴阳寮全首领总览 · 一站式检索与高分攻略（共 14 大专题）",
      guildTabAll: "全部寮首领",
      guildTabKirin: "狩猎战麒麟",
      guildTabRift: "狭间暗域",
      guildTabDefense: "首领退治 · 周六",
      guildBadgeKirin: "狩猎战麒麟",
      guildBadgeRift: "狭间暗域",
      guildBadgeDefense: "首领退治",
      guildSearchPlaceholder: "一键搜索阴阳寮首领或式神（首领退治、冥界小鬼、铁鼠、年兽、麒麟、狭间暗域、神龙...）",
      guildEmptyFilter: "未找到匹配的阴阳寮首领攻略。",
      raidGlobalBadge: "100% 国际服可用",
      raidDefenseBannerKicker: "阴阳寮首领退治 · 周六三大首领（铁鼠 · 年兽 · 冥界小鬼）",
      raidGateBannerKicker: "阴阳寮日常讨伐 · 阴界之门 70 层 & 道馆双馆主突破",
      raidRegionSelectKicker: "选择首领退治、阴界之门 70 层或道馆突破方案（共 5 大专题）",
      raidKindAll: "全部",
      raidKindDefense: "首领退治（周六）",
      raidKindRaid: "阴界 & 道馆",
      raidTagDefense: "首领退治",
      raidTagRaid: "阴界 / 道馆",
      raidSearchPlaceholder: "搜索寮首领或主C（铁鼠、年兽、冥界小鬼、阴界之门、道馆、铃鹿、须佐、平将门...）",
      raidEmptyFilter: "未找到匹配的阴阳寮首领阵容攻略。",
      raidModeKicker: "按国际服最新环境与阴阳寮击杀速度选择方案",
      raidStageKicker: "选择具体配置变阵与配速指标",
      raidRulesTitle: "三大机制破防与双阵容零冲突配装要点（国际服通用）",
      raidCopySummaryBtn: "复制阵容配置摘要",
      kirinCoopTag: "寮友协战",
      kirinGlobalBadge: "100% 国际服可用",
      kirinBannerKicker: "阴阳寮狩猎战 · 四大属性麒麟（周一至周四开放）",
      kirinUnivBannerKicker: "阴阳寮狩猎战 · 四麒麟通用 5+1 协战冲榜总览",
      kirinRegionSelectKicker: "选择每日属性麒麟或四麒麟通用方案（共 5 大专题）",
      kirinKindAll: "全部",
      kirinKindUniversal: "四麒麟通用",
      kirinKindElemental: "火 · 风 · 水 · 雷",
      kirinTagUniversal: "四日通吃",
      kirinTagElemental: "单日专配",
      kirinSearchPlaceholder: "搜索属性麒麟或核心主C（火、风、水、雷、麓铭大岳丸、猫川、须佐、天照...）",
      kirinEmptyFilter: "未找到匹配的狩猎战麒麟阵容攻略。",
      kirinModeKicker: "按国际服式神图鉴与阴阳寮击杀速度选择方案",
      kirinStageKicker: "选择具体配置变阵与面板指标",
      kirinRulesTitle: "狩猎战三大协战借人与小麒麟抢御魂要点（国际服通用）",
      kirinCopySummaryBtn: "复制阵容配置摘要",
      riftGlobalBadge: "100% 国际服可用",
      riftBannerKicker: "阴阳寮讨伐 · 狭间暗域（周五至周日开放）",
      riftUltraBannerKicker: "阴阳寮讨伐 · 狭间暗域 & 极双倍血量高分攻略",
      riftRegionSelectKicker: "选择暗域四大区域或四区域通用方案（共 5 大专题）",
      riftKindAll: "全部",
      riftKindUniversal: "四区域通用 · 极",
      riftKindRealm: "单区域机制克制",
      riftTagUniversal: "四域通吃",
      riftTagRealm: "机制克制",
      riftSearchPlaceholder: "搜索暗域区域或核心主C（神龙、白藏主、黑豹、孔雀、平将门、葛叶、天照...）",
      riftEmptyFilter: "未找到匹配的狭间暗域阵容攻略。",
      riftModeKicker: "按国际服式神图鉴与御魂练度选择方案",
      riftStageKicker: "选择讨伐目标（首领 · 副将 · 精英）",
      riftRulesTitle: "狭间暗域三大区域克制与满档奖励要点（国际服通用）",
      riftCopySummaryBtn: "复制阵容配置摘要",
      riftMapHudKicker: "游戏内狭间暗域三层节点地图 · 点击当前攻打目标立即显示对应阵容",
      riftAttemptsHudLabel: "个人挑战次数：",
      riftAttemptsChief: "首领 2/2",
      riftAttemptsDeputy: "副将 4/4",
      riftAttemptsElite: "精英 6/6",
      riftSealLinkChief: "▲ 封印联动：击败下方 2 只副将 → 直接清除首领两侧护卫小怪 ▲",
      riftSealLinkDeputy: "▲ 封印联动：击败下方 6 只精英 → 大幅削弱副将随从血量 ▲",
      riftNodeViewing: "● 当前正在查看",
      riftNodeClickHint: "点击查看该目标阵容 →",
      riftTargetBannerPrefix: "当前阵容针对目标：",
      riftPickRosterLabel: "按您的式神图鉴切换配队：",
      riftTagChiefShort: "首领",
      riftTagDeputyShort: "副将",
      riftTagEliteShort: "精英",
      riftTagMinionShort: "小怪",
      riftSerpentBarTitle: "暗域小怪（蛇魔）· 击杀轮次 0/100",
      riftSerpentBarDesc: "每击杀一轮暗域小怪，即可提升全阴阳寮成员的团队攻击与防御增益。",
      secretGlobalBadge: "100% 国际服可用",
      secretBannerKicker: "秘闻副本 · 每周竞速冲榜攻略",
      secretBlitzBannerKicker: "秘闻副本 · 百战挑战每日未出战式神速刷",
      secretBannerTitle: "妖刀之秘籍 — 1～10层秘闻竞速攻略（国际服通用）",
      secretBannerDesc: "汇总最新妖刀姬秘闻竞速阵容，已完全剔除国服独占联动式神，100%适配国际服已实装式神与英杰：针对30%伤害反弹与镜姬调轴，附精确面板指标与一键导入配速器。",
      secretDungeonSelectKicker: "选择每周轮换秘闻副本（共 12 个竞速 / 百战副本）",
      secretKindAll: "全部",
      secretKindSpeed: "竞速挑战",
      secretKindBlitz: "百战挑战",
      secretTagSpeed: "竞速",
      secretTagBlitz: "百战",
      secretSearchPlaceholder: "搜索秘闻副本（妖刀、雨女、山兔、红叶、荒川、镰鼬...）",
      secretEmptyFilter: "未找到匹配的秘闻副本。",
      secretModeKicker: "按御魂练度选择竞速方案",
      secretStageKicker: "选择层数区间（第 1 层 ～ 第 10 层）",
      secretRulesTitle: "国际服妖刀竞速三大防反伤与省秒要点",
      secretZoneRulesTitle: "本副本三大机制克制与国际服省秒要点",
      secretCopySummaryBtn: "复制阵容配置摘要",
      drawerHeader: "式神档案与官方技能详情",
      todaySpotlightKicker: "今日逢魔首领焦点",
      openFormationBtn: "打开阵容配置面板",
      copyCodeBtn: "复制阵容码",
      watchVideoBtn: "打开原视频",
      watchDriveVideoBtn: "打开原视频",
      driveVietsubBadge: "译制高清版",
      authorLabel: "作者：",
      videoLinkLabel: "原视频链接：",
      copyLinkBtn: "复制链接",
      wideVideoBtn: "宽屏模式",
      normalVideoBtn: "标准尺寸",
      hideVideoBtn: "收起视频",
      showVideoBtn: "展开实操视频",
      loadBuilderBtn: "导入配速器",
      scheduleKicker: "全服活动日程",
      scheduleTitle: "每日玩法开放时段",
      metaShowcaseKicker: "版本核心式神",
      metaShowcaseTitle: "2026 版本主流核心式神",
      viewAllShikigami: "查看全部式神",
      collabTag: "联动",
      todayTag: "今日",
      thisWeekTag: "本周词缀",
      nextWeekTag: "下周预告",
      ultraTag: "极首领",
      normalTag: "常规",
      buffStepperKicker: "极首领七周词缀轮换",
      buffStepperTitle: "选择极首领每周变异词缀",
      greenMark: "绿标",
      brokenShort: "散",
      speedAxisOnlyTitle: "标准配速轴",
      championSkillsTitle: "英杰 / 阴阳师与携带技能",
      bondlingCardTitle: "契灵与术印配置",
      phaseStepsTitle: "分阶段实战操作流程",
      clickHeroHint: "点击式神头像查看技能",
      filterAll: "全部",
      filterMetaOnly: "2026主流",
      heroSearchPlaceholder: "输入式神名称筛选...",
      soulSearchPlaceholder: "输入御魂名称或效果筛选...",
      recommendedSouls: "推荐御魂",
      viewSkillSheet: "查看技能",
      tabSouls: "御魂图鉴",
      tabBondlings: "契灵图鉴",
      tabChampions: "英杰与阴阳师",
      bonus2pc: "二件套属性",
      effect4pc: "四件套效果",
      activeSkillsLabel: "携带主动技能",
      passiveSkillLabel: "核心被动",
      tacticalNoteLabel: "实战注意事项",
      pvpTabDuel: "名士 3000+ 斗技阵容",
      pvpTabDraft: "百鬼弈梯度宝典",
      pvpTabDemon: "麻将棋九大羁绊阵容",
      trapTier: "挂机陷阱",
      scoreLabel: "抓位评分",
      orbUnit: "鬼火",
      passiveTag: "被动",
      skillUpgradesTitle: "技能升级效果",
      featuredBossTeams: "登场逢魔冲榜阵容",
      featuredGuildTeams: "登场阴阳寮首领阵容",
      featuredKirinTeams: "登场狩猎战麒麟阵容",
      featuredRaidTeams: "登场寮退治 / 阴界 / 道馆阵容",
      featuredRiftTeams: "登场狭间暗域阵容",
      featuredPvpTeams: "登场名士斗技阵容",
      preAwakeBtn: "觉醒前",
      postAwakeBtn: "觉醒后",
      ascendedBadge: "完全体形态（无需觉醒）",
      statsCompareTitle: "Lv.40 • 六星满级基础面板（觉醒前 vs 觉醒后）",
      statsSingleTitle: "Lv.40 • 六星满级基础面板",
      statColName: "基础属性",
      statColPre: "觉醒前",
      statColPost: "觉醒后",
      statColValue: "满级数值",
      statAtk: "攻击",
      statHp: "生命",
      statDef: "防御",
      statSpd: "速度",
      statCrit: "暴击",
      statCritDmg: "暴击伤害",
      statEffHit: "效果命中",
      statEffRes: "效果抵抗",
      awakeMatsLabel: "觉醒所需材料",
      skillsPanelTitle: "官方技能详情",
      awakeEnhancedBadge: "觉醒强化",
      awakeUnlockedBadge: "觉醒解锁",
      awakeLockedHint: "该技能在式神觉醒后解锁（切换至「觉醒后」即可查看完整效果）。",
      bondSectionTitle: "羁绊关系与实战搭配",
      bondLoadoutLabel: "推荐御魂与二/四/六号位主属性",
      bondBondlingLabel: "契灵（Bondling）最佳搭配",
      bondDemonLabel: "百鬼棋局羁绊特性",
      bondPartnersLabel: "角色羁绊与最佳协同队友",
      loadingSkills: "正在加载官方技能数据...",
      noSkillsData: "暂无详细技能数据。",
      coreUnitTag: "核心主C",
      goldCostUnit: "金币",
      builderKicker: "配速轴模拟器",
      builderTitle: "阵容搭配与出手顺序模拟",
      builderLoadPresetLabel: "从逢魔首领预设快速导入：",
      builderSelectPreset: "— 选择一套逢魔阵容导入 —",
      builderExportBtn: "复制完整阵容配置单",
      builderSlotPrefix: "位置",
      builderSpeedInput: "速度",
      builderOnmyojiName: "英杰 / 阴阳师",
      builderSize5Btn: "5人常规阵容",
      builderSize6Btn: "6人阵容（歌伎 / 麒麟协战）",
      speedTimelineTitle: "实战出手顺序时间轴（由快至慢）",
      cgSearchPlaceholder: "按式神名称或篇章搜索官方CG...",
      cgSynopsisLabel: "剧情背景与篇章梗概",
      cgDialogueLabel: "CG经典台词摘录",
      cgTranscriptLabel: "逐句同步台词轴（点击跳转播放）",
      cgNoSpeechHint: "纯音乐 / 战斗演出CG（无配音对白）",
      cgSubLiveBadge: "同步中文字幕",
      cgSubOnBtn: "字幕：开启",
      cgSubOffBtn: "字幕：关闭",
      cgFullscreenBtn: "全屏播放",
      cgDownloadSrtBtn: "下载 .SRT",
      cgFeaturedHeroesLabel: "登场相关式神",
      cgDirectMp4Btn: "打开原画视频",
      cgWatchYoutubeBtn: "在 YouTube 观看",
      cgPlaylistBtn: "YouTube 播放列表",
      cgSourceYoutubeBtn: "播放源：YouTube 高清",
      cgSourceDriveBtn: "播放源：译制高清源",
      cgSourceDirectBtn: "播放源：官方原画源",
      cgWatchDriveBtn: "打开原画视频",
      cgYoutubeBadge: "YouTube",
      cgDriveBadge: "高清字幕",
      cgWatchFromDossier: "观看带字幕剧情CG",
      shardBannerKicker: "阴阳寮 · 契约书碎片祈愿",
      shardBannerTitle: "式神碎片祈愿与交换大厅",
      shardBannerDesc: "还原游戏内阴阳寮祈愿体验：发布碎片祈愿进度（12/50、0/60），与个人碎片库自动双向匹配，一键导出高清换片海报分享至社群。",
      shardTabBoard: "全服祈愿换片大厅",
      shardTabVault: "我的碎片库与换片长图",
      shardPostBtn: "+ 发布祈愿换片",
      shardEditModalTitle: "发布式神契约书碎片祈愿与交换",
      shardAutoMatchBtn: "智能匹配我的碎片库",
      shardMatch2Way: "⇄ 双向完美匹配",
      shardMatchHave: "★ 拥有你祈愿的碎片",
      shardMatchWant: "◆ 需求你多余的碎片",
      shardMineTag: "我的发布",
      shardWishingLabel: "当前祈愿目标",
      shardOfferingLabel: "可交换碎片库存",
      shardNoOffersHint: "具体碎片可私聊商议",
      shardRemainPrefix: "还缺",
      shardPieceUnit: "片",
      shardCompleteTag: "已集齐",
      shardServerAll: "全部服务器",
      shardServerGlobal: "国际服 (Global)",
      shardServerAsia: "亚服 (Asia)",
      shardServerCn: "国服 (CN)",
      shardServerJp: "日服 (JP)",
      shardServerTwhk: "台港澳服",
      shardGuildAll: "全部跨寮规则",
      shardGuildMove: "我可跨寮（上门）",
      shardGuildStay: "需来我寮",
      shardGuildFlex: "跨寮可商议",
      shardGuildFriend3: "三花好友（不换寮）",
      shardRatioPrefix: "比例",
      shardRatioFlex: "比例可议",
      shardSearchPlaceholder: "按祈愿式神、可换碎片或阴阳师昵称搜索...",
      shardContactBtn: "联系换片",
      shardCopyIgnBtn: "复制昵称 / ID",
      shardShareBtn: "分享卡片",
      shardEditBtn: "编辑",
      shardDeleteBtn: "已齐 / 删除",
      shardPlusOneBtn: "+1 今日已祈愿",
      shardEmptyBoardTitle: "当前筛选条件下暂无祈愿换片帖",
      shardEmptyBoardDesc: "点击右上角「+ 发布祈愿换片」发布第一张阴阳寮祈愿卡，或前往「我的碎片库」生成高清换片海报！",
      shardVaultProfileTitle: "阴阳师名片与换片规则",
      shardIgnLabel: "游戏昵称与数字ID (*)",
      shardIgnPlaceholder: "例如：18xjuly #204918",
      shardGuildNameLabel: "所属阴阳寮名称",
      shardGuildNamePlaceholder: "例如：百鬼夜行",
      shardServerLabel: "所在服务器",
      shardGuildRuleLabel: "跨寮规则",
      shardRatioLabel: "交换比例",
      shardContactLabel: "社交联系链接（Facebook / 微信 / Discord）",
      shardContactPlaceholder: "https://www.facebook.com/...",
      shardNoteLabel: "换片备注（每日祈愿时间、优先碎片等）",
      shardNotePlaceholder: "例如：每晚固定准时给片，绝不漏天...",
      shardVaultWishesTitle: "正在祈愿的式神（最多 4 位）",
      shardAddWishBtn: "+ 添加祈愿式神",
      shardVaultOffersTitle: "多余可换碎片库（点击式神头像添加）",
      shardOffersSelectedLabel: "已选可换碎片（填写当前拥有片数）：",
      shardOffersEmptyHint: "当前可换碎片库为空 — 请点击上方式神头像创建属于您账号的专属碎片库。",
      shardClearOffersBtn: "清空已选碎片",
      shardPreviewKicker: "游戏内祈愿风格实时预览",
      shardPreviewTitle: "式神契约书碎片祈愿交换单",
      shardExportPngBtn: "下载高清换片海报 (.PNG)",
      shardCopyPostBtn: "复制社群换片文案",
      shardPublishVaultBtn: "一键同步发布至祈愿大厅",
      shardLoadFromVaultBtn: "从我的碎片库快速填入",
      shardSubmitPostBtn: "发布至祈愿大厅",
      shardSelectWantLabel: "选择祈愿目标式神 (*)",
      shardCurMaxLabel: "当前已有片数 / 召唤所需总片数",
      shardWishFromDossierBtn: "祈愿与交换该式神碎片",
      toastShardSaved: "已成功发布祈愿换片卡！",
      toastShardDeleted: "已移除该条祈愿帖。",
      toastShardIgnReq: "请先填写您的游戏昵称与ID！",
      toastShardOffersReq: "请先在碎片库中添加至少 1 种可交换碎片后再发布或发起换片！",
      toastNeedVaultBeforeTrade: "发起换片前请先设置您的个人碎片库（填写游戏昵称并添加至少 1 种可换碎片）！",
      vaultGateTitle: "第 1/2 步：换片前请先完善个人可换碎片库",
      vaultGateDesc: "为防止空号骚扰并向帖主展示您的可换库存，请在下方填写游戏昵称并点选至少 1 种多余碎片，随后点击继续即可无缝回到刚才的操作。",
      vaultGateResumeTradeBtn: "✓ 保存碎片库并继续发起换片",
      vaultGateResumePostBtn: "✓ 保存碎片库并继续发布祈愿",
      vaultGateCancelBtn: "稍后再说",
      tradeYourVaultHas: "★ 您的库存：",
      tradeYourVaultZero: "您的库存：0",
      tradeNoMatchingShardBtn: "缺少帖主祈愿碎片",
      tradeMissingWantedBanner: "您的个人碎片库中暂无帖主祈愿的目标碎片（您的库存：0），因此无法发起换片请求。若您游戏内拥有该碎片，请先前往个人碎片库添加。",
      tradeUpdateVaultBtn: "+ 前往更新我的碎片库",
      tradeSameHeroBlocked: "同式神不可互换",
      toastRequesterMissingShard: "您的个人碎片库中缺少帖主祈愿的目标碎片或数量不足！",
      toastOwnerAcceptRequesterEmpty: "申请人个人碎片库中该目标碎片数量不足，无法确认交易！",
      toastSameHeroSwap: "不能用同一种式神碎片进行互换！",
      tradeVaultAttachedNote: "✓ 将自动附带您的可换碎片库清单供帖主核对",
      shardModalVaultManagedNote: "✓ 可换碎片库存已在「个人碎片库」中独立管理，发起换片时将自动关联核对。",
      toastHeroInWishesConflict: "该式神已在您的祈愿目标中，不能同时加入多余可换碎片库！",
      tradeReqVaultSnapshotTitle: "申请人当前可换碎片库",
      toastPosterReady: "已导出高清换片海报 (.PNG)！",
      shardPosterHeader: "阴阳师式神契约书碎片祈愿与交换单",
      shardPosterFooter: "由阴阳师指南自动生成",
      authSignInBtn: "登录",
      authSignOutBtn: "退出",
      authModalKicker: "阴阳师账号实名认证",
      authModalTitle: "登录以发布祈愿及跨端同步碎片库",
      authModalDesc: "使用真实 Google 或 Facebook 账号一键登录，即可在大厅发布换片卡、防冒充防刷屏，并在手机与电脑间实时同步碎片库存。",
      authGoogleBtn: "使用 Google 账号继续",
      authFacebookBtn: "使用 Facebook 账号继续",
      authBenefit1: "手机与电脑多端实时云同步个人碎片库及每日 +1 祈愿进度。",
      authBenefit2: "祈愿卡展示 Google / Facebook 认证标识，杜绝恶意刷屏与冒充。",
      authBenefit3: "浏览换片大厅与导出高清换片海报 (.PNG) 无需登录即可免费使用。",
      authProviderPendingGoogle: "Google 登录正等待管理员在 Supabase Auth 后台启用 Client ID。",
      authProviderPendingFacebook: "Facebook 登录正等待管理员在 Supabase Auth 后台启用 App ID。",
      authCloudSyncedText: "已开启云端实时同步（绑定当前登录账号）",
      authCloudGuestText: "当前仅保存在本机浏览器 — 登录后可跨手机与电脑同步",
      authSyncLoginBtn: "登录同步",
      toastSignedOut: "已安全退出登录。",
      toastQuotaReached: "每个账号最多同时发布 6 张祈愿换片卡！",
      shardTabInbox: "换片请求通知",
      tradeTopbarBtn: "换片请求",
      shardStockLeftPrefix: "余",
      shardStockLockedPrefix: "已定",
      shardStockPendingPrefix: "求换",
      shardStockSoldOut: "已换完",
      tradeSendBtn: "⇄ 发起换片请求",
      tradeModalTitle: "发起式神碎片交换请求",
      tradeYouGiveLabel: "您可提供给帖主的碎片",
      tradeSelectTakeLabel: "选择您想换取的可用碎片 (*)",
      tradeFlexibleOption: "私聊商议碎片",
      tradeQtyLabel: "申请交换片数",
      tradeMsgLabel: "给帖主的留言",
      tradeMsgPlaceholder: "例如：每晚准时在线，今晚即可跨寮互换...",
      tradeSubmitBtn: "发送请求并即时通知帖主",
      tradeInboxIncomingTitle: "收到的换片申请",
      tradeInboxOutgoingTitle: "我发出的换片申请",
      tradeInboxEmptyIn: "目前暂无收到新的换片申请。",
      tradeInboxEmptyOut: "您尚未发出任何换片申请。",
      tradeGiveVerb: "向您提供：",
      tradeTakeVerb: "请求换取：",
      tradeYouGiveOutVerb: "您提供：",
      tradeStatusPending: "⏳ 等待回复",
      tradeStatusAccepted: "✓ 已确认锁定碎片",
      tradeStatusDeclined: "已婉拒",
      tradeStatusCancelled: "已取消",
      tradeAcceptBtn: "✓ 同意并扣减锁定库存",
      tradeDeclineBtn: "婉拒",
      tradeRestoreBtn: "取消交易并退回库存",
      tradeCancelReqBtn: "撤回申请",
      tradeEnablePushBtn: "开启浏览器桌面弹窗提醒",
      tradePushEnabledTag: "● 实时换片消息提醒已开启",
      toastTradeReqSent: "换片请求已发送，系统将实时提醒帖主！",
      toastTradeAccepted: "已确认交易！系统已自动将所得碎片累加至祈愿进度条并双向扣减库存。",
      toastTradeDeclined: "已婉拒该换片请求。",
      toastTradeRestored: "已取消交易，祈愿进度与双方碎片库存均已退回！",
      toastTradeInsufficient: "当前剩余可用碎片不足，无法重复锁定该请求！",
      shardAllWishesFullTag: "✓ 祈愿碎片已集满",
      toastWishAlreadyFull: "该式神祈愿目标碎片已集满，无需继续补片！",
      toastTradeActionError: "暂时无法处理该换片请求，请刷新页面后重试！",
      cgFavFilter: "★ 已收藏",
      cgFavAddBtn: "★ 收藏CG",
      cgFavSavedBtn: "★ 已收藏CG",
      cgViewsUnit: "次观看",
      toastCgFavSaved: "已将该CG收藏至您的个人剧场库！",
      toastCgFavRemoved: "已从个人剧场库移除该CG。",
      notifNewTradeToast: "您收到一条新的式神碎片交换申请！",
      notifAcceptedToast: "帖主已同意您的碎片交换申请！",
      toastCopied: "已复制到剪贴板！",
      toastSynced: "最新数据同步完成！",
      toastLoadedBuilder: "已导入阵容配速模拟器！",
      ariaTheme: "切换深色 / 浅色主题",
      ariaSync: "同步最新数据",
      ariaClose: "关闭",
      ariaMenu: "收起 / 展开导航侧栏",
      ariaNotice: "查看站点公告与联系管理员",
      welcomeKicker: "站点公告",
      welcomeTitle: "欢迎大家来到阴阳师指南！",
      welcomeIntro: "欢迎各位阴阳师大人造访本站！阴阳师指南致力于免费汇总逢魔七日首领阵容、全式神与联动图鉴、御魂契灵配置及斗技攻略，方便随时查阅。",
      welcomeContact: "如果您在使用过程中需要补充攻略资讯、提出建议或发现任何需要修复的错误，请通过下方 Facebook 链接直接联系管理员。茨木与酒吞在此拜谢各位支持！",
      welcomeBannerDesc: "欢迎来到阴阳师战术与阵容指南！如需补充游戏资讯或反馈页面错误修复，欢迎随时通过 Facebook 联系管理员。",
      welcomeFbBtn: "通过 Facebook 联系管理员",
      welcomeDetailBtn: "查看公告",
      welcomeEnterBtn: "开始探索",
      gpOrigHdBadge: "原画高清视频",
      gpSourceNativeBtn: "播放源：网页高清直放",
      gpSourceBiliBtn: "备用源：B站内嵌",
      gpSourceDriveBtn: "备用源：云端原画",
      gpQualityLabel: "清晰度：",
      gpLiveSubOnBtn: "悬浮字幕：开",
      gpLiveSubOffBtn: "悬浮字幕：关",
      gpSpeedPrefix: "倍速：",
      gpSynopsisKicker: "核心机制与防翻车要点",
      gpTranscriptKicker: "按秒实战操作与字幕（点击跳转）",
      gpFullscreenBtn: "全屏观看",
    },
  };

  const ROLE_KEYS = ["all", "dps", "orb", "sustain", "cc_speed"];
  const SOUL_CATS = ["all", "boss", "atk", "crit", "hp", "def", "hit", "res"];

  function createEmptyShardVault() {
    return {
      ign: "",
      guildName: "",
      server: "global",
      guildRule: "flexible",
      ratio: "1:1",
      contactUrl: "",
      note: "",
      wishes: [],
      offers: [],
    };
  }

  function isLegacyDemoOffer(o) {
    const hid = Number(o?.heroid);
    const cnt = Number(o?.count);
    return (
      (hid === 591 && cnt === 24) ||
      (hid === 554 && cnt === 18) ||
      (hid === 557 && cnt === 30) ||
      (hid === 389 && cnt === 15)
    );
  }

  function sanitizePersonalVault(raw) {
    const base = createEmptyShardVault();
    if (!raw || typeof raw !== "object") return base;
    const rawOffers = Array.isArray(raw.offers) ? raw.offers : [];
    const allFourLegacy =
      rawOffers.length >= 4 &&
      [591, 554, 557, 389].every((id) => rawOffers.some((x) => Number(x?.heroid) === id && isLegacyDemoOffer(x)));
    const cleanOffers = allFourLegacy ? rawOffers.filter((x) => !isLegacyDemoOffer(x)) : rawOffers;

    const rawWishes = Array.isArray(raw.wishes) ? raw.wishes : [];
    const isSingleLegacyWish =
      rawWishes.length === 1 && Number(rawWishes[0]?.heroid) === 596 && Number(rawWishes[0]?.curCount) === 12;
    const cleanWishes = isSingleLegacyWish ? [] : rawWishes;

    return {
      ign: String(raw.ign || ""),
      guildName: String(raw.guildName || ""),
      server: raw.server || "global",
      guildRule: raw.guildRule || "flexible",
      ratio: raw.ratio || "1:1",
      contactUrl: String(raw.contactUrl || ""),
      note: String(raw.note || ""),
      wishes: cleanWishes,
      offers: cleanOffers,
    };
  }

  try {
    // Purge legacy shared key that used to pre-seed demo shards across accounts
    localStorage.removeItem("onmyoji_shard_vault_v1");
  } catch {}

  const STATE = {
    hub: null,
    lang: localStorage.getItem("onmyoji_lang") || "vi",
    theme: localStorage.getItem("onmyoji_theme") || "dark",
    sidebarCollapsed: localStorage.getItem("onmyoji_sidebar_collapsed") === "1",
    videoCollapsed: false,
    videoWide: false,
    gpVideoSourceByBvid: {},
    gpActiveCueByBvid: {},
    gpPendingSeekByBvid: {},
    gpVideoQuality: localStorage.getItem("onmyoji_gp_quality") || "1080p",
    gpLiveSubOn: localStorage.getItem("onmyoji_gp_livesub") !== "0",
    gpPlaybackRate: 1,
    view: "overview",
    selectedBossKey: null,
    selectedBuffKeyByBoss: {},
    guildHubState: { activeUid: "kr__universal", groupFilter: "all", q: "", modeKeyByUid: {}, stageKeyByMode: {} },
    guildKirin: null,
    guildKirinState: { regionKey: "universal", kindFilter: "all", q: "", modeKeyByRegion: {}, stageKeyByMode: {} },
    bossDefense: null,
    guildRaids: null,
    guildRaidState: { regionKey: "tesso_defense", kindFilter: "all", q: "", modeKeyByRegion: {}, stageKeyByMode: {} },
    riftBosses: null,
    riftBossState: { regionKey: "universal", kindFilter: "all", q: "", modeKeyByRegion: {}, stageKeyByMode: {} },
    secretZones: null,
    secretZoneState: { zoneKey: "yoto", kindFilter: "all", q: "", modeKeyByZone: {}, stageKeyByMode: {} },
    heroFilter: { q: "", rarity: "all", role: "all", metaOnly: false },
    soulFilter: { subtab: "souls", cat: "all", q: "" },
    pvpFilter: { subtab: "duel", tier: "all", q: "" },
    activeDrawerHeroId: null,
    dossierAwakeMode: "post",
    cgFilter: { cat: "all", q: "", activeId: "cg_01" },
    mongoUser: null,
    cgViewedSession: {},
    cgPlayerSource: "youtube",
    cgSubEnabled: localStorage.getItem("onmyoji_cg_sub") !== "0",
    _activeVttUrl: null,
    shardFilter: {
      subtab: "board",
      rarity: "all",
      server: "all",
      guildRule: "all",
      autoMatch: false,
      q: "",
      vaultPickRarity: "SSR",
      vaultPickQ: "",
      wishPickHeroId: 596,
      focusPostId: "",
    },
    shardListings: [],
    shardLoadedOnce: false,
    tradeRequests: [],
    sbClient: null,
    _rtChannel: null,
    authUser: null,
    oauthExternalSettings: null,
    authNoticeMsg: "",
    _vaultSyncTimer: null,
    _pendingTradeResume: null,
    shardVault: createEmptyShardVault(),
    builderSlots: [
      { heroid: 596, soulId: 300019, spd: 192 },
      { heroid: 554, soulId: 300079, spd: 182 },
      { heroid: 557, soulId: 300089, spd: 155 },
      { heroid: 372, soulId: 300034, spd: 132 },
      { heroid: 597, soulId: 300048, spd: 124 },
    ],
    builderExtraSlot: { heroid: 251, soulId: 300048, spd: 131 },
    builderOnmyojiSpd: 142,
  };

  if (!["vi", "en", "zh"].includes(STATE.lang)) {
    STATE.lang = "vi";
  }

  function ui(key) {
    return (UI[STATE.lang] && UI[STATE.lang][key]) || UI.vi[key] || key;
  }

  function t(field) {
    if (!field) return "";
    if (typeof field === "string") return field;
    return field[STATE.lang] ?? field.vi ?? field.en ?? "";
  }

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function formatTierLabel(tierStr) {
    if (!tierStr) return "";
    if (tierStr === "T2_TRAP") return ui("trapTier");
    return tierStr;
  }

  function cleanTeamTitle(field) {
    return t(field).replace(/\s*[\(（]BV1[0-9A-Za-z]+[\)）]\s*$/i, "").trim();
  }

  function cleanScheduleText(obj) {
    const raw = t(obj);
    if (STATE.lang === "zh") {
      return raw.replace(/\bEST\b/g, "美东");
    }
    return raw;
  }

  function showToast(msg) {
    const el = document.getElementById("toast");
    if (!el) return;
    el.textContent = msg;
    el.hidden = false;
    clearTimeout(showToast._timer);
    showToast._timer = setTimeout(() => {
      el.hidden = true;
    }, 2400);
  }

  async function copyText(str) {
    try {
      await navigator.clipboard.writeText(str);
    } catch {
      const ta = document.createElement("textarea");
      ta.value = str;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
    }
    showToast(ui("toastCopied"));
  }

  function findHeroByCn(cnKey) {
    if (!STATE.hub || !cnKey) return null;
    return STATE.hub.shikigami.find((h) => h.name.zh === cnKey) || null;
  }

  function findHeroById(hid) {
    if (!STATE.hub) return null;
    return STATE.hub.shikigami.find((h) => Number(h.heroid) === Number(hid)) || null;
  }

  const HERO_ORIGIN_ALIASES = {
    389: "susanoo susano susano-o tu ta chi nam",
    556: "amaterasu omikami thien chieu",
    557: "izanami y ta na my",
    394: "tsukuyomi nguyet doc",
    609: "sakuya sakuyahime konohanasakuya tieu gia",
    597: "kuzunoha geye cat diep",
    600: "ichikami shijiami thi gia my",
    596: "kannazuki kamunazuki than vo nguyet",
    591: "yuki gozen yukigozen tuyet ngu tien",
    592: "taira no masakado masakado binh tuong mon",
    583: "himiko ti di ho",
    575: "fengyangjun fengyang fuuoukun phong duong quan",
    573: "longjue loongjue ryukaku long giac",
    577: "kijinyang guijinyang quy kim duong",
    567: "shentu ziye than do tu da",
    553: "wenren yixuan van nhan duc huyen",
    603: "bishamonten bishamon ty sa mon thien",
    608: "iwanagahime iwanaga thach truong co",
    601: "omoikane tu kim than",
    613: "keshiming ke shi ming khac the menh",
    569: "nekogawa miaochuan mieu xuyen",
    570: "magatsuhi magatsukami hoa tan than",
    612: "sp magatsuhi dreamweaver magatsuhi lung mong hoa tan than",
    559: "sp mio sanbi no kitsune tam vi ho",
    554: "sp enmusubi enmusubi no kami phuong nguyen duyen ket than",
    347: "enmusubi no kami duyen ket than",
    372: "sp kaguya kaguyahime inaba huy da co",
    280: "kaguya kaguyahime huy da co",
    383: "sp orochi yamata no orochi than doa bat ky dai xa",
    325: "yamata no orochi bat ky dai xa",
    341: "sp shuten shutendoji quy vuong tuu thon",
    219: "shuten shutendoji tuu thon dong tu",
    322: "sp ibaraki ibarakidoji luyen nguc ty moc",
    265: "ibaraki ibarakidoji ty moc dong tu",
    339: "sp tamamo tamamonomae tan thien ngoc tao tien",
    300: "tamamo tamamonomae ngoc tao tien",
    593: "ur yoto ur yotohime yoto hime yeu dao co",
    328: "sp yoto sp yotohime yoto hime xich anh yeu dao co",
    269: "yotohime yoto hime yeu dao co",
    611: "ur ootengu ur daitengu daitengu dai thien cau",
    315: "sp ootengu sp daitengu thieu vu dai thien cau",
    217: "ootengu daitengu tengu dai thien cau",
    602: "sp suzuhiko suzuhikohime linh ngan co",
    376: "suzuhiko suzuhikohime linh ngan co",
    586: "sp fukengaku van gian bat kien nhac",
    379: "fukengaku bat kien nhac",
    562: "sp senhime kinh tich thien co",
    356: "senhime thien co",
    568: "sp suzuka suzukagozen linh loc ngu tien",
    351: "suzuka suzukagozen linh loc ngu tien",
    584: "sp takiyasha takiyashahime lung da xoa co",
    338: "takiyasha takiyashahime lung da xoa co",
    579: "sp kinnara khanna la khan na la",
    353: "kinnara khan na la",
    393: "sp ungaikyo van ngoai kinh",
    344: "ungaikyo van ngoai kinh",
    396: "sp kidomaru quy dong hoan",
    345: "kidomaru quy dong hoan",
    390: "sp susabi than khai hoang",
    283: "susabi hoang",
    366: "sp menreiki dien linh khi",
    311: "menreiki dien linh khi",
    305: "kusuriuri medicine seller mai duoc lang",
    314: "sesshoumaru sesshomaru sat sinh hoan",
    576: "natsume takashi madara nyanko sensei",
    231: "momiji quy nu hong diep hong diep",
    209: "kappa ha dong",
    224: "ame onna ameonna vu nu",
    262: "ubume co hoach dieu",
    237: "yamausagi son tho",
    259: "shishio tieu loc nam",
    266: "aoandon thanh hanh dang thanh dang",
    247: "umibozu hai phuong chu ca tre",
    248: "arakawa lord arakawa hoang xuyen chi chu hoang xuyen",
    261: "kamaitachi liem duu",
  };

  function foldSearchText(raw) {
    return String(raw || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/đ/g, "d")
      .replace(/[-_·•/.,()[\]&]+/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  }

  function getHeroSearchHaystack(hero) {
    if (!hero) return "";
    if (hero._searchHaystack) return hero._searchHaystack;
    const vi = hero.name?.vi || "";
    const en = hero.name?.en || "";
    const zh = hero.name?.zh || "";
    const fVi = foldSearchText(vi);
    const fEn = foldSearchText(en);
    const compactEn = fEn.replace(/\s+/g, "");
    const compactVi = fVi.replace(/\s+/g, "");
    const extra = foldSearchText(HERO_ORIGIN_ALIASES[hero.heroid] || "");
    const rarity = String(hero.rarity || "").toLowerCase();
    const collab = hero.is_collab ? "collab lien dong 联动" : "";
    hero._searchHaystack = `${rarity} ${vi.toLowerCase()} ${en.toLowerCase()} ${zh.toLowerCase()} ${fVi} ${fEn} ${compactEn} ${compactVi} ${extra} ${collab}`;
    return hero._searchHaystack;
  }

  function matchesHeroQuery(hero, rawQuery) {
    if (!hero) return false;
    const qFold = foldSearchText(rawQuery);
    const qRaw = String(rawQuery || "").trim().toLowerCase();
    if (!qFold && !qRaw) return true;
    const hay = getHeroSearchHaystack(hero);
    if (qRaw && hay.includes(qRaw)) return true;
    if (!qFold) return false;
    const tokens = qFold.split(" ").filter(Boolean);
    return tokens.every((tk) => hay.includes(tk));
  }

  function matchesI18nQuery(i18nObj, rawQuery, extraRaw = "") {
    const qFold = foldSearchText(rawQuery);
    const qRaw = String(rawQuery || "").trim().toLowerCase();
    if (!qFold && !qRaw) return true;
    const vi = (i18nObj && i18nObj.vi) || "";
    const en = (i18nObj && i18nObj.en) || "";
    const zh = (i18nObj && i18nObj.zh) || "";
    const hay = `${vi.toLowerCase()} ${en.toLowerCase()} ${zh.toLowerCase()} ${foldSearchText(vi)} ${foldSearchText(en)} ${foldSearchText(extraRaw)} ${String(extraRaw || "").toLowerCase()}`;
    if (qRaw && hay.includes(qRaw)) return true;
    if (!qFold) return false;
    return qFold.split(" ").filter(Boolean).every((tk) => hay.includes(tk));
  }

  function getActiveTeamForBoss(boss) {
    if (!boss) return { buff: null, team: null };
    if (!boss.is_ultra) {
      return { buff: null, team: (boss.normal_teams && boss.normal_teams[0]) || null };
    }
    const wantedBuffKey =
      STATE.selectedBuffKeyByBoss[boss.boss_key] ||
      boss.this_week_buff_key ||
      (boss.buff_steps[0] && boss.buff_steps[0].buff_key);
    const buff = boss.buff_steps.find((b) => b.buff_key === wantedBuffKey) || boss.buff_steps[0];
    return { buff, team: (buff && buff.teams && buff.teams[0]) || null };
  }

  /* ========================================================================
     Theme & Shell Chrome Rendering
     ======================================================================== */

  function applySidebarState() {
    const shell = document.querySelector(".app-shell");
    const btn = document.getElementById("btnToggleSidebar");
    if (shell) {
      shell.classList.toggle("sidebar-collapsed", Boolean(STATE.sidebarCollapsed));
    }
    if (btn) {
      btn.classList.toggle("is-collapsed", Boolean(STATE.sidebarCollapsed));
    }
  }

  function applyTheme() {
    document.documentElement.setAttribute("data-theme", STATE.theme);
    const sun = document.getElementById("iconSun");
    const moon = document.getElementById("iconMoon");
    if (sun && moon) {
      sun.hidden = STATE.theme === "light";
      moon.hidden = STATE.theme === "dark";
    }
  }

  function setLanguage(lang) {
    if (!["vi", "en", "zh"].includes(lang)) return;
    STATE.lang = lang;
    localStorage.setItem("onmyoji_lang", lang);
    document.documentElement.lang = lang;
    renderChrome();
    renderViewport();
    if (STATE.activeDrawerHeroId) {
      const hero = findHeroById(STATE.activeDrawerHeroId);
      if (hero) renderDrawerContent(hero);
    }
  }

  function setView(viewName) {
    STATE.view = viewName;
    document.getElementById("sidebar")?.classList.remove("open");
    const bd = document.getElementById("sidebarBackdrop");
    if (bd) bd.hidden = true;
    document.body.style.overflow = "";
    document.querySelector(".topbar")?.classList.remove("mobile-search-open");
    document.getElementById("btnMobileSearchToggle")?.classList.remove("active");
    renderChrome();
    renderViewport();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function renderChrome() {
    document.title = ui("pageTitle");
    document.documentElement.lang = STATE.lang;

    document.getElementById("brandTitle").textContent = ui("brandTitle");
    document.getElementById("brandSubtitle").textContent = ui("brandSubtitle");
    const navGrpEl = document.getElementById("navGroupMain");
    if (navGrpEl) navGrpEl.textContent = ui("navGroup");
    document.getElementById("lblLocalClock").textContent = ui("localClock");
    document.getElementById("lblServerClock").textContent = ui("serverClock");
    document.getElementById("globalSearchInput").placeholder = ui("searchPlaceholder");
    document.getElementById("drawerHeaderLabel").textContent = ui("drawerHeader");
    document.getElementById("btnThemeToggle")?.setAttribute("aria-label", ui("ariaTheme"));
    document.getElementById("btnThemeToggle")?.setAttribute("title", ui("ariaTheme"));
    document.getElementById("btnSyncData")?.setAttribute("aria-label", ui("ariaSync"));
    document.getElementById("btnSyncData")?.setAttribute("title", ui("ariaSync"));
    document.getElementById("btnCloseDrawer")?.setAttribute("aria-label", ui("ariaClose"));
    document.getElementById("btnCloseWelcome")?.setAttribute("aria-label", ui("ariaClose"));
    document.getElementById("btnOpenWelcome")?.setAttribute("aria-label", ui("ariaNotice"));
    document.getElementById("btnOpenWelcome")?.setAttribute("title", ui("ariaNotice"));
    document.getElementById("btnToggleSidebar")?.setAttribute("aria-label", ui("ariaMenu"));
    document.getElementById("btnToggleSidebar")?.setAttribute("title", ui("ariaMenu"));

    const wKicker = document.getElementById("welcomeModalKicker");
    const wTitle = document.getElementById("welcomeModalTitle");
    const wIntro = document.getElementById("welcomeModalIntro");
    const wContact = document.getElementById("welcomeModalContact");
    const wFbText = document.getElementById("welcomeFbBtnText");
    const wEnter = document.getElementById("btnConfirmWelcome");
    const wFbLink = document.getElementById("welcomeFbLink");
    if (wKicker) wKicker.textContent = ui("welcomeKicker");
    if (wTitle) wTitle.textContent = ui("welcomeTitle");
    if (wIntro) wIntro.textContent = ui("welcomeIntro");
    if (wContact) wContact.textContent = ui("welcomeContact");
    if (wFbText) wFbText.textContent = ui("welcomeFbBtn");
    if (wEnter) wEnter.textContent = ui("welcomeEnterBtn");
    if (wFbLink) wFbLink.href = ADMIN_FB_URL;

    document.querySelectorAll(".lang-btn").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.lang === STATE.lang);
    });

    const navDefs = [
      { id: "overview", label: ui("navOverview"), icon: ICONS.overview },
      { id: "encounter", label: ui("navEncounter"), icon: ICONS.encounter },
      { id: "guild", label: ui("navGuild"), icon: ICONS.guild },
      { id: "secretzone", label: ui("navSecretZone"), icon: ICONS.secretzone },
      { id: "uber", label: ui("navUber"), icon: ICONS.uber, badge: ui("uberNavBadge") },
      { id: "shikigami", label: ui("navShikigami"), icon: ICONS.shikigami },
      { id: "souls", label: ui("navSouls"), icon: ICONS.souls },
      { id: "pvp", label: ui("navPvp"), icon: ICONS.pvp },
      { id: "builder", label: ui("navBuilder"), icon: ICONS.builder },
      { id: "shards", label: ui("navShards"), icon: ICONS.shards },
      { id: "cg", label: ui("navCg"), icon: ICONS.cg },
    ];

    const currentDef = navDefs.find((n) => n.id === STATE.view) || navDefs[0];
    document.getElementById("topbarTitle").textContent = currentDef.label;

    const navEl = document.getElementById("mainNav");
    navEl.innerHTML = navDefs
      .map(
        (n) => `
        <button type="button" class="nav-item ${STATE.view === n.id ? "active" : ""}" data-nav="${n.id}">
          <span class="nav-item-left">${n.icon}<span>${esc(n.label)}</span></span>
          ${n.badge ? `<span class="nav-soon-badge">${esc(n.badge)}</span>` : ""}
        </button>`
      )
      .join("");

    navEl.querySelectorAll("[data-nav]").forEach((btn) => {
      btn.addEventListener("click", () => setView(btn.dataset.nav));
    });

    const mobNavEl = document.getElementById("mobileBottomNav");
    if (mobNavEl) {
      const unreadTrade = getUnreadTradeCount();
      const mobDefs = [
        { id: "overview", label: ui("mobOverview"), icon: ICONS.overview },
        { id: "encounter", label: ui("mobEncounter"), icon: ICONS.encounter },
        { id: "shikigami", label: ui("mobShikigami"), icon: ICONS.shikigami },
        { id: "shards", label: ui("mobShards"), icon: ICONS.shards, badgeCount: unreadTrade },
        { id: "pvp", label: ui("mobPvp"), icon: ICONS.pvp },
      ];
      mobNavEl.innerHTML = mobDefs
        .map(
          (m) => `
          <button type="button" class="mob-nav-btn ${STATE.view === m.id ? "active" : ""}" data-mob-nav="${m.id}">
            <span class="mob-nav-icon-wrap">
              ${m.icon}
              ${m.badgeCount > 0 ? `<span class="mob-nav-badge">${m.badgeCount}</span>` : ""}
            </span>
            <span>${esc(m.label)}</span>
          </button>`
        )
        .join("");
      mobNavEl.querySelectorAll("[data-mob-nav]").forEach((btn) => {
        btn.addEventListener("click", () => setView(btn.dataset.mobNav));
      });
    }

    renderAuthHeader();
    renderTelemetry();
  }

  function renderTelemetry() {
    const now = new Date();
    const fmt = (offsetHours) => {
      const d = new Date(now.getTime() + offsetHours * 3600 * 1000);
      const hh = String(d.getUTCHours()).padStart(2, "0");
      const mm = String(d.getUTCMinutes()).padStart(2, "0");
      const ss = String(d.getUTCSeconds()).padStart(2, "0");
      return `${hh}:${mm}:${ss}`;
    };
    const elVn = document.getElementById("valLocalClock");
    const elEst = document.getElementById("valServerClock");
    if (elVn) elVn.textContent = fmt(7);
    if (elEst) elEst.textContent = fmt(-5);
  }

  /* ========================================================================
     Soul Medallions Helper (Pure Single-Language + Broken Monogram)
     ======================================================================== */

  function renderSoulMedallionsHtml(fourIcons, twoIcons) {
    const renderIcon = (u) => {
      if (!u || u === "BROKEN") {
        return `<span class="soul-broken-badge">${esc(ui("brokenShort"))}</span>`;
      }
      return `<img class="soul-medallion" src="${esc(u)}" alt="" loading="lazy" />`;
    };
    const leftHtml = (fourIcons || ["BROKEN"]).map(renderIcon).join("");
    const rightHtml = (twoIcons || []).length
      ? `<span class="soul-plus-sep">+</span>${twoIcons.map(renderIcon).join("")}`
      : "";
    return `<div class="soul-medallions-row">${leftHtml}${rightHtml}</div>`;
  }

  /* ========================================================================
     View 1: Overview (Editorial Command Center)
     ======================================================================== */

  function renderOverview(container) {
    const hub = STATE.hub;
    const todayBoss =
      hub.encounter_bosses.find((b) => b.is_today) || hub.encounter_bosses[0];
    const { buff, team } = getActiveTeamForBoss(todayBoss);
    const ls = hub.live_status || {};

    const rosterHtml = team
      ? team.members
          .map((m) => {
            const hero = findHeroByCn(m.cn_key);
            const firstSoul = (m.four_icons && m.four_icons[0] !== "BROKEN" && m.four_icons[0]) || "";
            return `
            <div class="mini-unit" data-open-cn="${esc(m.cn_key)}">
              <div class="mini-unit-avatar-wrap">
                <img class="mini-unit-avatar" src="${esc(hero ? hero.avatar_url : m.avatar_url)}" alt="${esc(t(m.name))}" loading="lazy" />
                ${firstSoul ? `<img class="mini-unit-soul" src="${esc(firstSoul)}" alt="" loading="lazy" />` : ""}
              </div>
              <span class="mini-unit-name">${esc(t(m.name))}</span>
            </div>`;
          })
          .join("")
      : "";

    const schedules = [
      { title: ui("modeEncounter"), open: ls.encounter_open, text: cleanScheduleText(hub.schedules.encounter), jumpView: "encounter" },
      { title: ui("modeKirin"), open: ls.kirin_open, text: cleanScheduleText(getKirinScheduleObj()), jumpView: "guild", jumpGuildGroup: "kirin" },
      { title: ui("modeRift"), open: ls.rift_open, text: cleanScheduleText(getRiftScheduleObj()), jumpView: "guild", jumpGuildGroup: "rift" },
      { title: ui("modeDuel"), open: ls.duel_open, text: cleanScheduleText(hub.schedules.duel), jumpView: "pvp", jumpPvpSub: "duel" },
      { title: ui("modeDraft"), open: ls.draft_open, text: cleanScheduleText(hub.schedules.draft), jumpView: "pvp", jumpPvpSub: "draft" },
      { title: ui("modeDemon"), open: ls.demon_duel_open, text: cleanScheduleText(hub.schedules.demon), jumpView: "pvp", jumpPvpSub: "demon" },
    ];

    const topHeroes = hub.shikigami.filter((h) => h.is_meta_2026).slice(0, 12);

    container.innerHTML = `
      <section class="welcome-banner">
        <img class="welcome-banner-mascot is-left" src="/assets/mascots/ibaraki_bow.png" alt="Tỳ Mộc Đồng Tử" />
        <div class="welcome-banner-content">
          <div class="welcome-banner-top">
            <span class="tag tag-gold">${esc(ui("welcomeKicker"))}</span>
            <h2 class="welcome-banner-title">${esc(ui("welcomeTitle"))}</h2>
          </div>
          <p class="welcome-banner-desc">${esc(ui("welcomeBannerDesc"))}</p>
          <div class="welcome-banner-actions">
            <a class="btn btn-fb" href="${esc(ADMIN_FB_URL)}" target="_blank" rel="noopener noreferrer">
              ${ICONS.facebook}
              <span>${esc(ui("welcomeFbBtn"))}</span>
            </a>
            <button type="button" class="btn" id="btnBannerOpenWelcome">
              <span>${esc(ui("welcomeDetailBtn"))}</span>
            </button>
          </div>
        </div>
        <img class="welcome-banner-mascot is-right" src="/assets/mascots/shuten_bow.png" alt="Tửu Thôn Đồng Tử" />
      </section>

      <section class="spotlight-card">
        <div>
          <div class="section-kicker">${esc(ui("todaySpotlightKicker"))} • ${esc(t(todayBoss.day_full))}</div>
          <div class="spotlight-boss-head">
            <img class="spotlight-boss-icon" src="${esc(todayBoss.boss_icon_url)}" alt="${esc(t(todayBoss.name))}" />
            <div>
              <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
                <span class="tag ${todayBoss.is_ultra ? "tag-vermilion" : ""}">${esc(todayBoss.is_ultra ? ui("ultraTag") : ui("normalTag"))}</span>
                ${buff ? `<span class="tag tag-gold">${esc(ui("thisWeekTag"))}: ${esc(t(buff.name))}</span>` : ""}
                ${team ? `<span class="tag tag-jade">${esc(t(team.score_badge))}</span>` : ""}
              </div>
              <h2 class="spotlight-title">${esc(t(todayBoss.name))}</h2>
            </div>
          </div>
          <p class="spotlight-mech">${esc(buff ? t(buff.mechanic) : team ? cleanTeamTitle(team.title) : "")}</p>
          <div class="spotlight-actions">
            <button type="button" class="btn btn-primary" id="btnJumpTodayBoss">
              <span>${esc(ui("openFormationBtn"))}</span>
              ${ICONS.arrowRight}
            </button>
            ${
              team && team.lineup_code
                ? `<button type="button" class="btn" data-copy="${esc(team.lineup_code)}">${ICONS.copy}<span>${esc(ui("copyCodeBtn"))}</span></button>`
                : ""
            }
            ${
              team && (team.orig_bilibili_url || team.bvid || team.video_url)
                ? `<a class="btn" href="${esc(
                    team.orig_bilibili_url || (team.bvid ? `https://www.bilibili.com/video/${team.bvid}` : team.video_url)
                  )}" target="_blank" rel="noopener noreferrer">${ICONS.external}<span>${esc(ui("watchVideoBtn"))}</span></a>`
                : ""
            }
          </div>
        </div>

        <div class="spotlight-preview">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;">
            <span style="font-size:12px;font-weight:700;color:var(--accent-gold);">${esc(team ? cleanTeamTitle(team.title) : "")}</span>
          </div>
          <div class="spotlight-roster" style="--slot-count: ${team ? team.members.length : 5};">${rosterHtml}</div>
          ${
            team
              ? `<div style="font-size:11.5px;color:var(--text-muted);border-top:1px solid var(--border-subtle);padding-top:9px;">${esc(t(team.speed_axis))}</div>`
              : ""
          }
        </div>
      </section>

      <div class="section-header">
        <div>
          <div class="section-kicker">${esc(ui("scheduleKicker"))}</div>
          <h2 class="section-title">${esc(ui("scheduleTitle"))}</h2>
        </div>
      </div>

      <section class="schedule-grid">
        ${schedules
          .map(
            (s, sIdx) => `
          <article class="schedule-card" style="cursor:pointer;" data-sched-idx="${sIdx}">
            <span class="schedule-card-title">${esc(s.title)}</span>
            <div class="schedule-card-time">${esc(s.text)}</div>
          </article>`
          )
          .join("")}
      </section>

      <div class="section-header">
        <div>
          <div class="section-kicker">${esc(ui("metaShowcaseKicker"))}</div>
          <h2 class="section-title">${esc(ui("metaShowcaseTitle"))}</h2>
        </div>
        <button type="button" class="btn" id="btnBrowseAllHeroes">
          <span>${esc(ui("viewAllShikigami"))}</span>
          ${ICONS.arrowRight}
        </button>
      </div>

      <section class="hero-grid">
        ${topHeroes.map(renderHeroCardHtml).join("")}
      </section>
    `;

    container.querySelector("#btnJumpTodayBoss")?.addEventListener("click", () => {
      STATE.selectedBossKey = todayBoss.boss_key;
      setView("encounter");
    });

    container.querySelector("#btnBrowseAllHeroes")?.addEventListener("click", () => {
      setView("shikigami");
    });

    container.querySelector("#btnBannerOpenWelcome")?.addEventListener("click", () => {
      openWelcomeModal();
    });

    container.querySelectorAll("[data-sched-idx]").forEach((card) => {
      card.addEventListener("click", () => {
        const s = schedules[Number(card.dataset.schedIdx)];
        if (!s || !s.jumpView) return;
        if (s.jumpView === "guild" && s.jumpGuildGroup) {
          STATE.guildHubState.groupFilter = s.jumpGuildGroup;
          STATE.guildHubState.q = "";
          const firstInGroup = getAllGuildBossEntries().find((e) => e.guildGroup === s.jumpGuildGroup);
          if (firstInGroup) STATE.guildHubState.activeUid = firstInGroup.uid;
        } else if (s.jumpView === "pvp" && s.jumpPvpSub) {
          STATE.pvpFilter.subtab = s.jumpPvpSub;
        }
        setView(s.jumpView);
      });
    });

    bindCommonCardActions(container);
  }

  /* ========================================================================
     View 2: 7-Day Encounter Bosses & Native Visual Formation Board
     ======================================================================== */

  function formatGpMmSs(sec) {
    const total = Math.max(0, Math.floor(Number(sec) || 0));
    const mm = String(Math.floor(total / 60)).padStart(2, "0");
    const ss = String(total % 60).padStart(2, "0");
    return `${mm}:${ss}`;
  }

  function renderGameplayVideoTheaterHtml(team) {
    const subs = Array.isArray(team?.video_subtitles) ? team.video_subtitles : [];
    const bvid = team?.bvid || "";
    const hasTeamDrive = Boolean(team?.drive_id || team?.drive_preview_url);
    const primaryVideoUrl =
      team?.orig_bilibili_url ||
      (bvid ? `https://www.bilibili.com/video/${bvid}` : "") ||
      (team?.video_url && !team.video_url.includes("drive.google.com") ? team.video_url : "");
    if (!primaryVideoUrl) return "";

    const authorDisplay = team?.author_i18n ? t(team.author_i18n) : team?.author || "";

    // Two-Column Untouched HD Video + Side-by-Side Timestamped Action/Subtitle Theater
    if (subs.length > 0 && bvid) {
      const streams =
        team?.video_streams && (team.video_streams["1080p"] || team.video_streams["720p"])
          ? team.video_streams
          : null;
      const defaultMode = streams ? "native" : "bili";
      const srcMode = STATE.gpVideoSourceByBvid[bvid] || defaultMode;
      const useNative = Boolean(streams && srcMode === "native");
      const useDrive = !useNative && srcMode === "drive" && hasTeamDrive;
      const has1080 = Boolean(streams && streams["1080p"]);
      const has720 = Boolean(streams && streams["720p"]);
      const activeQuality =
        STATE.gpVideoQuality === "720p" && has720 ? "720p" : has1080 ? "1080p" : "720p";
      const activeStreamUrl = useNative ? streams[activeQuality] || streams["1080p"] || streams["720p"] : "";

      const activeIdx = Number.isInteger(STATE.gpActiveCueByBvid[bvid]) ? STATE.gpActiveCueByBvid[bvid] : -1;
      const seekSec = activeIdx >= 0 && subs[activeIdx] ? Math.max(0, Math.floor(Number(subs[activeIdx].start) || 0)) : 0;
      const biliEmbedUrl = `https://player.bilibili.com/player.html?isOutside=true&bvid=${encodeURIComponent(
        bvid
      )}&p=1&high_quality=1&danmaku=0&autoplay=${seekSec > 0 ? 1 : 0}${seekSec > 0 ? `&t=${seekSec}` : ""}`;
      const driveEmbedUrl = hasTeamDrive
        ? team.drive_preview_url || `https://drive.google.com/file/d/${encodeURIComponent(team.drive_id)}/preview`
        : "";
      const finalEmbedUrl = useDrive ? driveEmbedUrl : biliEmbedUrl;
      const synopsisText = team.video_synopsis ? t(team.video_synopsis) : "";
      const sourceBtnLabel = useNative
        ? ui("gpSourceNativeBtn")
        : useDrive
          ? ui("gpSourceDriveBtn")
          : ui("gpSourceBiliBtn");
      const posterAttr = team?.cover_url ? ` poster="${esc(team.cover_url)}"` : "";

      if (STATE.videoCollapsed) {
        return `
          <div class="gp-theater-card is-collapsed">
            <div class="gp-controls-row">
              <div class="video-credit-meta">
                <span class="tag tag-jade">${esc(ui("gpOrigHdBadge"))}</span>
                ${
                  authorDisplay
                    ? `<span class="video-meta-item">${ICONS.author}<span class="video-meta-label">${esc(
                        ui("authorLabel")
                      )}</span><span class="video-meta-author">${esc(authorDisplay)}</span></span>`
                    : ""
                }
                <span class="video-meta-item">
                  ${ICONS.video}
                  <span class="video-meta-label">${esc(ui("videoLinkLabel"))}</span>
                  <a class="video-direct-link" href="${esc(primaryVideoUrl)}" target="_blank" rel="noopener noreferrer">${esc(
          primaryVideoUrl
        )}</a>
                </span>
              </div>
              <div class="video-stage-controls">
                <button type="button" class="btn btn-xs" id="btnToggleVideoCollapse"><span>${esc(ui("showVideoBtn"))}</span></button>
                <a class="btn btn-xs btn-primary" href="${esc(primaryVideoUrl)}" target="_blank" rel="noopener noreferrer">${
          ICONS.external
        }<span>${esc(ui("watchVideoBtn"))}</span></a>
              </div>
            </div>
          </div>`;
      }

      return `
        <div class="gp-theater-card" data-gp-bvid="${esc(bvid)}">
          <div class="gp-theater-left">
            <div id="gpVideoStageWrap" class="gp-video-stage">
              ${
                useNative
                  ? `<video
                       id="gpNativeVideo"
                       class="cg-native-video"
                       controls
                       playsinline
                       preload="metadata"${posterAttr}
                       src="${esc(activeStreamUrl)}"
                     ></video>
                     <div id="gpQualityHudBadge" class="gp-quality-hud-badge">${esc(
                       activeQuality === "1080p" ? "1080p HD" : "720p HD"
                     )}</div>
                     <div id="gpLiveSubOverlay" class="cg-live-sub-overlay"></div>`
                  : `<iframe
                       id="gpActiveIframe"
                       class="bili-embed-frame"
                       src="${esc(finalEmbedUrl)}"
                       scrolling="no"
                       frameborder="0"
                       allow="autoplay; fullscreen; encrypted-media; picture-in-picture"
                       allowfullscreen="true"
                     ></iframe>`
              }
            </div>
            <div class="gp-controls-bar">
              <div class="gp-controls-row">
                <div class="video-credit-meta" style="flex-wrap:wrap;">
                  <span class="tag tag-jade">${esc(ui("gpOrigHdBadge"))}</span>
                  ${
                    useNative && (has1080 || has720)
                      ? `<div class="gp-quality-segmented" role="group" aria-label="${esc(ui("gpQualityLabel"))}">
                           ${
                             has1080
                               ? `<button type="button" class="gp-q-btn ${
                                   activeQuality === "1080p" ? "is-active" : ""
                                 }" data-gp-quality="1080p">1080p HD</button>`
                               : ""
                           }
                           ${
                             has720
                               ? `<button type="button" class="gp-q-btn ${
                                   activeQuality === "720p" ? "is-active" : ""
                                 }" data-gp-quality="720p">720p</button>`
                               : ""
                           }
                         </div>`
                      : ""
                  }
                  ${
                    authorDisplay
                      ? `<span class="video-meta-item">${ICONS.author}<span class="video-meta-label">${esc(
                          ui("authorLabel")
                        )}</span><span class="video-meta-author">${esc(authorDisplay)}</span></span>`
                      : ""
                  }
                </div>
                <div class="video-stage-controls" style="flex-wrap:wrap;">
                  ${
                    useNative
                      ? `<button type="button" class="btn btn-xs ${
                          STATE.gpLiveSubOn ? "btn-primary" : ""
                        }" id="btnToggleGpLiveSub">
                           <span>${esc(STATE.gpLiveSubOn ? ui("gpLiveSubOnBtn") : ui("gpLiveSubOffBtn"))}</span>
                         </button>
                         <button type="button" class="btn btn-xs" id="btnCycleGpSpeed">
                           <span>${esc(ui("gpSpeedPrefix"))} ${esc(String(STATE.gpPlaybackRate || 1))}x</span>
                         </button>`
                      : ""
                  }
                  ${
                    streams || hasTeamDrive
                      ? `<button type="button" class="btn btn-xs ${useNative ? "btn-primary" : ""}" id="btnToggleGpSource">
                           ${ICONS.video}
                           <span>${esc(sourceBtnLabel)}</span>
                         </button>`
                      : ""
                  }
                  <button type="button" class="btn btn-xs" data-copy="${esc(primaryVideoUrl)}">${ICONS.copy}<span>${esc(
        ui("copyLinkBtn")
      )}</span></button>
                  <button type="button" class="btn btn-xs" id="btnGpFullscreen">${ICONS.expand}<span>${esc(
        ui("gpFullscreenBtn")
      )}</span></button>
                  <button type="button" class="btn btn-xs" id="btnToggleVideoCollapse"><span>${esc(ui("hideVideoBtn"))}</span></button>
                  <a class="btn btn-xs btn-primary" href="${esc(primaryVideoUrl)}" target="_blank" rel="noopener noreferrer">${
        ICONS.external
      }<span>${esc(ui("watchVideoBtn"))}</span></a>
                </div>
              </div>
              <div class="video-meta-item">
                ${ICONS.video}
                <span class="video-meta-label">${esc(ui("videoLinkLabel"))}</span>
                <a class="video-direct-link" href="${esc(primaryVideoUrl)}" target="_blank" rel="noopener noreferrer">${esc(
        primaryVideoUrl
      )}</a>
              </div>
            </div>
          </div>

          <div class="gp-theater-right">
            ${
              synopsisText
                ? `<div>
                     <div class="section-kicker" style="margin-bottom:6px;">${esc(ui("gpSynopsisKicker"))}</div>
                     <div class="cg-synopsis-box">${esc(synopsisText)}</div>
                   </div>`
                : ""
            }
            <div>
              <div class="section-kicker" style="margin-bottom:6px;">${esc(ui("gpTranscriptKicker"))}</div>
              <div id="gpTranscriptBox" class="gp-transcript-box">
                ${subs
                  .map((seg, idx) => {
                    const lineTxt = seg[STATE.lang] || seg.vi || seg.en || "";
                    const tagTxt = seg.tag ? t(seg.tag) : "";
                    return `
                      <button type="button" class="cg-sub-line ${idx === activeIdx ? "is-active" : ""}" data-gp-sub-idx="${idx}" data-gp-sub-start="${
                      Number(seg.start) || 0
                    }">
                        <span class="cg-sub-time mono">${esc(formatGpMmSs(seg.start))}</span>
                        <span class="cg-sub-text">${
                          tagTxt ? `<span class="gp-sub-tag">${esc(tagTxt)}</span>` : ""
                        }${esc(lineTxt)}</span>
                      </button>`;
                  })
                  .join("")}
              </div>
            </div>
          </div>
        </div>`;
    }

    // Legacy single-column fallback for videos without curated side-by-side subtitles yet
    const embedUrl = hasTeamDrive
      ? team.drive_preview_url || `https://drive.google.com/file/d/${encodeURIComponent(team.drive_id)}/preview`
      : bvid
        ? `https://player.bilibili.com/player.html?isOutside=true&bvid=${encodeURIComponent(
            bvid
          )}&p=1&high_quality=1&danmaku=0&autoplay=0`
        : "";

    return `
      <div class="video-showcase-top ${STATE.videoCollapsed ? "is-collapsed" : ""}">
        <div class="video-credit-strip">
          <div class="video-credit-meta">
            ${hasTeamDrive ? `<span class="tag tag-jade">${esc(ui("driveVietsubBadge"))}</span>` : ""}
            ${
              authorDisplay
                ? `<span class="video-meta-item">${ICONS.author}<span class="video-meta-label">${esc(
                    ui("authorLabel")
                  )}</span><span class="video-meta-author">${esc(authorDisplay)}</span></span>`
                : ""
            }
            <span class="video-meta-item">
              ${ICONS.video}
              <span class="video-meta-label">${esc(ui("videoLinkLabel"))}</span>
              <a class="video-direct-link" href="${esc(primaryVideoUrl)}" target="_blank" rel="noopener noreferrer">${esc(
      primaryVideoUrl
    )}</a>
            </span>
          </div>
          <div class="video-stage-controls">
            <button type="button" class="btn btn-xs" data-copy="${esc(primaryVideoUrl)}">${ICONS.copy}<span>${esc(
      ui("copyLinkBtn")
    )}</span></button>
            ${
              !STATE.videoCollapsed
                ? `<button type="button" class="btn btn-xs" id="btnToggleVideoWide">${ICONS.expand}<span>${esc(
                    STATE.videoWide ? ui("normalVideoBtn") : ui("wideVideoBtn")
                  )}</span></button>`
                : ""
            }
            <button type="button" class="btn btn-xs" id="btnToggleVideoCollapse"><span>${esc(
              STATE.videoCollapsed ? ui("showVideoBtn") : ui("hideVideoBtn")
            )}</span></button>
            <a class="btn btn-xs btn-primary" href="${esc(primaryVideoUrl)}" target="_blank" rel="noopener noreferrer">${
      ICONS.external
    }<span>${esc(ui("watchVideoBtn"))}</span></a>
          </div>
        </div>
        ${
          !STATE.videoCollapsed && embedUrl
            ? `<div class="video-player-stage ${STATE.videoWide ? "is-wide" : ""}">
                 <iframe
                   class="bili-embed-frame"
                   src="${esc(embedUrl)}"
                   scrolling="no"
                   frameborder="0"
                   allow="autoplay; fullscreen; encrypted-media; picture-in-picture"
                   allowfullscreen="true"
                 ></iframe>
               </div>`
            : ""
        }
      </div>`;
  }

  function bindGameplayVideoTheaterEvents(container, team, rerenderFn) {
    const bvid = team?.bvid || "";
    const subs = Array.isArray(team?.video_subtitles) ? team.video_subtitles : [];
    const streams =
      team?.video_streams && (team.video_streams["1080p"] || team.video_streams["720p"])
        ? team.video_streams
        : null;
    const hasTeamDrive = Boolean(team?.drive_id || team?.drive_preview_url);
    const videoEl = container.querySelector("#gpNativeVideo");
    const overlayEl = container.querySelector("#gpLiveSubOverlay");
    const transcriptBox = container.querySelector("#gpTranscriptBox");

    function updateActiveCueUi(idx, showOverlayForce = false, curTime = null) {
      if (bvid) {
        STATE.gpActiveCueByBvid[bvid] = idx;
      }
      const rows = container.querySelectorAll("[data-gp-sub-idx]");
      let activeRow = null;
      rows.forEach((b) => {
        const bIdx = Number(b.dataset.gpSubIdx);
        const match = bIdx === idx;
        b.classList.toggle("is-active", match);
        if (match) activeRow = b;
      });
      if (activeRow && transcriptBox) {
        const rowTop = activeRow.offsetTop - transcriptBox.offsetTop;
        const targetScroll = rowTop - transcriptBox.clientHeight / 2 + activeRow.clientHeight / 2;
        transcriptBox.scrollTo({
          top: Math.max(0, targetScroll),
          behavior: "smooth",
        });
      }
      if (overlayEl) {
        if (!STATE.gpLiveSubOn || idx < 0 || !subs[idx]) {
          overlayEl.textContent = "";
          overlayEl.classList.remove("is-visible");
          return;
        }
        const seg = subs[idx];
        const segStart = Number(seg.start) || 0;
        const nextStart = subs[idx + 1] ? Number(subs[idx + 1].start) || segStart + 15 : segStart + 16;
        const maxEnd = Math.min(nextStart - 0.15, segStart + 16);
        const withinOverlayWindow = showOverlayForce || curTime === null || (curTime >= segStart && curTime <= maxEnd);
        if (!withinOverlayWindow) {
          overlayEl.textContent = "";
          overlayEl.classList.remove("is-visible");
          return;
        }
        const tagTxt = seg.tag ? t(seg.tag) : "";
        const lineTxt = seg[STATE.lang] || seg.vi || seg.en || "";
        overlayEl.textContent = tagTxt ? `[${tagTxt}] ${lineTxt}` : lineTxt;
        overlayEl.classList.add("is-visible");
      }
    }

    if (videoEl) {
      if (STATE.gpPlaybackRate && STATE.gpPlaybackRate !== 1) {
        videoEl.playbackRate = STATE.gpPlaybackRate;
      }

      const pendingSeek = bvid && Number.isFinite(STATE.gpPendingSeekByBvid[bvid]) ? STATE.gpPendingSeekByBvid[bvid] : null;
      if (pendingSeek !== null) {
        delete STATE.gpPendingSeekByBvid[bvid];
        const applyPending = () => {
          videoEl.removeEventListener("loadedmetadata", applyPending);
          try {
            videoEl.currentTime = pendingSeek;
          } catch {}
          videoEl.play().catch(() => {});
        };
        if (videoEl.readyState >= 1) {
          applyPending();
        } else {
          videoEl.addEventListener("loadedmetadata", applyPending);
        }
      }

      let lastSyncedIdx = Number.isInteger(STATE.gpActiveCueByBvid[bvid]) ? STATE.gpActiveCueByBvid[bvid] : -1;
      const syncFromVideoTime = () => {
        if (!subs.length) return;
        const cur = Number(videoEl.currentTime) || 0;
        let foundIdx = -1;
        for (let i = 0; i < subs.length; i += 1) {
          const s = Number(subs[i].start) || 0;
          if (cur + 0.12 >= s) {
            foundIdx = i;
          } else {
            break;
          }
        }
        if (foundIdx !== lastSyncedIdx) {
          lastSyncedIdx = foundIdx;
          updateActiveCueUi(foundIdx, false, cur);
        } else if (overlayEl) {
          if (!STATE.gpLiveSubOn || foundIdx < 0 || !subs[foundIdx]) {
            overlayEl.classList.remove("is-visible");
          } else {
            const seg = subs[foundIdx];
            const segStart = Number(seg.start) || 0;
            const nextStart = subs[foundIdx + 1] ? Number(subs[foundIdx + 1].start) || segStart + 15 : segStart + 16;
            const maxEnd = Math.min(nextStart - 0.15, segStart + 16);
            if (cur >= segStart && cur <= maxEnd) {
              const tagTxt = seg.tag ? t(seg.tag) : "";
              const lineTxt = seg[STATE.lang] || seg.vi || seg.en || "";
              overlayEl.textContent = tagTxt ? `[${tagTxt}] ${lineTxt}` : lineTxt;
              overlayEl.classList.add("is-visible");
            } else {
              overlayEl.classList.remove("is-visible");
            }
          }
        }
      };

      videoEl.addEventListener("timeupdate", syncFromVideoTime);
      videoEl.addEventListener("seeked", syncFromVideoTime);
    }

    // In-place 1080p HD <-> 720p quality switcher (0 external redirect)
    container.querySelectorAll("[data-gp-quality]").forEach((qBtn) => {
      qBtn.addEventListener("click", () => {
        const nextQ = qBtn.dataset.gpQuality;
        if (!nextQ || !streams || !streams[nextQ]) return;
        STATE.gpVideoQuality = nextQ;
        try {
          localStorage.setItem("onmyoji_gp_quality", nextQ);
        } catch {}
        container.querySelectorAll("[data-gp-quality]").forEach((b) =>
          b.classList.toggle("is-active", b.dataset.gpQuality === nextQ)
        );
        const badge = container.querySelector("#gpQualityHudBadge");
        if (badge) {
          badge.textContent = nextQ === "1080p" ? "1080p HD" : "720p HD";
        }
        if (videoEl && videoEl.getAttribute("src") !== streams[nextQ]) {
          const savedTime = Number(videoEl.currentTime) || 0;
          const wasPaused = videoEl.paused;
          const savedRate = videoEl.playbackRate || STATE.gpPlaybackRate || 1;
          const onLoaded = () => {
            videoEl.removeEventListener("loadedmetadata", onLoaded);
            try {
              if (savedTime > 0 && Number.isFinite(videoEl.duration)) {
                videoEl.currentTime = Math.min(savedTime, Math.max(0, videoEl.duration - 0.25));
              } else if (savedTime > 0) {
                videoEl.currentTime = savedTime;
              }
            } catch {}
            videoEl.playbackRate = savedRate;
            if (!wasPaused) {
              videoEl.play().catch(() => {});
            }
          };
          videoEl.addEventListener("loadedmetadata", onLoaded);
          videoEl.src = streams[nextQ];
          videoEl.load();
        }
      });
    });

    container.querySelector("#btnToggleGpLiveSub")?.addEventListener("click", (e) => {
      STATE.gpLiveSubOn = !STATE.gpLiveSubOn;
      try {
        localStorage.setItem("onmyoji_gp_livesub", STATE.gpLiveSubOn ? "1" : "0");
      } catch {}
      const btnEl = e.currentTarget;
      btnEl.classList.toggle("btn-primary", STATE.gpLiveSubOn);
      const span = btnEl.querySelector("span");
      if (span) {
        span.textContent = STATE.gpLiveSubOn ? ui("gpLiveSubOnBtn") : ui("gpLiveSubOffBtn");
      }
      const curIdx = bvid && Number.isInteger(STATE.gpActiveCueByBvid[bvid]) ? STATE.gpActiveCueByBvid[bvid] : -1;
      updateActiveCueUi(curIdx, true, videoEl ? Number(videoEl.currentTime) || 0 : null);
    });

    container.querySelector("#btnCycleGpSpeed")?.addEventListener("click", (e) => {
      const rates = [1, 1.25, 1.5, 2, 0.75];
      const curIdx = rates.indexOf(Number(STATE.gpPlaybackRate) || 1);
      const nextRate = rates[(curIdx + 1) % rates.length];
      STATE.gpPlaybackRate = nextRate;
      if (videoEl) {
        videoEl.playbackRate = nextRate;
      }
      const span = e.currentTarget.querySelector("span");
      if (span) {
        span.textContent = `${ui("gpSpeedPrefix")} ${nextRate}x`;
      }
    });

    container.querySelector("#btnToggleVideoWide")?.addEventListener("click", () => {
      STATE.videoWide = !STATE.videoWide;
      rerenderFn();
    });
    container.querySelector("#btnToggleVideoCollapse")?.addEventListener("click", () => {
      STATE.videoCollapsed = !STATE.videoCollapsed;
      rerenderFn();
    });
    container.querySelector("#btnToggleGpSource")?.addEventListener("click", () => {
      if (!bvid) return;
      const modes = [];
      if (streams) modes.push("native");
      if (hasTeamDrive) modes.push("drive");
      modes.push("bili");
      const defaultMode = streams ? "native" : "bili";
      const cur = STATE.gpVideoSourceByBvid[bvid] || defaultMode;
      const curPos = Math.max(0, modes.indexOf(cur));
      STATE.gpVideoSourceByBvid[bvid] = modes[(curPos + 1) % modes.length];
      rerenderFn();
    });
    container.querySelector("#btnGpFullscreen")?.addEventListener("click", () => {
      const stage = container.querySelector("#gpVideoStageWrap");
      if (!stage) return;
      if (document.fullscreenElement) {
        document.exitFullscreen?.();
      } else {
        stage.requestFullscreen?.();
      }
    });
    container.querySelectorAll("[data-gp-sub-idx]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (!bvid) return;
        const idx = Number(btn.dataset.gpSubIdx) || 0;
        const sec = Math.max(0, Math.floor(Number(btn.dataset.gpSubStart) || 0));
        STATE.gpActiveCueByBvid[bvid] = idx;

        if (streams) {
          if ((STATE.gpVideoSourceByBvid[bvid] || "native") !== "native") {
            STATE.gpVideoSourceByBvid[bvid] = "native";
            STATE.gpPendingSeekByBvid[bvid] = sec;
            rerenderFn();
            return;
          }
          if (videoEl) {
            updateActiveCueUi(idx, true, sec);
            const seekNow = () => {
              videoEl.removeEventListener("loadedmetadata", seekNow);
              try {
                videoEl.currentTime = sec;
              } catch {}
              videoEl.play().catch(() => {});
            };
            if (videoEl.readyState >= 1) {
              seekNow();
            } else {
              videoEl.addEventListener("loadedmetadata", seekNow);
              videoEl.load();
            }
            return;
          }
        }

        const wasDrive = STATE.gpVideoSourceByBvid[bvid] === "drive";
        STATE.gpVideoSourceByBvid[bvid] = "bili";
        if (wasDrive) {
          rerenderFn();
          return;
        }
        updateActiveCueUi(idx, true, sec);
        const iframe = container.querySelector("#gpActiveIframe");
        if (iframe) {
          iframe.src = `https://player.bilibili.com/player.html?isOutside=true&bvid=${encodeURIComponent(
            bvid
          )}&p=1&high_quality=1&danmaku=0&autoplay=1&t=${sec}`;
        }
      });
    });
  }

  function renderEncounter(container) {
    const bosses = STATE.hub.encounter_bosses;
    if (!STATE.selectedBossKey) {
      const tb = bosses.find((b) => b.is_today) || bosses[0];
      STATE.selectedBossKey = tb.boss_key;
    }
    const boss = bosses.find((b) => b.boss_key === STATE.selectedBossKey) || bosses[0];
    const { buff, team } = getActiveTeamForBoss(boss);

    const railHtml = bosses
      .map((b) => {
        const isActive = b.boss_key === boss.boss_key;
        return `
        <button type="button" class="boss-day-btn ${isActive ? "active" : ""}" data-boss-key="${esc(b.boss_key)}">
          <div class="boss-day-top">
            <span class="boss-day-code">${esc(t(b.day_short))}</span>
            ${
              b.is_today
                ? `<span class="tag tag-jade">${esc(ui("todayTag"))}</span>`
                : `<span class="tag ${b.is_ultra ? "tag-vermilion" : ""}">${esc(b.is_ultra ? ui("ultraTag") : ui("normalTag"))}</span>`
            }
          </div>
          <div class="boss-day-main">
            <img class="boss-day-avatar" src="${esc(b.boss_icon_url)}" alt="${esc(t(b.name))}" loading="lazy" />
            <span class="boss-day-name">${esc(t(b.name))}</span>
          </div>
        </button>`;
      })
      .join("");

    let stepperHtml = "";
    if (boss.is_ultra && boss.buff_steps.length) {
      stepperHtml = `
        <section class="buff-stepper-panel">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;">
            <div>
              <div class="section-kicker">${esc(ui("buffStepperKicker"))}</div>
              <div style="font-size:15px;font-weight:700;">${esc(ui("buffStepperTitle"))}</div>
            </div>
          </div>
          <div class="buff-stepper-grid">
            ${boss.buff_steps
              .map((bs) => {
                const isAct = buff && bs.buff_key === buff.buff_key;
                let weekBadge = "";
                if (bs.is_this_week) {
                  weekBadge = `<span class="buff-week-pill tag-gold">${esc(ui("thisWeekTag"))}</span>`;
                } else if (bs.is_next_week) {
                  weekBadge = `<span class="buff-week-pill tag-jade">${esc(ui("nextWeekTag"))}</span>`;
                }
                return `
                <button type="button" class="buff-step-btn ${isAct ? "active" : ""}" data-buff-key="${esc(bs.buff_key)}">
                  <img class="buff-step-icon" src="${esc(bs.medallion_url)}" alt="${esc(t(bs.name))}" loading="lazy" />
                  <span class="buff-step-name">${esc(t(bs.name))}</span>
                  ${weekBadge}
                </button>`;
              })
              .join("")}
          </div>
          ${buff ? `<div class="buff-mechanic-banner">${esc(t(buff.mechanic))}</div>` : ""}
        </section>`;
    }

    let formationHtml = "";
    if (team) {
      const slotsHtml = team.members
        .map((m) => {
          const hero = findHeroByCn(m.cn_key);
          const avatarSrc = hero ? hero.avatar_url : m.avatar_url;
          return `
          <article class="slot-column ${m.is_green_mark ? "is-green-mark" : ""}">
            <div class="slot-top-bar">
              <span class="slot-index">#${m.slot_num}</span>
              ${m.is_green_mark ? `<span class="tag tag-jade">${esc(ui("greenMark"))}</span>` : ""}
            </div>
            <div class="slot-hero-box" data-open-cn="${esc(m.cn_key)}" title="${esc(ui("clickHeroHint"))}">
              <img class="slot-hero-avatar" src="${esc(avatarSrc)}" alt="${esc(t(m.name))}" loading="lazy" />
              <div class="slot-hero-name">${esc(t(m.name))}</div>
            </div>
            <div class="slot-soul-dock">
              ${renderSoulMedallionsHtml(m.four_icons, m.two_icons)}
              <div class="slot-soul-label">${esc(t(m.souls))}</div>
            </div>
            <div class="slot-stats-pill">${esc(t(m.stats))}</div>
            <div class="slot-meta-notes">
              <div class="slot-lock-line">${esc(t(m.skill_lock))}</div>
              <div>${esc(t(m.note))}</div>
            </div>
          </article>`;
        })
        .join("");

      const stepsArr = (team.battle_steps && team.battle_steps[STATE.lang]) || [];
      const speedParts = [];
      {
        const rawSpd = t(team.speed_axis);
        let cur = "";
        let depth = 0;
        for (let i = 0; i < rawSpd.length; i++) {
          const ch0 = rawSpd[i];
          if (ch0 === "(" || ch0 === "（") depth++;
          else if ((ch0 === ")" || ch0 === "）") && depth > 0) depth--;
          if (ch0 === ">" && depth === 0) {
            if (cur.trim()) speedParts.push(cur.trim());
            cur = "";
          } else {
            cur += ch0;
          }
        }
        if (cur.trim()) speedParts.push(cur.trim());
      }
      const speedChainHtml = speedParts
        .map(
          (seg, i) =>
            `<span class="speed-chain-pill">${esc(seg)}</span>${
              i < speedParts.length - 1 ? `<span class="speed-chain-sep">&gt;</span>` : ""
            }`
        )
        .join("");

      const ch = team.champion_setup;
      const bd = team.bondling_setup;
      const champSkillsHtml = ch
        ? [
            ...(ch.equipped_skills || []).map(
              (sk) => `
              <div class="champ-skill-chip">
                <div class="champ-skill-icon-wrap">
                  <img class="champ-skill-icon" src="${esc(sk.icon_url)}" alt="${esc(t(sk.name))}" loading="lazy" />
                </div>
                <div class="champ-skill-copy">
                  <span class="champ-skill-name">${esc(t(sk.name))}</span>
                  <span class="champ-skill-kind">${esc(t(sk.kind))}</span>
                </div>
              </div>`
            ),
            ch.unequip_skill
              ? `
              <div class="champ-skill-chip is-unequip">
                <div class="champ-skill-icon-wrap">
                  <img class="champ-skill-icon" src="${esc(ch.unequip_skill.icon_url)}" alt="${esc(t(ch.unequip_skill.name))}" loading="lazy" />
                  <span class="champ-skill-ban">×</span>
                </div>
                <div class="champ-skill-copy">
                  <span class="champ-skill-name">${esc(t(ch.unequip_skill.name))}</span>
                  <span class="champ-skill-kind">${esc(t(ch.unequip_skill.kind))}</span>
                </div>
              </div>`
              : "",
          ].join("")
        : "";

      formationHtml = `
        <section class="formation-card">
          <div class="formation-header">
            <div>
              <div style="display:flex;align-items:center;gap:7px;flex-wrap:wrap;">
                <span class="tag tag-gold">${esc(t(boss.day_full))}</span>
                ${buff ? `<span class="tag tag-vermilion">${esc(t(buff.name))}</span>` : ""}
                <span class="tag tag-jade">${esc(t(team.score_badge))}</span>
              </div>
              <h2 class="formation-title">${esc(cleanTeamTitle(team.title))}</h2>
            </div>
            <div class="formation-actions">
              <button type="button" class="btn" id="btnLoadTeamToBuilder">${ICONS.builder}<span>${esc(ui("loadBuilderBtn"))}</span></button>
              ${
                team.lineup_code
                  ? `<button type="button" class="btn btn-primary" data-copy="${esc(team.lineup_code)}">${ICONS.copy}<span>${esc(ui("copyCodeBtn"))}</span></button>`
                  : ""
              }
            </div>
          </div>

          ${renderGameplayVideoTheaterHtml(team)}

          <div class="formation-slots-scroll">
            <div class="formation-slots-grid" style="--slot-count: ${team.members.length};">${slotsHtml}</div>
          </div>

          <div class="tactical-spec-grid">
            <div class="tactical-left-stack">
              <div class="spec-box">
                <div class="spec-box-title">${ICONS.speed}<span>${esc(ui("speedAxisOnlyTitle"))}</span></div>
                <div class="speed-chain-wrap">${speedChainHtml}</div>
              </div>

              ${
                ch
                  ? `
              <div class="spec-box">
                <div class="spec-box-title">${ICONS.shikigami}<span>${esc(ui("championSkillsTitle"))}</span></div>
                <div class="champ-header-row">
                  <img class="champ-portrait" src="${esc(ch.avatar_url)}" alt="${esc(t(ch.name))}" loading="lazy" />
                  <div>
                    <div class="champ-name">${esc(t(ch.name))}</div>
                    <span class="tag tag-gold" style="margin-top:4px;">${esc(t(ch.role_tag))}</span>
                  </div>
                </div>
                <div class="champ-skills-grid">${champSkillsHtml}</div>
              </div>`
                  : ""
              }

              ${
                bd
                  ? `
              <div class="spec-box">
                <div class="spec-box-title">${ICONS.souls}<span>${esc(ui("bondlingCardTitle"))}</span></div>
                <div class="bondling-row">
                  <img src="${esc(bd.icon_url)}" alt="${esc(t(bd.name))}" loading="lazy" />
                  <div>
                    <div style="font-size:13.5px;font-weight:700;color:var(--text-primary);">${esc(t(bd.name))}</div>
                    <div style="font-size:12px;color:var(--text-secondary);margin-top:2px;">${esc(t(bd.imprint_note))}</div>
                  </div>
                </div>
              </div>`
                  : ""
              }
            </div>

            <div class="spec-box">
              <div class="spec-box-title">${ICONS.steps}<span>${esc(ui("phaseStepsTitle"))}</span></div>
              <div class="phase-timeline">
                ${stepsArr
                  .map(
                    (st, idx) => `
                  <div class="phase-step">
                    <span class="phase-num">${idx + 1}</span>
                    <div>${esc(st)}</div>
                  </div>`
                  )
                  .join("")}
              </div>
            </div>
          </div>
        </section>`;
    }

    container.innerHTML = `
      <div class="boss-day-rail">${railHtml}</div>
      ${stepperHtml}
      ${formationHtml}
    `;

    container.querySelectorAll("[data-boss-key]").forEach((btn) => {
      btn.addEventListener("click", () => {
        STATE.selectedBossKey = btn.dataset.bossKey;
        renderEncounter(container);
      });
    });

    container.querySelectorAll("[data-buff-key]").forEach((btn) => {
      btn.addEventListener("click", () => {
        STATE.selectedBuffKeyByBoss[boss.boss_key] = btn.dataset.buffKey;
        renderEncounter(container);
      });
    });

    container.querySelector("#btnLoadTeamToBuilder")?.addEventListener("click", () => {
      if (team) loadEncounterTeamIntoBuilder(team);
    });

    bindGameplayVideoTheaterEvents(container, team, () => renderEncounter(container));

    bindCommonCardActions(container);

    requestAnimationFrame(() => {
      container.querySelector(".boss-day-btn.active")?.scrollIntoView({ block: "nearest", inline: "center" });
      container.querySelector(".buff-step-btn.active")?.scrollIntoView({ block: "nearest", inline: "center" });
    });
  }

  /* ========================================================================
     View 2B: Secret Zone Speedrun & Blitz Compendium (All 12 Weekly Dungeons)
     ======================================================================== */

  function getSecretZonesList() {
    if (Array.isArray(STATE.secretZones) && STATE.secretZones.length) {
      return STATE.secretZones;
    }
    if (Array.isArray(window.ONMYOJI_SECRET_ZONES) && window.ONMYOJI_SECRET_ZONES.length) {
      return window.ONMYOJI_SECRET_ZONES;
    }
    return [];
  }

  function matchesSecretZoneQuery(zone, rawQuery) {
    if (!zone) return false;
    const q = String(rawQuery || "").trim();
    if (!q) return true;
    const kindAliases =
      zone.kind === "blitz"
        ? "bach chien blitz rotating fodder 百战"
        : "dua toc speedrun time attack 竞速";
    if (matchesI18nQuery(zone.short_name, q, `${zone.search_aliases || ""} ${kindAliases}`)) return true;
    if (matchesI18nQuery(zone.title, q)) return true;
    if (matchesI18nQuery(zone.gimmick_tag, q)) return true;
    const bossHero = findHeroById(zone.boss_heroid) || findHeroByCn(zone.boss_cn);
    if (bossHero && matchesHeroQuery(bossHero, q)) return true;
    return false;
  }

  function buildSecretZoneSummaryText(zone, mode, stage) {
    const team = stage.team;
    const lines = [
      `【${t(zone.title)}】`,
      `• ${t(mode.title)} — ${t(stage.floor_badge)} (${t(stage.time_badge)})`,
      `• ${t(team.speed_axis)}`,
      "",
      ...team.members.map((m) => `#${m.slot_num} ${t(m.name)} — ${t(m.souls)} (${t(m.stats)}) | ${t(m.note)}`),
    ];
    return lines.join("\n");
  }

  function renderSecretDungeonCardsHtml(zones, activeZoneKey, szState) {
    const filtered = zones.filter((z) => {
      if (szState.kindFilter !== "all" && z.kind !== szState.kindFilter) return false;
      if (szState.q && !matchesSecretZoneQuery(z, szState.q)) return false;
      return true;
    });
    if (!filtered.length) {
      return `<div class="secret-dungeon-empty">${esc(ui("secretEmptyFilter"))}</div>`;
    }
    return filtered
      .map((z) => {
        const isAct = z.key === activeZoneKey;
        const isBlitz = z.kind === "blitz";
        const kindLabel = isBlitz ? ui("secretTagBlitz") : ui("secretTagSpeed");
        const kindClass = isBlitz ? "tag-vermilion" : "tag-gold";
        return `
        <button type="button" class="secret-dungeon-card ${isAct ? "active" : ""}" data-sz-zone="${esc(z.key)}">
          <div class="secret-dungeon-card-head">
            <img class="secret-dungeon-avatar" src="${esc(z.boss_avatar)}" alt="${esc(t(z.short_name))}" loading="lazy" />
            <div class="secret-dungeon-meta">
              <div class="secret-dungeon-badges">
                <span class="tag ${kindClass}">${esc(kindLabel)}</span>
                <span class="secret-dungeon-time mono">${esc(t(z.est_time))}</span>
              </div>
              <div class="secret-dungeon-name">${esc(t(z.short_name))}</div>
            </div>
          </div>
          <div class="secret-dungeon-gimmick">${esc(t(z.gimmick_tag))}</div>
        </button>`;
      })
      .join("");
  }

  function renderSecretZone(container) {
    const zones = getSecretZonesList();
    if (!zones.length) {
      container.innerHTML = `<div class="secret-dungeon-empty">${esc(ui("searchEmpty"))}</div>`;
      return;
    }

    const szState = STATE.secretZoneState;
    const activeZone = zones.find((z) => z.key === szState.zoneKey) || zones[0];
    szState.zoneKey = activeZone.key;

    const modes = activeZone.modes || [];
    const wantedModeKey = szState.modeKeyByZone[activeZone.key] || (modes[0] && modes[0].mode_key);
    const activeMode = modes.find((m) => m.mode_key === wantedModeKey) || modes[0];
    const modeStageMapKey = `${activeZone.key}__${activeMode.mode_key}`;
    const wantedStageKey = szState.stageKeyByMode[modeStageMapKey] || activeMode.stages[0].stage_key;
    const activeStage = activeMode.stages.find((s) => s.stage_key === wantedStageKey) || activeMode.stages[0];
    const team = activeStage.team;

    const totalCount = zones.length;
    const speedCount = zones.filter((z) => z.kind === "speedrun").length;
    const blitzCount = zones.filter((z) => z.kind === "blitz").length;

    const kindTabs = [
      { id: "all", label: `${ui("secretKindAll")} (${totalCount})` },
      { id: "speedrun", label: `${ui("secretKindSpeed")} (${speedCount})` },
      { id: "blitz", label: `${ui("secretKindBlitz")} (${blitzCount})` },
    ];

    const kindPillsHtml = kindTabs
      .map(
        (kt) =>
          `<button type="button" class="filter-pill ${szState.kindFilter === kt.id ? "active" : ""}" data-sz-kind="${esc(kt.id)}">${esc(
            kt.label
          )}</button>`
      )
      .join("");

    const modeGridColsClass = modes.length <= 2 ? "cols-2" : "cols-3";
    const modeTabsHtml = modes
      .map((m) => {
        const isAct = m.mode_key === activeMode.mode_key;
        return `
        <button type="button" class="secret-mode-card ${isAct ? "active" : ""}" data-sz-mode="${esc(m.mode_key)}">
          <div class="secret-mode-top">
            <span class="tag ${isAct ? "tag-gold" : ""}">${esc(t(m.badge))}</span>
          </div>
          <div class="secret-mode-title">${esc(t(m.title))}</div>
          <div class="secret-mode-sub">${esc(t(m.subtitle))}</div>
        </button>`;
      })
      .join("");

    const stageTabsHtml = activeMode.stages
      .map((st) => {
        const isAct = st.stage_key === activeStage.stage_key;
        return `
        <button type="button" class="secret-stage-pill ${isAct ? "active" : ""}" data-sz-stage="${esc(st.stage_key)}">
          <span class="secret-stage-floor">${esc(t(st.floor_badge))}</span>
          <span class="secret-stage-time mono">${esc(t(st.time_badge))}</span>
        </button>`;
      })
      .join("");

    const slotsHtml = team.members
      .map((m) => {
        const hero = findHeroByCn(m.cn_key);
        const avatarSrc = hero ? hero.avatar_url : "";
        return `
        <article class="slot-column ${m.is_green_mark ? "is-green-mark" : ""}">
          <div class="slot-top-bar">
            <span class="slot-index">#${m.slot_num}</span>
            ${m.is_green_mark ? `<span class="tag tag-jade">${esc(ui("greenMark"))}</span>` : ""}
          </div>
          <div class="slot-hero-box" data-open-cn="${esc(m.cn_key)}" title="${esc(ui("clickHeroHint"))}">
            <img class="slot-hero-avatar" src="${esc(avatarSrc)}" alt="${esc(t(m.name))}" loading="lazy" />
            <div class="slot-hero-name">${esc(t(m.name))}</div>
          </div>
          <div class="slot-soul-dock">
            ${renderSoulMedallionsHtml(m.four_icons, m.two_icons)}
            <div class="slot-soul-label">${esc(t(m.souls))}</div>
          </div>
          <div class="slot-stats-pill">${esc(t(m.stats))}</div>
          <div class="slot-meta-notes">
            <div class="slot-lock-line">${esc(t(m.skill_lock))}</div>
            <div>${esc(t(m.note))}</div>
          </div>
        </article>`;
      })
      .join("");

    const speedParts = [];
    {
      const rawSpd = t(team.speed_axis);
      let cur = "";
      let depth = 0;
      for (let i = 0; i < rawSpd.length; i++) {
        const ch0 = rawSpd[i];
        if (ch0 === "(" || ch0 === "（") depth++;
        else if ((ch0 === ")" || ch0 === "）") && depth > 0) depth--;
        if (ch0 === ">" && depth === 0) {
          if (cur.trim()) speedParts.push(cur.trim());
          cur = "";
        } else {
          cur += ch0;
        }
      }
      if (cur.trim()) speedParts.push(cur.trim());
    }
    const speedChainHtml = speedParts
      .map(
        (seg, i) =>
          `<span class="speed-chain-pill">${esc(seg)}</span>${
            i < speedParts.length - 1 ? `<span class="speed-chain-sep">&gt;</span>` : ""
          }`
      )
      .join("");

    const ch = team.champion_setup;
    const bd = team.bondling_setup;
    const champSkillsHtml = ch
      ? (ch.equipped_skills || [])
          .map(
            (sk) => `
            <div class="champ-skill-chip">
              <div class="champ-skill-icon-wrap">
                <img class="champ-skill-icon" src="${esc(sk.icon_url)}" alt="${esc(t(sk.name))}" loading="lazy" />
              </div>
              <div class="champ-skill-copy">
                <span class="champ-skill-name">${esc(t(sk.name))}</span>
                <span class="champ-skill-kind">${esc(t(sk.kind))}</span>
              </div>
            </div>`
          )
          .join("")
      : "";

    const stepsArr = (team.battle_steps && team.battle_steps[STATE.lang]) || [];
    const rulesHtml = (activeZone.rules || [])
      .map(
        (r, i) => `
        <div class="secret-rule-item">
          <span class="phase-num">${i + 1}</span>
          <div>${esc(t(r))}</div>
        </div>`
      )
      .join("");

    const isBlitzZone = activeZone.kind === "blitz";
    const bannerKicker = isBlitzZone ? ui("secretBlitzBannerKicker") : ui("secretBannerKicker");
    const rulesHeading = activeZone.key === "yoto" ? ui("secretRulesTitle") : ui("secretZoneRulesTitle");

    container.innerHTML = `
      <section class="secret-zone-selector-panel">
        <div class="secret-selector-toolbar">
          <div>
            <div class="section-kicker" style="margin-bottom:6px;">${esc(ui("secretDungeonSelectKicker"))}</div>
            <div class="pill-group" role="group">${kindPillsHtml}</div>
          </div>
          <div class="secret-selector-search-wrap">
            <input
              id="szDungeonSearch"
              type="search"
              autocomplete="off"
              class="inline-search secret-dungeon-search"
              placeholder="${esc(ui("secretSearchPlaceholder"))}"
              value="${esc(szState.q)}"
            />
          </div>
        </div>
        <div id="szDungeonGridMount" class="secret-dungeon-grid">
          ${renderSecretDungeonCardsHtml(zones, activeZone.key, szState)}
        </div>
      </section>

      <section class="secret-hero-banner">
        <div class="secret-hero-left">
          <img
            class="secret-boss-portrait"
            src="${esc(activeZone.boss_avatar)}"
            alt="${esc(t(activeZone.short_name))}"
            style="cursor:pointer;"
            data-open-heroid="${activeZone.boss_heroid}"
            title="${esc(ui("clickHeroHint"))}"
          />
          <div>
            <div style="display:flex;align-items:center;gap:7px;flex-wrap:wrap;margin-bottom:5px;">
              <span class="section-kicker" style="margin:0;">${esc(bannerKicker)}</span>
              <span class="tag ${isBlitzZone ? "tag-vermilion" : "tag-gold"}">${esc(
                isBlitzZone ? ui("secretTagBlitz") : ui("secretTagSpeed")
              )}</span>
              <span class="tag tag-jade">${esc(ui("secretGlobalBadge"))}</span>
              <span class="tag">${esc(t(activeZone.gimmick_tag))}</span>
            </div>
            <h2 class="secret-hero-title">${esc(t(activeZone.title))}</h2>
            <p class="secret-hero-desc">${esc(t(activeZone.desc))}</p>
          </div>
        </div>
      </section>

      <section style="margin-bottom:14px;">
        <div class="section-kicker" style="margin-bottom:8px;">${esc(ui("secretModeKicker"))}</div>
        <div class="secret-mode-grid ${modeGridColsClass}">${modeTabsHtml}</div>
      </section>

      <section class="buff-stepper-panel" style="margin-bottom:14px;">
        <div class="section-kicker" style="margin-bottom:8px;">${esc(ui("secretStageKicker"))}</div>
        <div class="secret-stage-row">${stageTabsHtml}</div>
        <div class="buff-mechanic-banner" style="margin-top:10px;">${esc(t(activeStage.mechanic_note))}</div>
      </section>

      <section class="formation-card">
        <div class="formation-header">
          <div>
            <div style="display:flex;align-items:center;gap:7px;flex-wrap:wrap;">
              <span class="tag tag-gold">${esc(t(activeStage.floor_badge))}</span>
              <span class="tag tag-vermilion mono">${esc(t(activeStage.time_badge))}</span>
              <span class="tag tag-jade">${esc(t(team.score_badge))}</span>
            </div>
            <h2 class="formation-title">${esc(t(team.title))}</h2>
          </div>
          <div class="formation-actions">
            <button type="button" class="btn" id="btnSecretLoadBuilder">${ICONS.builder}<span>${esc(ui("loadBuilderBtn"))}</span></button>
            <button type="button" class="btn btn-primary" id="btnSecretCopySummary">${ICONS.copy}<span>${esc(ui("secretCopySummaryBtn"))}</span></button>
          </div>
        </div>

        <div class="formation-slots-scroll">
          <div class="formation-slots-grid" style="--slot-count: ${team.members.length};">${slotsHtml}</div>
        </div>

        <div class="tactical-spec-grid">
          <div class="tactical-left-stack">
            <div class="spec-box">
              <div class="spec-box-title">${ICONS.speed}<span>${esc(ui("speedAxisOnlyTitle"))}</span></div>
              <div class="speed-chain-wrap">${speedChainHtml}</div>
            </div>

            ${
              ch
                ? `
            <div class="spec-box">
              <div class="spec-box-title">${ICONS.shikigami}<span>${esc(ui("championSkillsTitle"))}</span></div>
              <div class="champ-header-row">
                <img class="champ-portrait" src="${esc(ch.avatar_url)}" alt="${esc(t(ch.name))}" loading="lazy" />
                <div>
                  <div class="champ-name">${esc(t(ch.name))}</div>
                  <span class="tag tag-gold" style="margin-top:4px;">${esc(t(ch.role_tag))}</span>
                </div>
              </div>
              <div class="champ-skills-grid">${champSkillsHtml}</div>
            </div>`
                : ""
            }

            ${
              bd
                ? `
            <div class="spec-box">
              <div class="spec-box-title">${ICONS.souls}<span>${esc(ui("bondlingCardTitle"))}</span></div>
              <div class="bondling-row">
                <img src="${esc(bd.icon_url)}" alt="${esc(t(bd.name))}" loading="lazy" />
                <div>
                  <div style="font-size:13.5px;font-weight:700;color:var(--text-primary);">${esc(t(bd.name))}</div>
                  <div style="font-size:12px;color:var(--text-secondary);margin-top:2px;">${esc(t(bd.imprint_note))}</div>
                </div>
              </div>
            </div>`
                : ""
            }
          </div>

          <div class="tactical-left-stack">
            <div class="spec-box">
              <div class="spec-box-title">${ICONS.steps}<span>${esc(ui("phaseStepsTitle"))}</span></div>
              <div class="phase-timeline">
                ${stepsArr
                  .map(
                    (st, idx) => `
                  <div class="phase-step">
                    <span class="phase-num">${idx + 1}</span>
                    <div>${esc(st)}</div>
                  </div>`
                  )
                  .join("")}
              </div>
            </div>

            <div class="spec-box">
              <div class="spec-box-title">${ICONS.speed}<span>${esc(rulesHeading)}</span></div>
              <div class="phase-timeline">${rulesHtml}</div>
            </div>
          </div>
        </div>
      </section>
    `;

    const bindZoneButtons = (scope) => {
      scope.querySelectorAll("[data-sz-zone]").forEach((btn) => {
        btn.addEventListener("click", () => {
          STATE.secretZoneState.zoneKey = btn.dataset.szZone;
          renderSecretZone(container);
        });
      });
    };

    bindZoneButtons(container);

    container.querySelectorAll("[data-sz-kind]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const nextKind = btn.dataset.szKind;
        STATE.secretZoneState.kindFilter = nextKind;
        if (nextKind !== "all" && activeZone.kind !== nextKind) {
          const firstMatch = zones.find((z) => z.kind === nextKind);
          if (firstMatch) STATE.secretZoneState.zoneKey = firstMatch.key;
        }
        renderSecretZone(container);
      });
    });

    container.querySelector("#szDungeonSearch")?.addEventListener("input", (e) => {
      STATE.secretZoneState.q = e.target.value;
      const mount = container.querySelector("#szDungeonGridMount");
      if (mount) {
        mount.innerHTML = renderSecretDungeonCardsHtml(zones, activeZone.key, STATE.secretZoneState);
        bindZoneButtons(mount);
      }
    });

    container.querySelectorAll("[data-sz-mode]").forEach((btn) => {
      btn.addEventListener("click", () => {
        STATE.secretZoneState.modeKeyByZone[activeZone.key] = btn.dataset.szMode;
        renderSecretZone(container);
      });
    });

    container.querySelectorAll("[data-sz-stage]").forEach((btn) => {
      btn.addEventListener("click", () => {
        STATE.secretZoneState.stageKeyByMode[modeStageMapKey] = btn.dataset.szStage;
        renderSecretZone(container);
      });
    });

    container.querySelector("#btnSecretLoadBuilder")?.addEventListener("click", () => {
      loadEncounterTeamIntoBuilder(team);
    });

    container.querySelector("#btnSecretCopySummary")?.addEventListener("click", () => {
      copyText(buildSecretZoneSummaryText(activeZone, activeMode, activeStage));
    });

    bindCommonCardActions(container);

    requestAnimationFrame(() => {
      container.querySelector(".secret-dungeon-card.active")?.scrollIntoView({ block: "nearest", inline: "nearest" });
    });
  }

  /* ========================================================================
     View 2C: Rift Boss (Rift Shadows & Ultra Rift — 100% Global Compatible)
     ======================================================================== */

  function getRiftScheduleObj() {
    if (window.ONMYOJI_RIFT_BOSSES && window.ONMYOJI_RIFT_BOSSES.schedule) {
      return window.ONMYOJI_RIFT_BOSSES.schedule;
    }
    return {
      vi: "T7, CN, T2: 07:00 – 09:00",
      en: "Fri, Sat, Sun: 19:00 – 21:00 EST",
      zh: "周五至周日：19:00 – 21:00 美东",
    };
  }

  function getRiftRegionsList() {
    if (Array.isArray(STATE.riftBosses) && STATE.riftBosses.length) {
      return STATE.riftBosses;
    }
    if (
      window.ONMYOJI_RIFT_BOSSES &&
      Array.isArray(window.ONMYOJI_RIFT_BOSSES.regions) &&
      window.ONMYOJI_RIFT_BOSSES.regions.length
    ) {
      return window.ONMYOJI_RIFT_BOSSES.regions;
    }
    return [];
  }

  function matchesRiftRegionQuery(region, rawQuery) {
    if (!region) return false;
    const q = String(rawQuery || "").trim();
    if (!q) return true;
    const kindAliases =
      region.kind === "ultra"
        ? "4 vung da dung universal ultra cuc 极 四区域通用"
        : "khac che vung realm dragon fox leopard peacock 暗域";
    if (matchesI18nQuery(region.short_name, q, `${region.search_aliases || ""} ${kindAliases}`)) return true;
    if (matchesI18nQuery(region.title, q)) return true;
    if (matchesI18nQuery(region.gimmick_tag, q)) return true;
    const bossHero = findHeroById(region.boss_heroid) || findHeroByCn(region.boss_cn);
    if (bossHero && matchesHeroQuery(bossHero, q)) return true;
    for (const m of region.modes || []) {
      if (matchesI18nQuery(m.title, q)) return true;
      for (const st of m.stages || []) {
        if (st.team && matchesI18nQuery(st.team.title, q)) return true;
        for (const mem of (st.team && st.team.members) || []) {
          const mh = findHeroByCn(mem.cn_key);
          if (mh && matchesHeroQuery(mh, q)) return true;
        }
      }
    }
    return false;
  }

  function buildRiftSummaryText(region, mode, stage) {
    const team = stage.team;
    const lines = [
      `【${t(region.title)}】`,
      `• ${t(mode.title)} — ${t(stage.floor_badge)} (${t(stage.time_badge)})`,
      ...(team.lineup_code ? [`• ${ui("copyCodeBtn")}: ${team.lineup_code}`] : []),
      `• ${t(team.speed_axis)}`,
      "",
      ...team.members.map((m) => `#${m.slot_num} ${t(m.name)} — ${t(m.souls)} (${t(m.stats)}) | ${t(m.note)}`),
    ];
    return lines.join("\n");
  }


  /* ========================================================================
     View 2D: Guild Kirin Hunt (Mon–Thu Elemental Kirin + 5+1 Co-op Global)
     ======================================================================== */

  function getKirinScheduleObj() {
    if (window.ONMYOJI_GUILD_KIRIN && window.ONMYOJI_GUILD_KIRIN.schedule) {
      return window.ONMYOJI_GUILD_KIRIN.schedule;
    }
    return {
      vi: "T3, T4, T5, T6: 07:00 – 09:00",
      en: "Mon – Thu: 19:00 – 21:00 EST",
      zh: "周一至周四：19:00 – 21:00 美东",
    };
  }

  function getKirinRegionsList() {
    if (Array.isArray(STATE.guildKirin) && STATE.guildKirin.length) {
      return STATE.guildKirin;
    }
    if (
      window.ONMYOJI_GUILD_KIRIN &&
      Array.isArray(window.ONMYOJI_GUILD_KIRIN.regions) &&
      window.ONMYOJI_GUILD_KIRIN.regions.length
    ) {
      return window.ONMYOJI_GUILD_KIRIN.regions;
    }
    return [];
  }

  function getCurrentEstWeekdayIndex() {
    const estNow = new Date(Date.now() - 5 * 3600 * 1000);
    return (estNow.getUTCDay() + 6) % 7; // 0=Mon..6=Sun
  }

  function matchesKirinRegionQuery(region, rawQuery) {
    if (!region) return false;
    const q = String(rawQuery || "").trim();
    if (!q) return true;
    const kindAliases =
      region.kind === "universal"
        ? "4 ky lan universal da dung 四麒麟通用"
        : "hoa phong thuy loi fire wind water lightning thunder 狩猎战";
    if (matchesI18nQuery(region.short_name, q, `${region.search_aliases || ""} ${kindAliases}`)) return true;
    if (matchesI18nQuery(region.title, q)) return true;
    if (matchesI18nQuery(region.gimmick_tag, q)) return true;
    const bossHero = findHeroById(region.boss_heroid) || findHeroByCn(region.boss_cn);
    if (bossHero && matchesHeroQuery(bossHero, q)) return true;
    for (const m of region.modes || []) {
      if (matchesI18nQuery(m.title, q)) return true;
      for (const st of m.stages || []) {
        if (st.team && matchesI18nQuery(st.team.title, q)) return true;
        for (const mem of (st.team && st.team.members) || []) {
          const mh = findHeroByCn(mem.cn_key);
          if (mh && matchesHeroQuery(mh, q)) return true;
        }
      }
    }
    return false;
  }

  function buildKirinSummaryText(region, mode, stage) {
    const team = stage.team;
    const lines = [
      `【${t(region.title)}】`,
      `• ${t(mode.title)} — ${t(stage.floor_badge)} (${t(stage.time_badge)})`,
      ...(team.lineup_code ? [`• ${ui("copyCodeBtn")}: ${team.lineup_code}`] : []),
      `• ${t(team.speed_axis)}`,
      "",
      ...team.members.map(
        (m) =>
          `#${m.slot_num}${m.is_coop_slot ? ` [${ui("kirinCoopTag")}]` : ""} ${t(m.name)} — ${t(m.souls)} (${t(m.stats)}) | ${t(m.note)}`
      ),
    ];
    return lines.join("\n");
  }


  /* ========================================================================
     View 2E: Saturday Boss Defense (10:00 – 23:00 Saturday EST — 100% Global)
     ======================================================================== */

  function getBossDefenseScheduleObj() {
    if (window.ONMYOJI_BOSS_DEFENSE && window.ONMYOJI_BOSS_DEFENSE.schedule) {
      return window.ONMYOJI_BOSS_DEFENSE.schedule;
    }
    return {
      vi: "Thứ 7: 22:00 – 11:00 CN (10:00–23:00 Máy Chủ)",
      en: "Saturday: 10:00 – 23:00 EST",
      zh: "周六：10:00 – 23:00 美东",
    };
  }

  function getBossDefenseRegionsList() {
    if (Array.isArray(STATE.bossDefense) && STATE.bossDefense.length) {
      return STATE.bossDefense;
    }
    if (
      window.ONMYOJI_BOSS_DEFENSE &&
      Array.isArray(window.ONMYOJI_BOSS_DEFENSE.regions) &&
      window.ONMYOJI_BOSS_DEFENSE.regions.length
    ) {
      return window.ONMYOJI_BOSS_DEFENSE.regions;
    }
    return [];
  }

  function matchesBossDefenseRegionQuery(region, rawQuery) {
    if (!region) return false;
    const q = String(rawQuery || "").trim();
    if (!q) return true;
    const kindAliases = "boss defense thu linh thoai tri thu 7 saturday thiet thu nien thu minh gioi tieu quy bao tu plunderer coin spirit nian 首领退治";
    if (matchesI18nQuery(region.short_name, q, `${region.search_aliases || ""} ${kindAliases}`)) return true;
    if (matchesI18nQuery(region.title, q)) return true;
    if (matchesI18nQuery(region.gimmick_tag, q)) return true;
    const bossHero = findHeroById(region.boss_heroid) || findHeroByCn(region.boss_cn);
    if (bossHero && matchesHeroQuery(bossHero, q)) return true;
    for (const m of region.modes || []) {
      if (matchesI18nQuery(m.title, q)) return true;
      for (const st of m.stages || []) {
        if (st.team && matchesI18nQuery(st.team.title, q)) return true;
        for (const mem of (st.team && st.team.members) || []) {
          const mh = findHeroByCn(mem.cn_key);
          if (mh && matchesHeroQuery(mh, q)) return true;
        }
      }
    }
    return false;
  }

  function buildBossDefenseSummaryText(region, mode, stage) {
    const team = stage.team;
    const lines = [
      `【${t(region.title)}】`,
      `• ${t(mode.title)} — ${t(stage.floor_badge)} (${t(stage.time_badge)})`,
      ...(team.lineup_code ? [`• ${ui("copyCodeBtn")}: ${team.lineup_code}`] : []),
      `• ${t(team.speed_axis)}`,
      "",
      ...team.members.map((m) => `#${m.slot_num} ${t(m.name)} — ${t(m.souls)} (${t(m.stats)}) | ${t(m.note)}`),
    ];
    return lines.join("\n");
  }


  /* ========================================================================
     View 2F: Unified Guild Bosses Hub (Kirin + Rift Shadows + Boss Defense = 14)
     ======================================================================== */

  function getAllGuildBossEntries() {
    const out = [];
    getKirinRegionsList().forEach((r) => {
      out.push({ uid: `kr__${r.key}`, guildGroup: "kirin", raw: r });
    });
    getRiftRegionsList().forEach((r) => {
      out.push({ uid: `rf__${r.key}`, guildGroup: "rift", raw: r });
    });
    getBossDefenseRegionsList().forEach((r) => {
      out.push({ uid: `bd__${r.key}`, guildGroup: "defense", raw: r });
    });
    return out;
  }

  function getGuildEntryBadgeMeta(entry, estWday) {
    const r = entry.raw;
    if (entry.guildGroup === "kirin") {
      const isToday = typeof r.day_index === "number" && r.day_index >= 0 && r.day_index === estWday;
      const isUniv = r.kind === "universal";
      return {
        groupBadge: ui("guildBadgeKirin"),
        groupClass: isUniv ? "tag-vermilion" : "tag-gold",
        isToday,
      };
    }
    if (entry.guildGroup === "defense") {
      const isToday = estWday === 5; // Saturday EST (0=Mon..5=Sat..6=Sun)
      const isUniv = r.kind === "universal";
      return {
        groupBadge: ui("guildBadgeDefense"),
        groupClass: isUniv ? "tag-vermilion" : "tag-gold",
        isToday,
      };
    }
    const isToday = estWday >= 4 && estWday <= 6;
    const isUniv = r.kind === "ultra";
    return {
      groupBadge: ui("guildBadgeRift"),
      groupClass: isUniv ? "tag-vermilion" : "tag-gold",
      isToday,
    };
  }

  function matchesGuildEntryQuery(entry, rawQuery) {
    if (!entry || !entry.raw) return false;
    const q = String(rawQuery || "").trim();
    if (!q) return true;
    const commonGuildAliases = "guild boss hoi am duong lieu 阴阳寮 首领";
    if (entry.guildGroup === "kirin") {
      if (matchesKirinRegionQuery(entry.raw, q)) return true;
      return matchesI18nQuery(entry.raw.short_name, q, `${commonGuildAliases} san ky lan kirin hunt 狩猎战`);
    }
    if (entry.guildGroup === "defense") {
      if (matchesBossDefenseRegionQuery(entry.raw, q)) return true;
      return matchesI18nQuery(entry.raw.short_name, q, `${commonGuildAliases} boss defense thu linh thoai tri saturday 首领退治`);
    }
    if (matchesRiftRegionQuery(entry.raw, q)) return true;
    return matchesI18nQuery(entry.raw.short_name, q, `${commonGuildAliases} hiep gian am vuc rift shadows 狭间暗域`);
  }

  function getFilteredGuildEntries(entries, ghState) {
    const q = String(ghState.q || "").trim();
    const byGroupAndQuery = entries.filter((e) => {
      if (ghState.groupFilter !== "all" && e.guildGroup !== ghState.groupFilter) return false;
      if (q && !matchesGuildEntryQuery(e, q)) return false;
      return true;
    });
    if (!byGroupAndQuery.length && q && ghState.groupFilter !== "all") {
      return entries.filter((e) => matchesGuildEntryQuery(e, q));
    }
    return byGroupAndQuery;
  }

  function renderGuildHubCardsHtml(entries, activeUid, ghState) {
    const estWday = getCurrentEstWeekdayIndex();
    const filtered = getFilteredGuildEntries(entries, ghState);
    if (!filtered.length) {
      return `<div class="secret-dungeon-empty">${esc(ui("guildEmptyFilter"))}</div>`;
    }
    return filtered
      .map((entry) => {
        const r = entry.raw;
        const isAct = entry.uid === activeUid;
        const meta = getGuildEntryBadgeMeta(entry, estWday);
        return `
        <button type="button" class="secret-dungeon-card ${isAct ? "active" : ""}" data-gh-uid="${esc(entry.uid)}">
          <div class="secret-dungeon-card-head">
            <img class="secret-dungeon-avatar" src="${esc(r.boss_avatar)}" alt="${esc(t(r.short_name))}" loading="lazy" />
            <div class="secret-dungeon-meta">
              <div class="secret-dungeon-badges">
                <span class="tag ${meta.groupClass}">${esc(meta.groupBadge)}</span>
                ${meta.isToday ? `<span class="tag tag-jade">${esc(ui("todayTag"))}</span>` : ""}
                <span class="secret-dungeon-time mono">${esc(t(r.est_time))}</span>
              </div>
              <div class="secret-dungeon-name">${esc(t(r.short_name))}</div>
            </div>
          </div>
          <div class="secret-dungeon-gimmick">${esc(t(r.gimmick_tag))}</div>
        </button>`;
      })
      .join("");
  }

  function buildGuildEntrySummaryText(entry, mode, stage) {
    if (entry.guildGroup === "kirin") return buildKirinSummaryText(entry.raw, mode, stage);
    if (entry.guildGroup === "defense") return buildBossDefenseSummaryText(entry.raw, mode, stage);
    return buildRiftSummaryText(entry.raw, mode, stage);
  }

  function renderGuildHub(container, opts = {}) {
    const prevScrollY = window.scrollY;
    const entries = getAllGuildBossEntries();
    if (!entries.length) {
      container.innerHTML = `<div class="secret-dungeon-empty">${esc(ui("searchEmpty"))}</div>`;
      return;
    }

    const ghState = STATE.guildHubState;
    const activeEntry = entries.find((e) => e.uid === ghState.activeUid) || entries[0];
    ghState.activeUid = activeEntry.uid;
    const activeRegion = activeEntry.raw;

    const modes = activeRegion.modes || [];
    const wantedModeKey = ghState.modeKeyByUid[activeEntry.uid] || (modes[0] && modes[0].mode_key);
    const activeMode = modes.find((m) => m.mode_key === wantedModeKey) || modes[0];
    const modeStageMapKey = `${activeEntry.uid}__${activeMode.mode_key}`;
    const wantedStageKey = ghState.stageKeyByMode[modeStageMapKey] || activeMode.stages[0].stage_key;
    const activeStage = activeMode.stages.find((s) => s.stage_key === wantedStageKey) || activeMode.stages[0];
    const team = activeStage.team;

    const totalCount = entries.length;
    const kirinCount = entries.filter((e) => e.guildGroup === "kirin").length;
    const riftCount = entries.filter((e) => e.guildGroup === "rift").length;
    const defenseCount = entries.filter((e) => e.guildGroup === "defense").length;

    const groupTabs = [
      { id: "all", label: `${ui("guildTabAll")} (${totalCount})` },
      { id: "kirin", label: `${ui("guildTabKirin")} (${kirinCount})` },
      { id: "rift", label: `${ui("guildTabRift")} (${riftCount})` },
      { id: "defense", label: `${ui("guildTabDefense")} (${defenseCount})` },
    ];

    const groupPillsHtml = groupTabs
      .map(
        (gt) =>
          `<button type="button" class="filter-pill ${ghState.groupFilter === gt.id ? "active" : ""}" data-gh-group="${esc(gt.id)}">${esc(
            gt.label
          )}</button>`
      )
      .join("");

    const modeGridColsClass = modes.length <= 2 ? "cols-2" : "cols-3";
    const modeTabsHtml = modes
      .map((m) => {
        const isAct = m.mode_key === activeMode.mode_key;
        return `
        <button type="button" class="secret-mode-card ${isAct ? "active" : ""}" data-gh-mode="${esc(m.mode_key)}">
          <div class="secret-mode-top">
            <span class="tag ${isAct ? "tag-gold" : ""}">${esc(t(m.badge))}</span>
          </div>
          <div class="secret-mode-title">${esc(t(m.title))}</div>
          <div class="secret-mode-sub">${esc(t(m.subtitle))}</div>
        </button>`;
      })
      .join("");

    const stageTabsHtml = activeMode.stages
      .map((st) => {
        const isAct = st.stage_key === activeStage.stage_key;
        return `
        <button type="button" class="secret-stage-pill ${isAct ? "active" : ""}" data-gh-stage="${esc(st.stage_key)}">
          <span class="secret-stage-floor">${esc(t(st.floor_badge))}</span>
          <span class="secret-stage-time mono">${esc(t(st.time_badge))}</span>
        </button>`;
      })
      .join("");

    const slotsHtml = team.members
      .map((m) => {
        const hero = findHeroByCn(m.cn_key);
        const avatarSrc = hero ? hero.avatar_url : m.avatar_url || "";
        const colClasses = [
          "slot-column",
          m.is_green_mark ? "is-green-mark" : "",
          m.is_coop_slot ? "is-coop-slot" : "",
        ]
          .filter(Boolean)
          .join(" ");
        return `
        <article class="${colClasses}">
          <div class="slot-top-bar">
            <span class="slot-index">#${m.slot_num}</span>
            <span class="slot-top-tags">
              ${m.is_coop_slot ? `<span class="tag tag-gold">${esc(ui("kirinCoopTag"))}</span>` : ""}
              ${m.is_green_mark ? `<span class="tag tag-jade">${esc(ui("greenMark"))}</span>` : ""}
            </span>
          </div>
          <div class="slot-hero-box" data-open-cn="${esc(m.cn_key)}" title="${esc(ui("clickHeroHint"))}">
            <img class="slot-hero-avatar" src="${esc(avatarSrc)}" alt="${esc(t(m.name))}" loading="lazy" />
            <div class="slot-hero-name">${esc(t(m.name))}</div>
          </div>
          <div class="slot-soul-dock">
            ${renderSoulMedallionsHtml(m.four_icons, m.two_icons)}
            <div class="slot-soul-label">${esc(t(m.souls))}</div>
          </div>
          <div class="slot-stats-pill">${esc(t(m.stats))}</div>
          <div class="slot-meta-notes">
            <div class="slot-lock-line">${esc(t(m.skill_lock))}</div>
            <div>${esc(t(m.note))}</div>
          </div>
        </article>`;
      })
      .join("");

    const speedParts = [];
    {
      const rawSpd = t(team.speed_axis);
      let cur = "";
      let depth = 0;
      for (let i = 0; i < rawSpd.length; i++) {
        const ch0 = rawSpd[i];
        if (ch0 === "(" || ch0 === "（") depth++;
        else if ((ch0 === ")" || ch0 === "）") && depth > 0) depth--;
        if (ch0 === ">" && depth === 0) {
          if (cur.trim()) speedParts.push(cur.trim());
          cur = "";
        } else {
          cur += ch0;
        }
      }
      if (cur.trim()) speedParts.push(cur.trim());
    }
    const speedChainHtml = speedParts
      .map(
        (seg, i) =>
          `<span class="speed-chain-pill">${esc(seg)}</span>${
            i < speedParts.length - 1 ? `<span class="speed-chain-sep">&gt;</span>` : ""
          }`
      )
      .join("");

    const ch = team.champion_setup;
    const bd = team.bondling_setup;
    const champSkillsHtml = ch
      ? [
          ...(ch.equipped_skills || []).map(
            (sk) => `
            <div class="champ-skill-chip">
              <div class="champ-skill-icon-wrap">
                <img class="champ-skill-icon" src="${esc(sk.icon_url)}" alt="${esc(t(sk.name))}" loading="lazy" />
              </div>
              <div class="champ-skill-copy">
                <span class="champ-skill-name">${esc(t(sk.name))}</span>
                <span class="champ-skill-kind">${esc(t(sk.kind))}</span>
              </div>
            </div>`
          ),
          ch.unequip_skill
            ? `
            <div class="champ-skill-chip is-unequip">
              <div class="champ-skill-icon-wrap">
                <img class="champ-skill-icon" src="${esc(ch.unequip_skill.icon_url)}" alt="${esc(t(ch.unequip_skill.name))}" loading="lazy" />
                <span class="champ-skill-ban">×</span>
              </div>
              <div class="champ-skill-copy">
                <span class="champ-skill-name">${esc(t(ch.unequip_skill.name))}</span>
                <span class="champ-skill-kind">${esc(t(ch.unequip_skill.kind))}</span>
              </div>
            </div>`
            : "",
        ].join("")
      : "";

    const stepsArr = (team.battle_steps && team.battle_steps[STATE.lang]) || [];
    const rulesHtml = (activeRegion.rules || [])
      .map(
        (r, i) => `
        <div class="secret-rule-item">
          <span class="phase-num">${i + 1}</span>
          <div>${esc(t(r))}</div>
        </div>`
      )
      .join("");

    const hasGuildDrive = Boolean(team.drive_id || team.drive_preview_url);
    const embedUrl = hasGuildDrive
      ? team.drive_preview_url || `https://drive.google.com/file/d/${encodeURIComponent(team.drive_id)}/preview`
      : team.bvid
        ? `https://player.bilibili.com/player.html?isOutside=true&bvid=${encodeURIComponent(
            team.bvid
          )}&p=1&high_quality=1&danmaku=0&autoplay=0`
        : "";
    const guildVideoUrl =
      team.orig_bilibili_url ||
      (team.bvid ? `https://www.bilibili.com/video/${team.bvid}` : "") ||
      (team.video_url && !team.video_url.includes("drive.google.com") ? team.video_url : "");
    const authorDisplay = team.author_i18n ? t(team.author_i18n) : team.author || "";

    const estWday = getCurrentEstWeekdayIndex();
    const badgeMeta = getGuildEntryBadgeMeta(activeEntry, estWday);
    let bannerKicker = ui("riftBannerKicker");
    let modeKicker = ui("riftModeKicker");
    let stageKicker = ui("riftStageKicker");
    let rulesTitle = ui("riftRulesTitle");
    let copySummaryLabel = ui("riftCopySummaryBtn");
    let scheduleBadge = cleanScheduleText(getRiftScheduleObj());

    if (activeEntry.guildGroup === "kirin") {
      bannerKicker = activeRegion.kind === "universal" ? ui("kirinUnivBannerKicker") : ui("kirinBannerKicker");
      modeKicker = ui("kirinModeKicker");
      stageKicker = ui("kirinStageKicker");
      rulesTitle = ui("kirinRulesTitle");
      copySummaryLabel = ui("kirinCopySummaryBtn");
      scheduleBadge = cleanScheduleText(getKirinScheduleObj());
    } else if (activeEntry.guildGroup === "defense") {
      bannerKicker = ui("raidDefenseBannerKicker");
      modeKicker = ui("raidModeKicker");
      stageKicker = ui("raidStageKicker");
      rulesTitle = ui("raidRulesTitle");
      copySummaryLabel = ui("raidCopySummaryBtn");
      scheduleBadge = cleanScheduleText(getBossDefenseScheduleObj());
    } else {
      bannerKicker = activeRegion.kind === "ultra" ? ui("riftUltraBannerKicker") : ui("riftBannerKicker");
      modeKicker = ui("riftModeKicker");
      stageKicker = ui("riftStageKicker");
      rulesTitle = ui("riftRulesTitle");
      copySummaryLabel = ui("riftCopySummaryBtn");
      scheduleBadge = cleanScheduleText(getRiftScheduleObj());
    }

    const isRiftView = activeEntry.guildGroup === "rift";
    const riftEntries = entries.filter((e) => e.guildGroup === "rift");

    const renderRiftNodePreviewAvatars = (modeObj) => {
      const sampleStage =
        (modeObj.stages || []).find((s) => s.stage_key === ghState.stageKeyByMode[`${activeEntry.uid}__${modeObj.mode_key}`]) ||
        (modeObj.stages && modeObj.stages[0]);
      const mems = (sampleStage && sampleStage.team && sampleStage.team.members) || [];
      return mems
        .slice(0, 5)
        .map((mem) => {
          const h = findHeroByCn(mem.cn_key);
          const src = h ? h.avatar_url : mem.avatar_url || "";
          return `<img class="rift-node-mini-hero" src="${esc(src)}" alt="${esc(t(mem.name))}" loading="lazy" />`;
        })
        .join("");
    };

    const renderRiftMapNodeCard = (modeObj) => {
      if (!modeObj) return "";
      const isAct = modeObj.mode_key === activeMode.mode_key;
      const rank = modeObj.rift_rank || modeObj.mode_key || "chief";
      const stackImgs =
        rank === "chief"
          ? `<div class="rift-ingame-squares is-chief">
               <span class="rift-vertical-talisman is-chief">${esc(ui("riftTagChiefShort"))}</span>
               <div class="rift-square-slot frame-chief">
                 <img src="${esc(activeRegion.boss_avatar)}" alt="" loading="lazy" />
                 <img class="rift-mask-corner" src="/assets/rift/ingame_mask_chief.png" alt="" loading="lazy" />
               </div>
             </div>`
          : rank === "deputy"
          ? `<div class="rift-ingame-squares is-deputy">
               <span class="rift-vertical-talisman is-deputy">${esc(ui("riftTagDeputyShort"))}</span>
               <div class="rift-square-pair">
                 <div class="rift-square-slot frame-deputy">
                   <img src="/cdn-img/shishen/364.png" alt="" loading="lazy" />
                 </div>
                 <div class="rift-square-slot frame-deputy">
                   <img src="/cdn-img/shishen/345.png" alt="" loading="lazy" />
                   <img class="rift-mask-corner" src="/assets/rift/ingame_mask_deputy.png" alt="" loading="lazy" />
                 </div>
               </div>
             </div>`
          : `<div class="rift-ingame-squares is-elite">
               <span class="rift-vertical-talisman is-elite">${esc(ui("riftTagEliteShort"))}</span>
               <div class="rift-square-trio">
                 <div class="rift-square-slot frame-elite">
                   <img src="/cdn-img/shishen/316.png" alt="" loading="lazy" />
                 </div>
                 <div class="rift-square-slot frame-elite">
                   <img src="/cdn-img/shishen/317.png" alt="" loading="lazy" />
                 </div>
                 <div class="rift-square-slot frame-elite">
                   <img src="/cdn-img/shishen/333.png" alt="" loading="lazy" />
                   <img class="rift-mask-corner" src="/assets/rift/ingame_mask_elite.png" alt="" loading="lazy" />
                 </div>
               </div>
             </div>`;
      return `
        <button type="button" class="rift-node-card rank-${esc(rank)} ${isAct ? "active" : ""}" data-gh-mode="${esc(modeObj.mode_key)}">
          ${stackImgs}
          <div class="rift-node-main">
            <div class="rift-node-badges">
              <span class="tag ${rank === "chief" ? "tag-vermilion" : rank === "deputy" ? "tag-gold" : "tag-jade"}">${esc(t(modeObj.badge))}</span>
              ${modeObj.quota_badge ? `<span class="tag mono">${esc(t(modeObj.quota_badge))}</span>` : ""}
              ${modeObj.hp_badge ? `<span class="rift-node-hp mono">${esc(t(modeObj.hp_badge))}</span>` : ""}
            </div>
            <div class="rift-node-title">${esc(t(modeObj.title))}</div>
            <div class="rift-node-sub">${esc(t(modeObj.subtitle))}</div>
          </div>
          <div class="rift-node-right">
            <div class="rift-node-roster-strip">${renderRiftNodePreviewAvatars(modeObj)}</div>
            <span class="rift-node-cta">${esc(isAct ? ui("riftNodeViewing") : ui("riftNodeClickHint"))}</span>
          </div>
        </button>`;
    };

    const chiefModeObj = isRiftView ? modes.find((m) => m.mode_key === "chief") || modes[0] : null;
    const deputyModeObj = isRiftView ? modes.find((m) => m.mode_key === "deputy") || modes[1] : null;
    const eliteModeObj = isRiftView ? modes.find((m) => m.mode_key === "elite") || modes[2] : null;

    const riftPortalStripHtml = isRiftView
      ? riftEntries
          .map((re) => {
            const rr = re.raw;
            const isPortalAct = re.uid === activeEntry.uid;
            return `
            <button type="button" class="rift-portal-pill ${isPortalAct ? "active" : ""}" data-rift-portal="${esc(re.uid)}">
              <img src="${esc(rr.boss_avatar)}" alt="${esc(t(rr.short_name))}" loading="lazy" />
              <div class="rift-portal-copy">
                <span class="rift-portal-name">${esc(t(rr.short_name))}</span>
                <span class="rift-portal-sub">${esc(rr.totem_owner ? t(rr.totem_owner) : t(rr.est_time))}</span>
              </div>
            </button>`;
          })
          .join("")
      : "";

    const riftInGameBattleMapHtml = isRiftView
      ? `
      <section class="rift-battlemap-panel">
        <div class="rift-map-hud">
          <div style="display:flex;align-items:center;gap:11px;">
            <img class="rift-hud-mode-emblem" src="/assets/icons/rift_boss_icon.png" alt="" loading="lazy" />
            <div>
              <div class="section-kicker" style="margin:0 0 4px;">${esc(ui("riftMapHudKicker"))}</div>
              <div class="rift-map-realm-headline">
                <strong>${esc(t(activeRegion.short_name))}</strong>
                ${activeRegion.totem_owner ? `<span class="tag tag-gold">${esc(t(activeRegion.totem_owner))}</span>` : ""}
                <span class="tag">${esc(t(activeRegion.gimmick_tag))}</span>
              </div>
            </div>
          </div>
          <div class="rift-attempts-hud">
            <span class="rift-attempts-label">${esc(ui("riftAttemptsHudLabel"))}</span>
            <span class="rift-attempt-chip is-chief mono"><img src="/assets/rift/ingame_mask_chief.png" alt="" />${esc(ui("riftAttemptsChief"))}</span>
            <span class="rift-attempt-chip is-deputy mono"><img src="/assets/rift/ingame_mask_deputy.png" alt="" />${esc(ui("riftAttemptsDeputy"))}</span>
            <span class="rift-attempt-chip is-elite mono"><img src="/assets/rift/ingame_mask_elite.png" alt="" />${esc(ui("riftAttemptsElite"))}</span>
          </div>
        </div>

        <div class="rift-portal-strip" role="tablist">${riftPortalStripHtml}</div>

        <div class="rift-pyramid-tree">
          <div class="rift-pyramid-row is-apex">
            ${renderRiftMapNodeCard(chiefModeObj)}
          </div>
          <div class="rift-seal-link">
            <span class="rift-seal-line"></span>
            <span class="rift-seal-pill">${esc(ui("riftSealLinkChief"))}</span>
            <span class="rift-seal-line"></span>
          </div>
          <div class="rift-pyramid-row is-mid">
            ${renderRiftMapNodeCard(deputyModeObj)}
          </div>
          <div class="rift-seal-link">
            <span class="rift-seal-line"></span>
            <span class="rift-seal-pill">${esc(ui("riftSealLinkDeputy"))}</span>
            <span class="rift-seal-line"></span>
          </div>
          <div class="rift-pyramid-row is-base">
            ${renderRiftMapNodeCard(eliteModeObj)}
          </div>
        </div>

        <div class="rift-serpent-footer">
          <span class="rift-vertical-talisman is-minion">${esc(ui("riftTagMinionShort"))}</span>
          <img class="rift-serpent-icon" src="/assets/rift/ingame_serpent.png" alt="" loading="lazy" />
          <div class="rift-serpent-copy">
            <div class="rift-serpent-title">${esc(ui("riftSerpentBarTitle"))}</div>
            <div class="rift-serpent-desc">${esc(ui("riftSerpentBarDesc"))}</div>
          </div>
        </div>
      </section>`
      : `
      <section style="margin-bottom:14px;">
        <div class="section-kicker" style="margin-bottom:8px;">${esc(modeKicker)}</div>
        <div class="secret-mode-grid ${modeGridColsClass}">${modeTabsHtml}</div>
      </section>

      <section class="buff-stepper-panel" style="margin-bottom:14px;">
        <div class="section-kicker" style="margin-bottom:8px;">${esc(stageKicker)}</div>
        <div class="secret-stage-row">${stageTabsHtml}</div>
        <div class="buff-mechanic-banner" style="margin-top:10px;">${esc(t(activeStage.mechanic_note))}</div>
      </section>`;

    const riftFormationTargetCalloutHtml = isRiftView
      ? `
        <div class="rift-target-callout">
          <div class="rift-target-callout-top">
            <img class="rift-target-totem" src="${esc(activeRegion.boss_avatar)}" alt="${esc(t(activeRegion.short_name))}" />
            <div class="rift-target-copy">
              <div class="rift-target-kicker">${esc(ui("riftTargetBannerPrefix"))}</div>
              <div class="rift-target-headline">
                <span>${esc(t(activeMode.title))}</span>
                ${activeMode.quota_badge ? `<span class="tag tag-gold mono">${esc(t(activeMode.quota_badge))}</span>` : ""}
                ${activeMode.hp_badge ? `<span class="tag mono">${esc(t(activeMode.hp_badge))}</span>` : ""}
              </div>
            </div>
          </div>
          <div class="rift-roster-switcher">
            <span class="rift-roster-label">${esc(ui("riftPickRosterLabel"))}</span>
            <div class="secret-stage-row">${stageTabsHtml}</div>
          </div>
          <div class="buff-mechanic-banner" style="margin-top:8px;">${esc(t(activeStage.mechanic_note))}</div>
        </div>`
      : "";

    const bossPortraitAttrs =
      Number(activeRegion.boss_heroid) > 0
        ? `style="cursor:pointer;" data-open-heroid="${activeRegion.boss_heroid}" title="${esc(ui("clickHeroHint"))}"`
        : "";

    container.innerHTML = `
      <section class="secret-zone-selector-panel">
        <div class="secret-selector-toolbar">
          <div>
            <div class="section-kicker" style="margin-bottom:6px;">${esc(ui("guildSelectKicker"))}</div>
            <div class="pill-group" role="group">${groupPillsHtml}</div>
          </div>
          <div class="secret-selector-search-wrap">
            <input
              id="guildUnifiedSearch"
              type="search"
              autocomplete="off"
              class="inline-search secret-dungeon-search"
              placeholder="${esc(ui("guildSearchPlaceholder"))}"
              value="${esc(ghState.q)}"
            />
          </div>
        </div>
        <div id="guildUnifiedGridMount" class="secret-dungeon-grid">
          ${renderGuildHubCardsHtml(entries, activeEntry.uid, ghState)}
        </div>
      </section>

      <section class="secret-hero-banner">
        <div class="secret-hero-left">
          <img
            class="secret-boss-portrait"
            src="${esc(activeRegion.boss_avatar)}"
            alt="${esc(t(activeRegion.short_name))}"
            ${bossPortraitAttrs}
          />
          <div>
            <div style="display:flex;align-items:center;gap:7px;flex-wrap:wrap;margin-bottom:5px;">
              <span class="section-kicker" style="margin:0;">${esc(bannerKicker)}</span>
              ${badgeMeta.isToday ? `<span class="tag tag-jade">${esc(ui("todayTag"))}</span>` : ""}
              <span class="tag ${badgeMeta.groupClass}">${esc(badgeMeta.groupBadge)}</span>
              ${activeRegion.totem_owner ? `<span class="tag tag-gold">${esc(t(activeRegion.totem_owner))}</span>` : ""}
              <span class="tag tag-jade">${esc(ui("raidGlobalBadge"))}</span>
              <span class="tag mono">${esc(scheduleBadge)}</span>
              <span class="tag">${esc(t(activeRegion.gimmick_tag))}</span>
            </div>
            <h2 class="secret-hero-title">${esc(t(activeRegion.title))}</h2>
            <p class="secret-hero-desc">${esc(t(activeRegion.desc))}</p>
          </div>
        </div>
      </section>

      ${riftInGameBattleMapHtml}

      <section class="formation-card" id="guildFormationCardMount">
        ${riftFormationTargetCalloutHtml}
        <div class="formation-header">
          <div>
            <div style="display:flex;align-items:center;gap:7px;flex-wrap:wrap;">
              <span class="tag tag-gold">${esc(t(activeStage.floor_badge))}</span>
              <span class="tag tag-vermilion mono">${esc(t(activeStage.time_badge))}</span>
              <span class="tag tag-jade">${esc(t(team.score_badge))}</span>
            </div>
            <h2 class="formation-title">${esc(cleanTeamTitle(team.title))}</h2>
          </div>
          <div class="formation-actions">
            <button type="button" class="btn" id="btnGuildLoadBuilder">${ICONS.builder}<span>${esc(ui("loadBuilderBtn"))}</span></button>
            <button type="button" class="btn" id="btnGuildCopySummary">${ICONS.copy}<span>${esc(copySummaryLabel)}</span></button>
            ${
              team.lineup_code
                ? `<button type="button" class="btn btn-primary" data-copy="${esc(team.lineup_code)}">${ICONS.copy}<span>${esc(
                    ui("copyCodeBtn")
                  )}</span></button>`
                : ""
            }
          </div>
        </div>

        ${
          guildVideoUrl
            ? `
        <div class="video-showcase-top ${STATE.videoCollapsed ? "is-collapsed" : ""}">
          <div class="video-credit-strip">
            <div class="video-credit-meta">
              ${
                hasGuildDrive
                  ? `<span class="tag tag-jade">${esc(ui("driveVietsubBadge"))}</span>`
                  : ""
              }
              ${
                authorDisplay
                  ? `<span class="video-meta-item">${ICONS.author}<span class="video-meta-label">${esc(
                      ui("authorLabel")
                    )}</span><span class="video-meta-author">${esc(authorDisplay)}</span></span>`
                  : ""
              }
              <span class="video-meta-item">
                ${ICONS.video}
                <span class="video-meta-label">${esc(ui("videoLinkLabel"))}</span>
                <a class="video-direct-link" href="${esc(guildVideoUrl)}" target="_blank" rel="noopener noreferrer">${esc(
              guildVideoUrl
            )}</a>
              </span>
            </div>
            <div class="video-stage-controls">
              <button type="button" class="btn btn-xs" data-copy="${esc(guildVideoUrl)}">${ICONS.copy}<span>${esc(
              ui("copyLinkBtn")
            )}</span></button>
              ${
                !STATE.videoCollapsed
                  ? `<button type="button" class="btn btn-xs" id="btnGuildToggleVideoWide">${ICONS.expand}<span>${esc(
                      STATE.videoWide ? ui("normalVideoBtn") : ui("wideVideoBtn")
                    )}</span></button>`
                  : ""
              }
              <button type="button" class="btn btn-xs" id="btnGuildToggleVideoCollapse"><span>${esc(
                STATE.videoCollapsed ? ui("showVideoBtn") : ui("hideVideoBtn")
              )}</span></button>
              <a class="btn btn-xs btn-primary" href="${esc(guildVideoUrl)}" target="_blank" rel="noopener noreferrer">${
              ICONS.external
            }<span>${esc(ui("watchVideoBtn"))}</span></a>
            </div>
          </div>
          ${
            !STATE.videoCollapsed && embedUrl
              ? `<div class="video-player-stage ${STATE.videoWide ? "is-wide" : ""}">
                  <iframe
                    class="bili-embed-frame"
                    src="${esc(embedUrl)}"
                    scrolling="no"
                    frameborder="0"
                    allow="autoplay; fullscreen; encrypted-media; picture-in-picture"
                    allowfullscreen="true"
                    allow="fullscreen; autoplay; encrypted-media"
                  ></iframe>
                </div>`
              : ""
          }
        </div>`
            : ""
        }

        <div class="formation-slots-scroll">
          <div class="formation-slots-grid" style="--slot-count: ${team.members.length};">${slotsHtml}</div>
        </div>

        <div class="tactical-spec-grid">
          <div class="tactical-left-stack">
            <div class="spec-box">
              <div class="spec-box-title">${ICONS.speed}<span>${esc(ui("speedAxisOnlyTitle"))}</span></div>
              <div class="speed-chain-wrap">${speedChainHtml}</div>
            </div>

            ${
              ch
                ? `
            <div class="spec-box">
              <div class="spec-box-title">${ICONS.shikigami}<span>${esc(ui("championSkillsTitle"))}</span></div>
              <div class="champ-header-row">
                <img class="champ-portrait" src="${esc(ch.avatar_url)}" alt="${esc(t(ch.name))}" loading="lazy" />
                <div>
                  <div class="champ-name">${esc(t(ch.name))}</div>
                  <span class="tag tag-gold" style="margin-top:4px;">${esc(t(ch.role_tag))}</span>
                </div>
              </div>
              <div class="champ-skills-grid">${champSkillsHtml}</div>
            </div>`
                : ""
            }

            ${
              bd
                ? `
            <div class="spec-box">
              <div class="spec-box-title">${ICONS.souls}<span>${esc(ui("bondlingCardTitle"))}</span></div>
              <div class="bondling-row">
                <img src="${esc(bd.icon_url)}" alt="${esc(t(bd.name))}" loading="lazy" />
                <div>
                  <div style="font-size:13.5px;font-weight:700;color:var(--text-primary);">${esc(t(bd.name))}</div>
                  <div style="font-size:12px;color:var(--text-secondary);margin-top:2px;">${esc(t(bd.imprint_note))}</div>
                </div>
              </div>
            </div>`
                : ""
            }
          </div>

          <div class="tactical-left-stack">
            <div class="spec-box">
              <div class="spec-box-title">${ICONS.steps}<span>${esc(ui("phaseStepsTitle"))}</span></div>
              <div class="phase-timeline">
                ${stepsArr
                  .map(
                    (st, idx) => `
                  <div class="phase-step">
                    <span class="phase-num">${idx + 1}</span>
                    <div>${esc(st)}</div>
                  </div>`
                  )
                  .join("")}
              </div>
            </div>

            <div class="spec-box">
              <div class="spec-box-title">${ICONS.speed}<span>${esc(rulesTitle)}</span></div>
              <div class="phase-timeline">${rulesHtml}</div>
            </div>
          </div>
        </div>
      </section>
    `;

    const bindGuildCardButtons = (scope) => {
      scope.querySelectorAll("[data-gh-uid]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const nextUid = btn.dataset.ghUid;
          if (activeEntry.guildGroup === "rift" && nextUid.startsWith("rf__") && activeMode?.mode_key) {
            STATE.guildHubState.modeKeyByUid[nextUid] = STATE.guildHubState.modeKeyByUid[nextUid] || activeMode.mode_key;
          }
          STATE.guildHubState.activeUid = nextUid;
          renderGuildHub(container);
        });
      });
    };

    bindGuildCardButtons(container);

    container.querySelectorAll("[data-rift-portal]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const nextUid = btn.dataset.riftPortal;
        if (activeMode?.mode_key) {
          STATE.guildHubState.modeKeyByUid[nextUid] = activeMode.mode_key;
        }
        STATE.guildHubState.activeUid = nextUid;
        renderGuildHub(container, { keepScroll: true });
      });
    });

    container.querySelectorAll("[data-gh-group]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const nextGroup = btn.dataset.ghGroup;
        STATE.guildHubState.groupFilter = nextGroup;
        if (nextGroup !== "all" && activeEntry.guildGroup !== nextGroup) {
          const firstMatch = entries.find((e) => e.guildGroup === nextGroup);
          if (firstMatch) STATE.guildHubState.activeUid = firstMatch.uid;
        }
        renderGuildHub(container);
      });
    });

    container.querySelector("#guildUnifiedSearch")?.addEventListener("input", (e) => {
      STATE.guildHubState.q = e.target.value;
      const mount = container.querySelector("#guildUnifiedGridMount");
      if (mount) {
        mount.innerHTML = renderGuildHubCardsHtml(entries, activeEntry.uid, STATE.guildHubState);
        bindGuildCardButtons(mount);
      }
    });

    container.querySelectorAll("[data-gh-mode]").forEach((btn) => {
      btn.addEventListener("click", () => {
        STATE.guildHubState.modeKeyByUid[activeEntry.uid] = btn.dataset.ghMode;
        renderGuildHub(container, { keepScroll: true });
      });
    });

    container.querySelectorAll("[data-gh-stage]").forEach((btn) => {
      btn.addEventListener("click", () => {
        STATE.guildHubState.stageKeyByMode[modeStageMapKey] = btn.dataset.ghStage;
        renderGuildHub(container, { keepScroll: true });
      });
    });

    container.querySelector("#btnGuildLoadBuilder")?.addEventListener("click", () => {
      loadEncounterTeamIntoBuilder(team);
    });

    container.querySelector("#btnGuildCopySummary")?.addEventListener("click", () => {
      copyText(buildGuildEntrySummaryText(activeEntry, activeMode, activeStage));
    });

    container.querySelector("#btnGuildToggleVideoWide")?.addEventListener("click", () => {
      STATE.videoWide = !STATE.videoWide;
      renderGuildHub(container, { keepScroll: true });
    });

    container.querySelector("#btnGuildToggleVideoCollapse")?.addEventListener("click", () => {
      STATE.videoCollapsed = !STATE.videoCollapsed;
      renderGuildHub(container, { keepScroll: true });
    });

    bindCommonCardActions(container);

    if (opts.keepScroll) {
      window.scrollTo(0, prevScrollY);
    }
  }

  /* ========================================================================
     View 3: Shikigami & Official Skills Codex (222 Shikigami)
     ======================================================================== */

  function renderHeroCardHtml(h) {
    const collabBadge = h.is_collab
      ? `<span class="rarity-pill rarity-COLLAB">${esc(ui("collabTag"))}</span>`
      : "";
    const tierBadge = h.pve_tier
      ? `<span class="tag tag-gold mono">${esc(formatTierLabel(h.pve_tier))}</span>`
      : h.pvp_tier
      ? `<span class="tag mono">${esc(formatTierLabel(h.pvp_tier))}</span>`
      : "";
    return `
      <article class="hero-card" data-open-heroid="${h.heroid}">
        <div class="hero-card-top">
          <img class="hero-avatar" src="${esc(h.avatar_url)}" alt="${esc(t(h.name))}" loading="lazy" />
          <div class="hero-meta">
            <div class="hero-badges-row">
              <span class="rarity-pill rarity-${esc(h.rarity)}">${esc(h.rarity)}</span>
              ${collabBadge}
              ${tierBadge}
            </div>
            <div class="hero-name">${esc(t(h.name))}</div>
            <div class="hero-role">${esc(t(h.role_label))}</div>
          </div>
        </div>
        <div class="hero-summary">${esc(t(h.summary))}</div>
        <div class="hero-card-foot">
          <span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${esc(h.best_souls ? t(h.best_souls) : ui("viewSkillSheet"))}</span>
          ${ICONS.arrowRight}
        </div>
      </article>`;
  }

  function getRoleLabel(roleKey) {
    if (roleKey === "all") return ui("filterAll");
    const sample = STATE.hub.shikigami.find((h) => h.role === roleKey);
    return sample ? t(sample.role_label) : roleKey;
  }

  function renderShikigami(container) {
    const rarities = ["all", "UR", "SP", "SSR", "SR", "R", "COLLAB"];
    const f = STATE.heroFilter;

    container.innerHTML = `
      <div class="filter-toolbar">
        <div class="pill-group" id="rarityPills">
          ${rarities
            .map(
              (r) =>
                `<button type="button" class="filter-pill ${f.rarity === r ? "active" : ""}" data-rarity="${r}">${esc(
                  r === "all" ? ui("filterAll") : r === "COLLAB" ? ui("collabTag") : r
                )}</button>`
            )
            .join("")}
        </div>
        <div class="pill-group" id="rolePills">
          ${ROLE_KEYS.map(
            (rk) =>
              `<button type="button" class="filter-pill ${f.role === rk ? "active" : ""}" data-role="${rk}">${esc(
                getRoleLabel(rk)
              )}</button>`
          ).join("")}
          <button type="button" class="filter-pill ${f.metaOnly ? "active" : ""}" id="btnToggleMetaOnly">${esc(
            ui("filterMetaOnly")
          )}</button>
        </div>
        <input type="search" id="heroInlineSearch" class="inline-search" value="${esc(f.q)}" placeholder="${esc(
      ui("heroSearchPlaceholder")
    )}" />
      </div>
      <div id="heroGridMount" class="hero-grid"></div>
    `;

    const paintGrid = () => {
      const q = STATE.heroFilter.q.trim().toLowerCase();
      const list = STATE.hub.shikigami.filter((h) => {
        if (STATE.heroFilter.rarity === "COLLAB") {
          if (!h.is_collab) return false;
        } else if (STATE.heroFilter.rarity !== "all" && h.rarity !== STATE.heroFilter.rarity) {
          return false;
        }
        if (STATE.heroFilter.role !== "all" && h.role !== STATE.heroFilter.role) return false;
        if (STATE.heroFilter.metaOnly && !h.is_meta_2026) return false;
        if (q && !matchesHeroQuery(h, q)) return false;
        return true;
      });
      const mount = container.querySelector("#heroGridMount");
      mount.innerHTML = list.length
        ? list.map(renderHeroCardHtml).join("")
        : `<div style="color:var(--text-muted);padding:24px;">${esc(ui("searchEmpty"))}</div>`;
      bindCommonCardActions(mount);
    };

    container.querySelectorAll("[data-rarity]").forEach((b) => {
      b.addEventListener("click", () => {
        STATE.heroFilter.rarity = b.dataset.rarity;
        renderShikigami(container);
      });
    });

    container.querySelectorAll("[data-role]").forEach((b) => {
      b.addEventListener("click", () => {
        STATE.heroFilter.role = b.dataset.role;
        renderShikigami(container);
      });
    });

    container.querySelector("#btnToggleMetaOnly")?.addEventListener("click", () => {
      STATE.heroFilter.metaOnly = !STATE.heroFilter.metaOnly;
      renderShikigami(container);
    });

    container.querySelector("#heroInlineSearch")?.addEventListener("input", (e) => {
      STATE.heroFilter.q = e.target.value;
      paintGrid();
    });

    paintGrid();
  }

  /* ========================================================================
     View 4: Souls, Bondlings & Champions Directory
     ======================================================================== */

  function getSoulCatLabel(cat) {
    if (cat === "all") return ui("filterAll");
    const sample = STATE.hub.souls.find((s) => s.category === cat);
    return sample ? t(sample.category_label) : cat;
  }

  function renderSouls(container) {
    const sf = STATE.soulFilter;
    const subtabs = [
      { id: "souls", label: ui("tabSouls") },
      { id: "bondlings", label: ui("tabBondlings") },
      { id: "champions", label: ui("tabChampions") },
    ];

    let bodyHtml = "";
    if (sf.subtab === "souls") {
      const q = sf.q.trim().toLowerCase();
      const filtered = STATE.hub.souls.filter((s) => {
        if (sf.cat !== "all" && s.category !== sf.cat) return false;
        if (q && !matchesI18nQuery(s.name, q) && !matchesI18nQuery(s.effect_4pc, q)) return false;
        return true;
      });
      bodyHtml = `
        <div class="filter-toolbar">
          <div class="pill-group">
            ${SOUL_CATS.map(
              (c) =>
                `<button type="button" class="filter-pill ${sf.cat === c ? "active" : ""}" data-soul-cat="${c}">${esc(
                  getSoulCatLabel(c)
                )}</button>`
            ).join("")}
          </div>
          <input type="search" id="soulInlineSearch" class="inline-search" value="${esc(sf.q)}" placeholder="${esc(
        ui("soulSearchPlaceholder")
      )}" />
        </div>
        <div class="soul-grid" id="soulCardsMount">
          ${filtered
            .map(
              (s) => `
            <article class="soul-card">
              <img class="soul-card-icon" src="${esc(s.icon_url)}" alt="${esc(t(s.name))}" loading="lazy" />
              <div class="soul-card-body">
                <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;">
                  <span class="soul-card-title">${esc(t(s.name))}</span>
                  <span class="tag ${s.is_boss_soul ? "tag-vermilion" : "tag-gold"}">${esc(t(s.bonus_2pc))}</span>
                </div>
                <div class="soul-card-effect">${esc(t(s.effect_4pc))}</div>
              </div>
            </article>`
            )
            .join("")}
        </div>`;
    } else if (sf.subtab === "bondlings") {
      bodyHtml = `
        <div class="soul-grid">
          ${STATE.hub.bondlings
            .map(
              (b) => `
            <article class="soul-card">
              <img class="soul-card-icon" src="${esc(b.icon_url)}" alt="${esc(t(b.name))}" loading="lazy" />
              <div class="soul-card-body">
                <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;">
                  <span class="soul-card-title">${esc(t(b.name))}</span>
                </div>
                <div style="font-size:12px;font-weight:600;color:var(--accent-gold);">${esc(t(b.usage))}</div>
                <div class="soul-card-effect">${esc(t(b.effect))}</div>
              </div>
            </article>`
            )
            .join("")}
        </div>`;
    } else {
      bodyHtml = `
        <div class="pvp-stack">
          ${STATE.hub.champions
            .map(
              (c) => `
            <article class="pvp-card">
              <div style="display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;margin-bottom:14px;">
                <div class="champ-header-row">
                  ${c.avatar_url ? `<img class="champ-portrait" src="${esc(c.avatar_url)}" alt="${esc(t(c.name))}" loading="lazy" />` : ""}
                  <div>
                    <span class="tag tag-gold">${esc(t(c.role))}</span>
                    <h3 style="margin:5px 0 0;font-size:17px;">${esc(t(c.name))}</h3>
                  </div>
                </div>
                <span class="tag mono">${esc(ui("builderSpeedInput"))}: ${c.spd}</span>
              </div>
              ${
                c.skills && c.skills.length
                  ? `<div class="champ-skills-grid" style="grid-template-columns:repeat(auto-fill,minmax(200px,1fr));margin-bottom:14px;">
                      ${c.skills
                        .map(
                          (sk) => `
                        <div class="champ-skill-chip">
                          <div class="champ-skill-icon-wrap">
                            <img class="champ-skill-icon" src="${esc(sk.icon_url)}" alt="${esc(t(sk.name))}" loading="lazy" />
                          </div>
                          <div class="champ-skill-copy">
                            <span class="champ-skill-name">${esc(t(sk.name))}</span>
                            <span class="champ-skill-kind">${esc(t(sk.kind))}</span>
                          </div>
                        </div>`
                        )
                        .join("")}
                    </div>`
                  : ""
              }
              <div style="display:grid;gap:8px;font-size:13px;color:var(--text-secondary);">
                <div><strong style="color:var(--text-primary);">${esc(ui("activeSkillsLabel"))}:</strong> ${esc(t(c.active))}</div>
                <div><strong style="color:var(--text-primary);">${esc(ui("passiveSkillLabel"))}:</strong> ${esc(t(c.passive))}</div>
                <div><strong style="color:var(--accent-gold);">${esc(ui("tacticalNoteLabel"))}:</strong> ${esc(t(c.warning))}</div>
              </div>
            </article>`
            )
            .join("")}
        </div>`;
    }

    container.innerHTML = `
      <div class="pill-group" style="margin-bottom:16px;">
        ${subtabs
          .map(
            (st) =>
              `<button type="button" class="filter-pill ${sf.subtab === st.id ? "active" : ""}" data-soul-subtab="${st.id}">${esc(
                st.label
              )}</button>`
          )
          .join("")}
      </div>
      ${bodyHtml}
    `;

    container.querySelectorAll("[data-soul-subtab]").forEach((b) => {
      b.addEventListener("click", () => {
        STATE.soulFilter.subtab = b.dataset.soulSubtab;
        renderSouls(container);
      });
    });

    container.querySelectorAll("[data-soul-cat]").forEach((b) => {
      b.addEventListener("click", () => {
        STATE.soulFilter.cat = b.dataset.soulCat;
        renderSouls(container);
      });
    });

    container.querySelector("#soulInlineSearch")?.addEventListener("input", (e) => {
      STATE.soulFilter.q = e.target.value;
      renderSouls(container);
      const inp = container.querySelector("#soulInlineSearch");
      if (inp) {
        inp.focus();
        inp.setSelectionRange(inp.value.length, inp.value.length);
      }
    });
  }

  /* ========================================================================
     View 5: PvP Celebrity 3000+, Draft Duel Book & Demon Duel Synergies
     ======================================================================== */

  function renderPvp(container) {
    const pf = STATE.pvpFilter;
    const subtabs = [
      { id: "duel", label: ui("pvpTabDuel") },
      { id: "draft", label: ui("pvpTabDraft") },
      { id: "demon", label: ui("pvpTabDemon") },
    ];

    let contentHtml = "";
    if (pf.subtab === "duel") {
      contentHtml = `
        <div class="pvp-stack">
          ${STATE.hub.pvp_archetypes
            .map(
              (arch) => `
            <article class="pvp-card">
              <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:14px;flex-wrap:wrap;">
                <div>
                  <div style="display:flex;align-items:center;gap:7px;flex-wrap:wrap;">
                    <span class="tag tag-gold">${esc(t(arch.badge))}</span>
                    ${arch.drive_id ? `<span class="tag tag-jade">${esc(ui("driveVietsubBadge"))}</span>` : ""}
                  </div>
                  <h3 style="margin:7px 0 4px;font-size:17px;">${esc(t(arch.title))}</h3>
                  <div style="font-size:12.5px;color:var(--text-muted);">${esc(t(arch.style))}</div>
                </div>
                <a class="btn btn-primary" href="${esc(
                  arch.orig_bilibili_url || (arch.video_bvid ? `https://www.bilibili.com/video/${arch.video_bvid}` : arch.video_url)
                )}" target="_blank" rel="noopener noreferrer">${ICONS.external}<span>${esc(ui("watchVideoBtn"))}</span></a>
              </div>
              <p style="margin:12px 0 0;font-size:13px;color:var(--text-secondary);">${esc(t(arch.summary))}</p>
              ${
                arch.drive_id || arch.drive_preview_url
                  ? `<div class="video-player-stage" style="margin-top:12px;">
                       <iframe
                         class="bili-embed-frame"
                         src="${esc(arch.drive_preview_url || `https://drive.google.com/file/d/${encodeURIComponent(arch.drive_id)}/preview`)}"
                         scrolling="no"
                         frameborder="0"
                         allow="autoplay; fullscreen; encrypted-media; picture-in-picture"
                         allowfullscreen="true"
                         loading="lazy"
                       ></iframe>
                     </div>`
                  : ""
              }
              <div class="pvp-units-grid">
                ${arch.units
                  .map((u) => {
                    const hero = findHeroByCn(u.cn_key);
                    return `
                    <div class="slot-column" style="padding:12px;" data-open-cn="${esc(u.cn_key)}">
                      <div class="slot-hero-box">
                        ${
                          hero
                            ? `<img class="slot-hero-avatar" style="width:54px;height:54px;" src="${esc(hero.avatar_url)}" alt="${esc(
                                t(u.name)
                              )}" loading="lazy" />`
                            : ""
                        }
                        <div class="slot-hero-name" style="font-size:12.8px;">${esc(t(u.name))}</div>
                      </div>
                      <div class="slot-soul-label" style="text-align:center;">${esc(t(u.souls))}</div>
                      <div class="slot-stats-pill">${esc(t(u.stats))}</div>
                    </div>`;
                  })
                  .join("")}
              </div>
            </article>`
            )
            .join("")}
        </div>`;
    } else if (pf.subtab === "draft") {
      const tiers = ["all", "T0+", "T0", "T1", "T2_TRAP"];
      const list = STATE.hub.draft_duel.filter((d) => {
        if (pf.tier !== "all" && d.tier !== pf.tier) return false;
        return true;
      });
      contentHtml = `
        <div class="filter-toolbar">
          <div class="pill-group">
            ${tiers
              .map(
                (tr) =>
                  `<button type="button" class="filter-pill ${pf.tier === tr ? "active" : ""}" data-draft-tier="${tr}">${esc(
                    tr === "all" ? ui("filterAll") : formatTierLabel(tr)
                  )}</button>`
              )
              .join("")}
          </div>
        </div>
        <div class="soul-grid">
          ${list
            .map((d) => {
              const hero = findHeroByCn(d.cn_key);
              return `
              <article class="soul-card" style="cursor:pointer;" data-open-cn="${esc(d.cn_key)}">
                ${
                  hero
                    ? `<img class="hero-avatar" src="${esc(hero.avatar_url)}" alt="${esc(t(d.name))}" loading="lazy" />`
                    : ""
                }
                <div class="soul-card-body">
                  <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
                    <span class="rarity-pill rarity-${esc(d.rarity)}">${esc(d.rarity)}</span>
                    <span class="tag ${d.is_trap ? "tag-vermilion" : "tag-gold"}">${esc(formatTierLabel(d.tier))}</span>
                  </div>
                  <div class="soul-card-title">${esc(t(d.name))}</div>
                  ${d.best_souls ? `<div style="font-size:11.8px;color:var(--accent-gold);">${esc(t(d.best_souls))}</div>` : ""}
                  <div class="soul-card-effect">${esc(t(d.analysis))}</div>
                </div>
              </article>`;
            })
            .join("")}
        </div>`;
    } else {
      contentHtml = `
        <div class="pvp-stack">
          ${STATE.hub.demon_duel
            .map(
              (syn) => `
            <article class="pvp-card">
              <h3 style="margin:0 0 12px;font-size:16.5px;">${esc(t(syn.title))}</h3>
              <div class="hero-grid">
                ${syn.units
                  .map((u) => {
                    const hero = findHeroByCn(u.cn_key);
                    return `
                    <div class="slot-column" style="padding:12px;" data-open-cn="${esc(u.cn_key)}">
                      <div style="display:flex;align-items:center;justify-content:space-between;gap:6px;">
                        <span class="tag mono">${u.cost} ${esc(ui("goldCostUnit"))}</span>
                        ${u.is_core ? `<span class="tag tag-gold">${esc(ui("coreUnitTag"))}</span>` : `<span class="tag">${esc(t(u.row))}</span>`}
                      </div>
                      <div style="display:flex;align-items:center;gap:10px;">
                        ${
                          hero
                            ? `<img class="hero-avatar" style="width:42px;height:42px;" src="${esc(hero.avatar_url)}" alt="${esc(
                                t(u.name)
                              )}" loading="lazy" />`
                            : ""
                        }
                        <div>
                          <div style="font-weight:700;font-size:13px;">${esc(t(u.name))}</div>
                          <div style="font-size:11.5px;color:var(--accent-gold);">${esc(t(u.souls))}</div>
                        </div>
                      </div>
                    </div>`;
                  })
                  .join("")}
              </div>
            </article>`
            )
            .join("")}
        </div>`;
    }

    container.innerHTML = `
      <div class="pill-group" style="margin-bottom:16px;">
        ${subtabs
          .map(
            (st) =>
              `<button type="button" class="filter-pill ${pf.subtab === st.id ? "active" : ""}" data-pvp-subtab="${st.id}">${esc(
                st.label
              )}</button>`
          )
          .join("")}
      </div>
      ${contentHtml}
    `;

    container.querySelectorAll("[data-pvp-subtab]").forEach((b) => {
      b.addEventListener("click", () => {
        STATE.pvpFilter.subtab = b.dataset.pvpSubtab;
        renderPvp(container);
      });
    });

    container.querySelectorAll("[data-draft-tier]").forEach((b) => {
      b.addEventListener("click", () => {
        STATE.pvpFilter.tier = b.dataset.draftTier;
        renderPvp(container);
      });
    });

    bindCommonCardActions(container);
  }

  /* ========================================================================
     View 6: Interactive Team Builder & Live Turn-Order Speed Simulator
     ======================================================================== */

  function extractEstimatedMemberSpd(member, team, idx, totalSlots) {
    const noteVi = (member.note && (member.note.vi || member.note.en)) || "";
    const rangeMatch = noteVi.match(/(?:Tốc|SPD)[^0-9<>]*(\d{2,3}(?:\.\d+)?)\s*[-~]\s*(\d{2,3}(?:\.\d+)?)/i);
    if (rangeMatch) {
      return Math.round(( parseFloat(rangeMatch[1]) + parseFloat(rangeMatch[2]) ) / 2);
    }
    const gtMatch = noteVi.match(/(?:Tốc|SPD)\s*>\s*(\d{2,3})/i);
    if (gtMatch) {
      return Number(gtMatch[1]) + 3;
    }
    const ltMatch = noteVi.match(/(?:Tốc|SPD)\s*<\s*(\d{2,3})/i);
    if (ltMatch) {
      return Number(ltMatch[1]) - 4;
    }
    const exactMatch = noteVi.match(/(?:Tốc|SPD)[^0-9]*(\d{3})/i);
    if (exactMatch) {
      return Number(exactMatch[1]);
    }
    return Math.max(115, 190 - idx * Math.floor(68 / Math.max(1, totalSlots - 1)));
  }

  function loadEncounterTeamIntoBuilder(team) {
    const members = (team.members || []).slice(0, 6);
    if (!members.length) return;
    const newSlots = members.map((m, idx) => {
      const hero = findHeroByCn(m.cn_key) || STATE.hub.shikigami[idx];
      const primarySoulPart = t(m.souls).split("+")[0].split("/")[0].trim().toLowerCase();
      const soulMatch =
        STATE.hub.souls.find((s) => t(s.name).toLowerCase() === primarySoulPart) ||
        STATE.hub.souls.find((s) => t(m.souls).toLowerCase().includes(t(s.name).toLowerCase())) ||
        STATE.hub.souls[0];
      return {
        heroid: hero.heroid,
        soulId: soulMatch.soul_id,
        spd: extractEstimatedMemberSpd(m, team, idx, members.length),
      };
    });
    STATE.builderSlots = newSlots;
    if (team.champion_setup && typeof team.champion_setup.spd === "number") {
      STATE.builderOnmyojiSpd = team.champion_setup.spd;
    } else if (team.champion_setup && team.champion_setup.key === "seimei") {
      STATE.builderOnmyojiSpd = 128;
    } else {
      STATE.builderOnmyojiSpd = 142;
    }
    showToast(ui("toastLoadedBuilder"));
    setView("builder");
  }

  function renderBuilder(container) {
    const presets = [];
    STATE.hub.encounter_bosses.forEach((b) => {
      if (b.is_ultra) {
        b.buff_steps.forEach((bs) => {
          if (bs.teams[0]) {
            presets.push({
              id: `${b.boss_key}__${bs.buff_key}`,
              label: `${t(b.name)} — ${t(bs.name)}`,
              team: bs.teams[0],
            });
          }
        });
      } else if (b.normal_teams[0]) {
        presets.push({
          id: `${b.boss_key}__normal`,
          label: t(b.name),
          team: b.normal_teams[0],
        });
      }
    });
    getKirinRegionsList().forEach((r) => {
      (r.modes || []).forEach((m) => {
        (m.stages || []).forEach((st) => {
          presets.push({
            id: `kr__${r.key}__${st.stage_key}`,
            label: `[${ui("modeKirin")} - ${t(r.short_name)}] ${t(st.floor_badge)} — ${t(m.badge)}`,
            team: st.team,
          });
        });
      });
    });
    getRiftRegionsList().forEach((r) => {
      (r.modes || []).forEach((m) => {
        (m.stages || []).forEach((st) => {
          presets.push({
            id: `rf__${r.key}__${st.stage_key}`,
            label: `[${ui("modeRift")} - ${t(r.short_name)}] ${t(st.floor_badge)} — ${t(m.badge)}`,
            team: st.team,
          });
        });
      });
    });
    getSecretZonesList().forEach((z) => {
      const zKindLabel = z.kind === "blitz" ? ui("secretTagBlitz") : ui("secretTagSpeed");
      (z.modes || []).forEach((m) => {
        (m.stages || []).forEach((st) => {
          presets.push({
            id: `sz__${z.key}__${st.stage_key}`,
            label: `[${zKindLabel} - ${t(z.short_name)}] ${t(st.floor_badge)} — ${t(m.badge)}`,
            team: st.team,
          });
        });
      });
    });

    const isSix = STATE.builderSlots.length === 6;
    const heroOptions = STATE.hub.shikigami
      .map((h) => ({ id: h.heroid, label: `${t(h.name)} (${h.rarity})` }));
    const soulOptions = STATE.hub.souls.map((s) => ({ id: s.soul_id, label: t(s.name) }));

    container.innerHTML = `
      <div class="section-header">
        <div>
          <div class="section-kicker">${esc(ui("builderKicker"))}</div>
          <h2 class="section-title">${esc(ui("builderTitle"))}</h2>
        </div>
        <button type="button" class="btn btn-primary" id="btnExportBuildSheet">
          ${ICONS.copy}
          <span>${esc(ui("builderExportBtn"))}</span>
        </button>
      </div>

      <div class="filter-toolbar">
        <div class="pill-group" role="group">
          <button type="button" class="filter-pill ${!isSix ? "active" : ""}" data-builder-size="5">${esc(ui("builderSize5Btn"))}</button>
          <button type="button" class="filter-pill ${isSix ? "active" : ""}" data-builder-size="6">${esc(ui("builderSize6Btn"))}</button>
        </div>

        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;flex:1;justify-content:flex-end;">
          <span style="font-size:12.5px;font-weight:600;color:var(--text-secondary);">${esc(ui("builderLoadPresetLabel"))}</span>
          <select id="builderPresetSelect" class="builder-select" style="max-width:340px;">
            <option value="">${esc(ui("builderSelectPreset"))}</option>
            ${presets.map((p) => `<option value="${esc(p.id)}">${esc(p.label)}</option>`).join("")}
          </select>
          <div style="display:flex;align-items:center;gap:8px;">
            <span style="font-size:12.5px;color:var(--text-secondary);white-space:nowrap;">${esc(ui("builderOnmyojiName"))}:</span>
            <input type="number" id="builderOnmSpd" class="builder-input mono" style="width:82px;" min="100" max="300" value="${STATE.builderOnmyojiSpd}" />
          </div>
        </div>
      </div>

      <div class="builder-grid ${isSix ? "slots-6" : "slots-5"}">
        ${STATE.builderSlots
          .map((sl, idx) => {
            const hero = findHeroById(sl.heroid) || STATE.hub.shikigami[0];
            return `
            <div class="builder-slot">
              <div style="display:flex;align-items:center;justify-content:space-between;">
                <span class="slot-index">${esc(ui("builderSlotPrefix"))} #${idx + 1}</span>
                <img class="hero-avatar" style="width:38px;height:38px;cursor:pointer;" src="${esc(hero.avatar_url)}" alt="" data-open-heroid="${hero.heroid}" />
              </div>
              <select class="builder-select" data-slot-hero="${idx}">
                ${heroOptions
                  .map((o) => `<option value="${o.id}" ${Number(o.id) === Number(sl.heroid) ? "selected" : ""}>${esc(o.label)}</option>`)
                  .join("")}
              </select>
              <select class="builder-select" data-slot-soul="${idx}">
                ${soulOptions
                  .map((o) => `<option value="${o.id}" ${Number(o.id) === Number(sl.soulId) ? "selected" : ""}>${esc(o.label)}</option>`)
                  .join("")}
              </select>
              <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;">
                <span style="font-size:12px;color:var(--text-muted);">${esc(ui("builderSpeedInput"))}</span>
                <input type="number" class="builder-input mono" style="width:100px;" min="90" max="320" value="${sl.spd}" data-slot-spd="${idx}" />
              </div>
            </div>`;
          })
          .join("")}
      </div>

      <div class="section-kicker" style="margin-bottom:8px;">${esc(ui("speedTimelineTitle"))}</div>
      <div id="speedRibbonMount" class="speed-ribbon"></div>
    `;

    const paintRibbon = () => {
      const entries = STATE.builderSlots.map((sl) => {
        const h = findHeroById(sl.heroid) || STATE.hub.shikigami[0];
        return { name: t(h.name), spd: Number(sl.spd) || 100, avatar: h.avatar_url };
      });
      entries.push({ name: ui("builderOnmyojiName"), spd: Number(STATE.builderOnmyojiSpd) || 128, avatar: "" });
      entries.sort((a, b) => b.spd - a.spd);

      container.querySelector("#speedRibbonMount").innerHTML = entries
        .map(
          (e, i) => `
          <div class="speed-node">
            ${e.avatar ? `<img src="${esc(e.avatar)}" alt="" />` : ""}
            <span style="font-weight:600;font-size:12.5px;">${esc(e.name)}</span>
            <span class="tag tag-gold mono">${e.spd}</span>
          </div>
          ${i < entries.length - 1 ? `<span class="mono" style="color:var(--text-muted);">&gt;</span>` : ""}`
        )
        .join("");
    };

    container.querySelectorAll("[data-builder-size]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const targetLen = Number(btn.dataset.builderSize);
        if (targetLen === 5 && STATE.builderSlots.length > 5) {
          STATE.builderExtraSlot = STATE.builderSlots[5];
          STATE.builderSlots = STATE.builderSlots.slice(0, 5);
          renderBuilder(container);
        } else if (targetLen === 6 && STATE.builderSlots.length < 6) {
          const sixth = STATE.builderExtraSlot || { heroid: 251, soulId: 300048, spd: 131 };
          STATE.builderSlots = [...STATE.builderSlots, { ...sixth }];
          renderBuilder(container);
        }
      });
    });

    container.querySelector("#builderPresetSelect")?.addEventListener("change", (e) => {
      const found = presets.find((p) => p.id === e.target.value);
      if (found) loadEncounterTeamIntoBuilder(found.team);
    });

    container.querySelector("#builderOnmSpd")?.addEventListener("input", (e) => {
      STATE.builderOnmyojiSpd = Number(e.target.value) || 128;
      paintRibbon();
    });

    container.querySelectorAll("[data-slot-hero]").forEach((sel) => {
      sel.addEventListener("change", () => {
        const idx = Number(sel.dataset.slotHero);
        STATE.builderSlots[idx].heroid = Number(sel.value);
        renderBuilder(container);
      });
    });

    container.querySelectorAll("[data-slot-soul]").forEach((sel) => {
      sel.addEventListener("change", () => {
        const idx = Number(sel.dataset.slotSoul);
        STATE.builderSlots[idx].soulId = Number(sel.value);
      });
    });

    container.querySelectorAll("[data-slot-spd]").forEach((inp) => {
      inp.addEventListener("input", () => {
        const idx = Number(inp.dataset.slotSpd);
        STATE.builderSlots[idx].spd = Number(inp.value) || 100;
        paintRibbon();
      });
    });

    container.querySelector("#btnExportBuildSheet")?.addEventListener("click", () => {
      const lines = STATE.builderSlots.map((sl, i) => {
        const h = findHeroById(sl.heroid) || STATE.hub.shikigami[0];
        const s = STATE.hub.souls.find((x) => Number(x.soul_id) === Number(sl.soulId)) || STATE.hub.souls[0];
        return `#${i + 1} ${t(h.name)} — ${t(s.name)} (${ui("builderSpeedInput")}: ${sl.spd})`;
      });
      copyText(lines.join("\n"));
    });

    paintRibbon();
    bindCommonCardActions(container);
  }

  /* ========================================================================
     Slide-Over Character & Official Skill Sheet Drawer (100% Pure Language)
     ======================================================================== */

  async function openHeroDrawer(heroid) {
    const hero = findHeroById(heroid);
    if (!hero) return;
    STATE.activeDrawerHeroId = hero.heroid;
    STATE.dossierAwakeMode = "post";
    const overlay = document.getElementById("heroDrawerOverlay");
    overlay.hidden = false;
    document.body.style.overflow = "hidden";
    renderDrawerContent(hero);
    const dBody = document.getElementById("drawerBody");
    if (dBody) dBody.scrollTop = 0;

    if (!hero.skills || !hero.skills.length) {
      try {
        const res = await fetch(`/api/hero/${hero.heroid}`);
        const data = await res.json();
        if (data && Array.isArray(data.skills) && data.skills.length) {
          hero.skills = data.skills;
          if (STATE.activeDrawerHeroId === hero.heroid) {
            renderDrawerContent(hero);
          }
        }
      } catch {
        /* ignore network errors */
      }
    }
  }

  function renderDrawerContent(hero) {
    const body = document.getElementById("drawerBody");
    if (!body) return;

    const awk = hero.awakening || { can_awake: false };
    const isPre = Boolean(awk.can_awake && STATE.dossierAwakeMode === "pre");
    const bonds = hero.bonds || {};

    // 1. Awakening Mode Toggle or Ascended Badge
    const awakeSwitchHtml = awk.can_awake
      ? `
      <div class="awake-mode-switch" role="group">
        <button type="button" class="awake-switch-btn ${!isPre ? "active" : ""}" data-set-awake="post">${esc(ui("postAwakeBtn"))}</button>
        <button type="button" class="awake-switch-btn ${isPre ? "active" : ""}" data-set-awake="pre">${esc(ui("preAwakeBtn"))}</button>
      </div>`
      : `<span class="tag tag-gold">${esc(ui("ascendedBadge"))}</span>`;

    // 2. Base Stats Pre vs Post-Awakening Table
    const preS = awk.pre_stats || {};
    const postS = awk.post_stats || {};
    const preG = awk.pre_grades || {};
    const postG = awk.post_grades || {};

    const fmtNum = (n) => Number(n || 0).toLocaleString("en-US");
    const renderGrade = (g) => (g ? `<span class="stat-grade-pill grade-${esc(g)}">${esc(g)}</span>` : "");

    const statRows = [
      { label: ui("statAtk"), preVal: fmtNum(preS.atk), postVal: fmtNum(postS.atk), preGr: preG.atk, postGr: postG.atk, diff: (postS.atk || 0) - (preS.atk || 0), suffix: "" },
      { label: ui("statHp"), preVal: fmtNum(preS.hp), postVal: fmtNum(postS.hp), preGr: preG.hp, postGr: postG.hp, diff: (postS.hp || 0) - (preS.hp || 0), suffix: "" },
      { label: ui("statDef"), preVal: fmtNum(preS.def), postVal: fmtNum(postS.def), preGr: preG.def, postGr: postG.def, diff: (postS.def || 0) - (preS.def || 0), suffix: "" },
      { label: ui("statSpd"), preVal: fmtNum(preS.spd), postVal: fmtNum(postS.spd), preGr: preG.spd, postGr: postG.spd, diff: (postS.spd || 0) - (preS.spd || 0), suffix: "" },
      { label: ui("statCrit"), preVal: preS.crit || "0%", postVal: postS.crit || "0%", preGr: preG.crit, postGr: postG.crit, diff: (postS.crit_num || 0) - (preS.crit_num || 0), suffix: "%" },
      { label: ui("statCritDmg"), preVal: preS.crit_dmg || "150%", postVal: postS.crit_dmg || "150%", preGr: "", postGr: "", diff: (postS.crit_dmg_num || 150) - (preS.crit_dmg_num || 150), suffix: "%" },
      { label: ui("statEffHit"), preVal: preS.eff_hit || "0%", postVal: postS.eff_hit || "0%", preGr: "", postGr: "", diff: (postS.eff_hit_num || 0) - (preS.eff_hit_num || 0), suffix: "%" },
      { label: ui("statEffRes"), preVal: preS.eff_res || "0%", postVal: postS.eff_res || "0%", preGr: "", postGr: "", diff: (postS.eff_res_num || 0) - (preS.eff_res_num || 0), suffix: "%" },
    ];

    const statsTableHtml = awk.can_awake
      ? `
      <table class="awake-stats-table mono">
        <thead>
          <tr>
            <th>${esc(ui("statColName"))}</th>
            <th class="is-num ${isPre ? "col-active" : ""}">${esc(ui("statColPre"))}</th>
            <th class="is-num ${!isPre ? "col-active" : ""}">${esc(ui("statColPost"))}</th>
          </tr>
        </thead>
        <tbody>
          ${statRows
            .map((r) => {
              const deltaHtml = r.diff > 0 ? `<span class="stat-delta-pos">+${r.suffix ? r.diff + r.suffix : fmtNum(r.diff)}</span>` : "";
              return `
              <tr>
                <td style="font-family:inherit;font-weight:600;color:var(--text-secondary);">${esc(r.label)}</td>
                <td class="is-num ${isPre ? "col-active" : ""}">${renderGrade(r.preGr)}<span>${esc(r.preVal)}</span></td>
                <td class="is-num ${!isPre ? "col-active" : ""}">${renderGrade(r.postGr)}<span>${esc(r.postVal)}</span>${deltaHtml}</td>
              </tr>`;
            })
            .join("")}
        </tbody>
      </table>`
      : `
      <table class="awake-stats-table mono">
        <thead>
          <tr>
            <th>${esc(ui("statColName"))}</th>
            <th class="is-num col-active">${esc(ui("statColValue"))}</th>
          </tr>
        </thead>
        <tbody>
          ${statRows
            .map(
              (r) => `
            <tr>
              <td style="font-family:inherit;font-weight:600;color:var(--text-secondary);">${esc(r.label)}</td>
              <td class="is-num col-active">${renderGrade(r.postGr)}<span>${esc(r.postVal)}</span></td>
            </tr>`
            )
            .join("")}
        </tbody>
      </table>`;

    const matsHtml =
      awk.materials && awk.materials.length
        ? `
        <div>
          <div style="font-size:11px;font-weight:700;color:var(--text-muted);text-transform:uppercase;letter-spacing:0.06em;margin-bottom:6px;">${esc(
            ui("awakeMatsLabel")
          )}</div>
          <div class="awake-mats-grid">
            ${awk.materials
              .map(
                (m) => `
              <div class="awake-mat-chip">
                <span style="display:inline-flex;align-items:center;gap:7px;min-width:0;">
                  <span class="mat-elem-dot mat-elem-${esc(m.element)}"></span>
                  <span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${esc(t(m.name))}</span>
                </span>
                <span class="mono" style="font-weight:700;color:var(--accent-gold);">×${m.count}</span>
              </div>`
              )
              .join("")}
          </div>
        </div>`
        : "";

    // 3. Skills Panel (Dynamic Pre-Awakened vs Post-Awakened state!)
    let skillsHtml = "";
    if (!hero.skills || !hero.skills.length) {
      skillsHtml = `<div style="color:var(--text-muted);font-size:13px;">${esc(ui("loadingSkills"))}</div>`;
    } else {
      skillsHtml = hero.skills
        .map((sk) => {
          const isUnlockedOnly = sk.awake_mode === "unlocked";
          const isEnhanced = sk.awake_mode === "enhanced";
          const lockedInPre = isPre && isUnlockedOnly;

          let awakeBadge = "";
          if (isEnhanced) {
            awakeBadge = `<span class="tag tag-gold">${esc(ui("awakeEnhancedBadge"))}</span>`;
          } else if (isUnlockedOnly) {
            awakeBadge = `<span class="tag tag-vermilion">${esc(ui("awakeUnlockedBadge"))}</span>`;
          }

          const descObj = isPre && sk.detail_pre ? sk.detail_pre : sk.detail;
          const descText = lockedInPre ? ui("awakeLockedHint") : t(descObj) || t(sk.summary);

          const rawUps = isPre && sk.upgrades_pre ? sk.upgrades_pre : sk.upgrades;
          const ups = (!lockedInPre && rawUps && rawUps[STATE.lang]) || [];

          const extrasSource = lockedInPre ? [] : isPre && Array.isArray(sk.extra_skills_pre) ? sk.extra_skills_pre : sk.extra_skills || [];
          const extraHtml = extrasSource
            .map(
              (ex) => `
              <div style="padding:10px 12px;border-radius:9px;background:var(--bg-surface);border:1px solid var(--border-subtle);font-size:12.2px;display:flex;gap:10px;align-items:flex-start;">
                ${
                  ex.icon_url
                    ? `<img src="${esc(ex.icon_url)}" alt="" style="width:32px;height:32px;border-radius:7px;border:1px solid var(--border-accent);flex-shrink:0;" onerror="this.style.display='none'" />`
                    : ""
                }
                <div style="min-width:0;flex:1;">
                  <div style="font-weight:700;color:var(--accent-gold);margin-bottom:3px;">${esc(t(ex.name))}</div>
                  <div style="color:var(--text-secondary);line-height:1.55;">${esc(t(ex.desc))}</div>
                </div>
              </div>`
            )
            .join("");

          const orbLabel = sk.orb_cost > 0 ? `${sk.orb_cost} ${ui("orbUnit")}` : `0 ${ui("orbUnit")}`;

          return `
          <article class="skill-card ${lockedInPre ? "is-awake-locked" : ""}">
            <div class="skill-head">
              <div class="skill-head-left" style="flex-wrap:wrap;">
                <img class="skill-icon" src="${esc(sk.icon_url)}" alt="${esc(t(sk.name))}" loading="lazy" />
                <div style="display:flex;align-items:center;gap:7px;flex-wrap:wrap;">
                  <span class="skill-name">${esc(t(sk.name))}</span>
                  ${awakeBadge}
                </div>
              </div>
              <span class="tag tag-gold mono">${esc(orbLabel)}</span>
            </div>
            <div class="skill-desc">${esc(descText)}</div>
            ${
              ups.length
                ? `<ul class="skill-upgrades">${ups.map((u) => `<li>${esc(u)}</li>`).join("")}</ul>`
                : ""
            }
            ${extraHtml}
          </article>`;
        })
        .join("");
    }

    // 4. Comprehensive Bond & Synergy Panel
    const soulIconsHtml = (bonds.soul_icons || [])
      .map((u) => `<img src="${esc(u)}" alt="" loading="lazy" />`)
      .join("");

    const demonBondHtml = bonds.demon_duel
      ? `
      <div class="bond-loadout-box">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;">
          <span style="font-size:11.5px;font-weight:700;color:var(--text-secondary);">${esc(ui("bondDemonLabel"))}</span>
          <span class="tag mono">${bonds.demon_duel.cost} ${esc(ui("goldCostUnit"))} • ${esc(t(bonds.demon_duel.row))}</span>
        </div>
        <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
          ${(bonds.demon_duel.traits || [])
            .map((tr) => `<button type="button" class="tag tag-gold" style="cursor:pointer;" data-jump-demon="1">${esc(t(tr))}</button>`)
            .join("")}
        </div>
      </div>`
      : "";

    const partnersHtml =
      bonds.partners && bonds.partners.length
        ? `
        <div>
          <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
            <span style="font-size:11.5px;font-weight:700;color:var(--text-secondary);">${esc(ui("bondPartnersLabel"))}</span>
            ${bonds.group_title ? `<span class="tag tag-jade">${esc(t(bonds.group_title))}</span>` : ""}
          </div>
          <div class="bond-partners-grid">
            ${bonds.partners
              .map(
                (p) => `
              <button type="button" class="bond-partner-btn" data-switch-heroid="${p.heroid}">
                <img src="${esc(p.avatar_url)}" alt="${esc(t(p.name))}" loading="lazy" />
                <div style="display:flex;align-items:center;gap:3px;">
                  <span class="rarity-pill rarity-${esc(p.rarity)}" style="font-size:9.5px;padding:0 4px;">${esc(p.rarity)}</span>
                  ${p.is_collab ? `<span class="rarity-pill rarity-COLLAB" style="font-size:9.5px;padding:0 4px;">${esc(ui("collabTag"))}</span>` : ""}
                </div>
                <span class="bond-partner-name">${esc(t(p.name))}</span>
              </button>`
              )
              .join("")}
          </div>
        </div>`
        : "";

    const encTeamsHtml =
      hero.encounter_teams && hero.encounter_teams.length
        ? `
        <div>
          <div style="font-size:11.5px;font-weight:700;color:var(--text-secondary);margin-bottom:7px;">${esc(ui("featuredBossTeams"))}</div>
          <div style="display:flex;flex-direction:column;gap:6px;">
            ${hero.encounter_teams
              .map(
                (et) => `
              <button type="button" class="btn" style="justify-content:space-between;height:auto;padding:8px 11px;" data-jump-boss="${esc(
                et.boss_key
              )}" data-jump-buff="${esc(et.buff_key)}">
                <span style="text-align:left;">
                  <strong>${esc(t(et.boss_name))}</strong> • ${esc(t(et.buff_name))}
                  <span style="display:block;font-size:11.3px;color:var(--text-muted);font-weight:400;">${esc(t(et.souls))} (${esc(
                  t(et.stats)
                )})</span>
                </span>
                ${ICONS.arrowRight}
              </button>`
              )
              .join("")}
          </div>
        </div>`
        : "";

    const guildMatches = [];
    const estWdayForDrawer = getCurrentEstWeekdayIndex();
    getAllGuildBossEntries().forEach((entry) => {
      const r = entry.raw;
      const meta = getGuildEntryBadgeMeta(entry, estWdayForDrawer);
      (r.modes || []).forEach((m) => {
        (m.stages || []).forEach((st) => {
          const hitMem = ((st.team && st.team.members) || []).find((mem) => mem.cn_key === hero.name.zh);
          if (hitMem && guildMatches.length < 6) {
            const dedupKey = `${entry.uid}__${m.mode_key}`;
            if (!guildMatches.some((x) => x.dedupKey === dedupKey)) {
              guildMatches.push({
                dedupKey,
                uid: entry.uid,
                mode_key: m.mode_key,
                stage_key: st.stage_key,
                group_badge: meta.groupBadge,
                region_name: r.short_name,
                stage_name: st.floor_badge,
                souls: hitMem.souls,
                stats: hitMem.stats,
              });
            }
          }
        });
      });
    });

    const guildTeamsHtml = guildMatches.length
      ? `
        <div>
          <div style="font-size:11.5px;font-weight:700;color:var(--text-secondary);margin-bottom:7px;">${esc(ui("featuredGuildTeams"))}</div>
          <div style="display:flex;flex-direction:column;gap:6px;">
            ${guildMatches
              .map(
                (gt) => `
              <button type="button" class="btn" style="justify-content:space-between;height:auto;padding:8px 11px;" data-jump-guild-uid="${esc(
                gt.uid
              )}" data-jump-guild-mode="${esc(gt.mode_key)}" data-jump-guild-stage="${esc(gt.stage_key)}">
                <span style="text-align:left;">
                  <span style="color:var(--accent-gold);font-weight:700;">[${esc(gt.group_badge)}]</span> <strong>${esc(
                  t(gt.region_name)
                )}</strong> • ${esc(t(gt.stage_name))}
                  <span style="display:block;font-size:11.3px;color:var(--text-muted);font-weight:400;">${esc(t(gt.souls))} (${esc(
                  t(gt.stats)
                )})</span>
                </span>
                ${ICONS.arrowRight}
              </button>`
              )
              .join("")}
          </div>
        </div>`
      : "";

    const heroShardJumpHtml = ["UR", "SP", "SSR", "SR"].includes(hero.rarity)
      ? `
        <div>
          <button type="button" class="btn btn-primary" style="width:100%;justify-content:space-between;height:36px;padding:0 12px;" data-jump-shard-hero="${hero.heroid}">
            <span style="display:inline-flex;align-items:center;gap:8px;">
              ${ICONS.shardCrystal}
              <span>${esc(ui("shardWishFromDossierBtn"))}</span>
            </span>
            ${ICONS.arrowRight}
          </button>
        </div>`
      : "";

    const heroCgHtml =
      hero.cg_videos && hero.cg_videos.length
        ? `
        <div>
          <div style="font-size:11.5px;font-weight:700;color:var(--text-secondary);margin-bottom:7px;">${esc(ui("cgWatchFromDossier"))}</div>
          <div style="display:flex;flex-direction:column;gap:6px;">
            ${hero.cg_videos
              .map(
                (cg) => `
              <button type="button" class="btn" style="justify-content:space-between;height:auto;padding:8px 11px;" data-jump-cg="${esc(cg.id)}">
                <span style="display:inline-flex;align-items:center;gap:9px;text-align:left;">
                  ${ICONS.video}
                  <span><strong>${esc(t(cg.title))}</strong></span>
                </span>
                ${ICONS.arrowRight}
              </button>`
              )
              .join("")}
          </div>
        </div>`
        : "";
    const pvpTeamsHtml =
      bonds.pvp_teams && bonds.pvp_teams.length
        ? `
        <div>
          <div style="font-size:11.5px;font-weight:700;color:var(--text-secondary);margin-bottom:7px;">${esc(ui("featuredPvpTeams"))}</div>
          <div style="display:flex;flex-direction:column;gap:6px;">
            ${bonds.pvp_teams
              .map(
                (pt) => `
              <button type="button" class="btn" style="justify-content:space-between;height:auto;padding:8px 11px;" data-jump-pvp="duel">
                <span style="text-align:left;">
                  <strong>${esc(t(pt.title))}</strong>
                  <span style="display:block;font-size:11px;color:var(--accent-gold);font-weight:600;">${esc(t(pt.badge))}</span>
                </span>
                ${ICONS.arrowRight}
              </button>`
              )
              .join("")}
          </div>
        </div>`
        : "";

    body.innerHTML = `
      <div class="dossier-header-card">
        <div class="drawer-hero-banner">
          <img class="drawer-hero-art" src="${esc(hero.avatar_url)}" alt="${esc(t(hero.name))}" />
          <div style="min-width:0;">
            <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
              <span class="rarity-pill rarity-${esc(hero.rarity)}">${esc(hero.rarity)}</span>
              ${hero.is_collab ? `<span class="rarity-pill rarity-COLLAB">${esc(ui("collabTag"))}</span>` : ""}
              <span class="tag">${esc(t(hero.role_label))}</span>
              ${hero.pve_tier ? `<span class="tag tag-gold mono">${esc(formatTierLabel(hero.pve_tier))}</span>` : ""}
              ${bonds.group_title ? `<span class="tag tag-jade">${esc(t(bonds.group_title))}</span>` : ""}
            </div>
            <h2 class="drawer-hero-title">${esc(t(hero.name))}</h2>
            <div class="dossier-summary-line">${esc(t(hero.summary))}</div>
          </div>
        </div>
        ${awakeSwitchHtml}
      </div>

      <div class="dossier-two-col">
        <div class="dossier-col dossier-col-left">
          <section class="dossier-panel">
            <div class="dossier-panel-head">
              <span class="dossier-panel-title">${esc(awk.can_awake ? ui("statsCompareTitle") : ui("statsSingleTitle"))}</span>
            </div>
            ${statsTableHtml}
            ${awk.bonus ? `<div class="awake-bonus-banner">${ICONS.speed}<span>${esc(t(awk.bonus))}</span></div>` : ""}
            ${matsHtml}
          </section>

          <section class="dossier-panel">
            <div class="dossier-panel-head">
              <span class="dossier-panel-title">${esc(ui("bondSectionTitle"))}</span>
            </div>

            ${
              bonds.souls
                ? `
              <div class="bond-loadout-box">
                <span style="font-size:11.5px;font-weight:700;color:var(--text-secondary);">${esc(ui("bondLoadoutLabel"))}</span>
                <div class="bond-soul-row">
                  ${soulIconsHtml ? `<div class="bond-soul-icons">${soulIconsHtml}</div>` : ""}
                  <div style="min-width:0;flex:1;">
                    <div style="font-size:13px;font-weight:700;color:var(--accent-gold);">${esc(t(bonds.souls))}</div>
                    ${
                      bonds.stats_246
                        ? `<div class="mono" style="font-size:11.5px;color:var(--text-primary);margin-top:2px;">${esc(t(bonds.stats_246))}</div>`
                        : ""
                    }
                  </div>
                </div>
              </div>`
                : ""
            }

            ${
              bonds.bondling
                ? `
              <div>
                <div style="font-size:11.5px;font-weight:700;color:var(--text-secondary);margin-bottom:6px;">${esc(ui("bondBondlingLabel"))}</div>
                <div class="bond-bondling-box">
                  <img src="${esc(bonds.bondling.icon_url)}" alt="${esc(t(bonds.bondling.name))}" loading="lazy" />
                  <div style="min-width:0;">
                    <div style="font-size:13px;font-weight:700;color:var(--text-primary);">${esc(t(bonds.bondling.name))}</div>
                    <div style="font-size:11.8px;color:var(--text-secondary);line-height:1.45;margin-top:2px;">${esc(t(bonds.bondling.note))}</div>
                  </div>
                </div>
              </div>`
                : ""
            }

            ${demonBondHtml}
            ${partnersHtml}
            ${heroShardJumpHtml}
            ${heroCgHtml}
            ${encTeamsHtml}
            ${guildTeamsHtml}
            ${pvpTeamsHtml}
          </section>
        </div>

        <div class="dossier-col dossier-col-right">
          <section class="dossier-panel">
            <div class="dossier-panel-head">
              <span class="dossier-panel-title">${esc(ui("skillsPanelTitle"))}</span>
              ${
                awk.can_awake
                  ? `<span class="tag ${isPre ? "" : "tag-gold"}">${esc(isPre ? ui("preAwakeBtn") : ui("postAwakeBtn"))}</span>`
                  : ""
              }
            </div>
            <div style="display:flex;flex-direction:column;gap:12px;">${skillsHtml}</div>
          </section>
        </div>
      </div>
    `;

    body.querySelectorAll("[data-set-awake]").forEach((btn) => {
      btn.addEventListener("click", () => {
        STATE.dossierAwakeMode = btn.dataset.setAwake;
        renderDrawerContent(hero);
      });
    });

    body.querySelectorAll("[data-switch-heroid]").forEach((btn) => {
      btn.addEventListener("click", () => {
        openHeroDrawer(Number(btn.dataset.switchHeroid));
      });
    });

    body.querySelectorAll("[data-jump-demon]").forEach((btn) => {
      btn.addEventListener("click", () => {
        STATE.pvpFilter.subtab = "demon";
        closeHeroDrawer();
        setView("pvp");
      });
    });

    body.querySelectorAll("[data-jump-pvp]").forEach((btn) => {
      btn.addEventListener("click", () => {
        STATE.pvpFilter.subtab = btn.dataset.jumpPvp || "duel";
        closeHeroDrawer();
        setView("pvp");
      });
    });

    body.querySelectorAll("[data-jump-shard-hero]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const hid = Number(btn.dataset.jumpShardHero);
        closeHeroDrawer();
        STATE.shardFilter.subtab = "board";
        setView("shards");
        if (!STATE.authUser) {
          STATE._pendingShardHeroId = hid;
          openAuthModal();
        } else {
          openShardPostModal({ wantHeroId: hid });
        }
      });
    });

    body.querySelectorAll("[data-jump-cg]").forEach((btn) => {
      btn.addEventListener("click", () => {
        STATE.cgFilter.activeId = btn.dataset.jumpCg;
        closeHeroDrawer();
        setView("cg");
      });
    });

    body.querySelectorAll("[data-jump-guild-uid]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const uid = btn.dataset.jumpGuildUid;
        const mk = btn.dataset.jumpGuildMode;
        const sk = btn.dataset.jumpGuildStage;
        STATE.guildHubState.activeUid = uid;
        STATE.guildHubState.groupFilter = "all";
        STATE.guildHubState.q = "";
        if (mk) STATE.guildHubState.modeKeyByUid[uid] = mk;
        if (mk && sk) STATE.guildHubState.stageKeyByMode[`${uid}__${mk}`] = sk;
        closeHeroDrawer();
        setView("guild");
      });
    });

    body.querySelectorAll("[data-jump-boss]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const bk = btn.dataset.jumpBoss;
        const bfk = btn.dataset.jumpBuff;
        STATE.selectedBossKey = bk;
        if (bfk && bfk !== "normal") {
          STATE.selectedBuffKeyByBoss[bk] = bfk;
        }
        closeHeroDrawer();
        setView("encounter");
      });
    });
  }

  function closeHeroDrawer() {
    STATE.activeDrawerHeroId = null;
    document.getElementById("heroDrawerOverlay").hidden = true;
    if (
      !document.getElementById("sidebar")?.classList.contains("open") &&
      document.getElementById("welcomeModalOverlay")?.hidden !== false
    ) {
      document.body.style.overflow = "";
    }
  }

  function openWelcomeModal() {
    const ov = document.getElementById("welcomeModalOverlay");
    if (!ov) return;
    ov.hidden = false;
    document.body.style.overflow = "hidden";
  }

  function closeWelcomeModal() {
    const ov = document.getElementById("welcomeModalOverlay");
    if (!ov) return;
    ov.hidden = true;
    localStorage.setItem("onmyoji_welcome_v1", "1");
    if (
      !document.getElementById("sidebar")?.classList.contains("open") &&
      document.getElementById("heroDrawerOverlay")?.hidden !== false
    ) {
      document.body.style.overflow = "";
    }
  }

  /* ========================================================================
     Viewport Router & Event Delegation
     ======================================================================== */

  function bindCommonCardActions(root) {
    root.querySelectorAll("[data-copy]").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        copyText(btn.dataset.copy);
      });
    });

    root.querySelectorAll("[data-open-heroid]").forEach((el) => {
      el.addEventListener("click", () => {
        openHeroDrawer(Number(el.dataset.openHeroid));
      });
    });

    root.querySelectorAll("[data-open-cn]").forEach((el) => {
      el.addEventListener("click", () => {
        const h = findHeroByCn(el.dataset.openCn);
        if (h) openHeroDrawer(h.heroid);
      });
    });
  }

  function renderUberBoss(container) {
    const mods = [
      { title: ui("uberMod1Title"), desc: ui("uberMod1Desc"), icon: ICONS.speed },
      { title: ui("uberMod2Title"), desc: ui("uberMod2Desc"), icon: ICONS.pvp },
      { title: ui("uberMod3Title"), desc: ui("uberMod3Desc"), icon: ICONS.shikigami },
      { title: ui("uberMod4Title"), desc: ui("uberMod4Desc"), icon: ICONS.builder },
    ];

    container.innerHTML = `
      <section class="coming-soon-hero">
        <div class="coming-soon-crest">${ICONS.uber}</div>
        <span class="tag tag-vermilion">${esc(ui("uberKicker"))}</span>
        <h2 style="margin:2px 0 0;font-size:22px;font-weight:700;letter-spacing:-0.02em;">${esc(ui("uberTitle"))}</h2>
        <p style="margin:0;max-width:640px;font-size:13.5px;color:var(--text-secondary);line-height:1.65;">${esc(ui("uberDesc"))}</p>
      </section>

      <section class="coming-soon-grid">
        ${mods
          .map(
            (m) => `
          <article class="spec-box" style="background:var(--bg-surface);">
            <div class="spec-box-title">${m.icon}<span>${esc(m.title)}</span></div>
            <div style="font-size:13px;color:var(--text-secondary);line-height:1.58;">${esc(m.desc)}</div>
          </article>`
          )
          .join("")}
      </section>
    `;
  }

  function formatCgMmSs(sec) {
    const s = Math.max(0, Math.floor(Number(sec) || 0));
    const mm = String(Math.floor(s / 60)).padStart(2, "0");
    const ss = String(s % 60).padStart(2, "0");
    return `${mm}:${ss}`;
  }

  function formatCgCueTime(sec, sep) {
    const totalMs = Math.max(0, Math.round((Number(sec) || 0) * 1000));
    const hh = String(Math.floor(totalMs / 3600000)).padStart(2, "0");
    const mm = String(Math.floor((totalMs % 3600000) / 60000)).padStart(2, "0");
    const ss = String(Math.floor((totalMs % 60000) / 1000)).padStart(2, "0");
    const ms = String(totalMs % 1000).padStart(3, "0");
    return `${hh}:${mm}:${ss}${sep}${ms}`;
  }

  function getCgSubLineText(seg) {
    if (!seg) return "";
    return seg[STATE.lang] || seg.vi || seg.en || seg.zh || "";
  }

  function buildCgSrtContent(subs) {
    return subs
      .map((seg, i) => {
        const line = getCgSubLineText(seg).trim();
        if (!line) return "";
        return `${i + 1}\n${formatCgCueTime(seg.start, ",")} --> ${formatCgCueTime(seg.end, ",")}\n${line}\n`;
      })
      .filter(Boolean)
      .join("\n");
  }

  function makeCgVttBlobUrl(subs) {
    if (STATE._activeVttUrl) {
      try {
        URL.revokeObjectURL(STATE._activeVttUrl);
      } catch {}
      STATE._activeVttUrl = null;
    }
    if (!subs || !subs.length) return "";
    const cues = subs
      .map((seg) => {
        const line = getCgSubLineText(seg).trim();
        if (!line) return "";
        return `${formatCgCueTime(seg.start, ".")} --> ${formatCgCueTime(seg.end, ".")}\n${line}\n`;
      })
      .filter(Boolean)
      .join("\n");
    const blob = new Blob([`WEBVTT\n\n${cues}`], { type: "text/vtt;charset=utf-8" });
    STATE._activeVttUrl = URL.createObjectURL(blob);
    return STATE._activeVttUrl;
  }

  function renderCgGallery(container) {
    const cgs = STATE.hub.cg_videos || [];
    if (!cgs.length) {
      container.innerHTML = `<div style="color:var(--text-muted);padding:24px;">${esc(ui("searchEmpty"))}</div>`;
      return;
    }

    const cf = STATE.cgFilter;
    const activeCg = cgs.find((x) => x.id === cf.activeId) || cgs[0];
    cf.activeId = activeCg.id;

    const cats = ["all", "shikigami", "story", "collab", "onmyoji", ...(STATE.authUser ? ["fav"] : [])];
    const getCatLabel = (ck) => {
      if (ck === "all") return ui("filterAll");
      if (ck === "fav") return ui("cgFavFilter");
      const sample = cgs.find((x) => x.category === ck);
      return sample ? t(sample.category_label) : ck;
    };
    const favIds = Array.isArray(STATE.mongoUser?.cgLibrary?.favoriteCgIds) ? STATE.mongoUser.cgLibrary.favoriteCgIds : [];
    const isFavCg = favIds.includes(activeCg.id);

    if (!STATE.cgViewedSession[activeCg.id]) {
      STATE.cgViewedSession[activeCg.id] = true;
      recordCgViewMongo(activeCg.id);
    }

    const subs = Array.isArray(activeCg.subtitles)
      ? activeCg.subtitles.filter((s) => getCgSubLineText(s).trim().length > 0)
      : [];
    const vttBlobUrl = subs.length ? makeCgVttBlobUrl(subs) : "";

    const quotesArr = (activeCg.dialogue && activeCg.dialogue[STATE.lang]) || [];
    const dialogueOrTranscriptHtml = subs.length
      ? `
      <div>
        <div class="section-kicker" style="margin-bottom:7px;">${esc(ui("cgTranscriptLabel"))}</div>
        <div id="cgTranscriptBox" class="cg-transcript-box">
          ${subs
            .map(
              (seg, idx) => `
            <button type="button" class="cg-sub-line" data-sub-idx="${idx}" data-sub-start="${Number(seg.start) || 0}">
              <span class="cg-sub-time mono">${esc(formatCgMmSs(seg.start))}</span>
              <span class="cg-sub-text">${esc(getCgSubLineText(seg))}</span>
            </button>`
            )
            .join("")}
        </div>
      </div>`
      : quotesArr.length
      ? `
      <div>
        <div class="section-kicker" style="margin-bottom:7px;">${esc(ui("cgDialogueLabel"))}</div>
        <div class="cg-dialogue-stack">
          ${quotesArr.map((q) => `<div class="cg-quote-card">${esc(q)}</div>`).join("")}
        </div>
      </div>`
      : `<div style="font-size:12.5px;color:var(--text-muted);font-style:italic;">${esc(ui("cgNoSpeechHint"))}</div>`;

    const featHeroesHtml =
      activeCg.featured_heroes && activeCg.featured_heroes.length
        ? `
      <div>
        <div class="section-kicker" style="margin-bottom:7px;">${esc(ui("cgFeaturedHeroesLabel"))}</div>
        <div class="cg-featured-heroes">
          ${activeCg.featured_heroes
            .map(
              (fh) => `
            <button type="button" class="cg-hero-chip" data-open-heroid="${fh.heroid}">
              <img src="${esc(fh.avatar_url)}" alt="${esc(t(fh.name))}" loading="lazy" />
              <span>${esc(t(fh.name))}</span>
            </button>`
            )
            .join("")}
        </div>
      </div>`
        : "";

    const hasYoutube = Boolean(activeCg.youtube_id);
    const hasDrive = Boolean(activeCg.drive_id || activeCg.drive_preview_url);
    const hasCloudEmbed = hasYoutube || hasDrive;
    const useCloudEmbed = hasCloudEmbed && STATE.cgPlayerSource !== "direct";
    const ytWatchUrl = activeCg.youtube_url || (hasYoutube ? `https://www.youtube.com/watch?v=${activeCg.youtube_id}` : "");
    const driveWatchUrl =
      activeCg.drive_view_url || (activeCg.drive_id ? `https://drive.google.com/file/d/${encodeURIComponent(activeCg.drive_id)}/view?usp=sharing` : "");
    const cloudEmbedUrl = hasYoutube
      ? `https://www.youtube.com/embed/${encodeURIComponent(activeCg.youtube_id)}?rel=0&modestbranding=1&playsinline=1`
      : hasDrive
        ? activeCg.drive_preview_url || `https://drive.google.com/file/d/${encodeURIComponent(activeCg.drive_id)}/preview`
        : "";

    container.innerHTML = `
      <section class="cg-theater-card">
        <div class="cg-left-col">
          <div id="cgStageWrap" class="cg-video-stage">
            ${
              useCloudEmbed
                ? `<iframe
                     id="cgYoutubeFrame"
                     class="cg-youtube-iframe"
                     src="${esc(cloudEmbedUrl)}"
                     title="${esc(t(activeCg.title))}"
                     loading="eager"
                     allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen"
                     referrerpolicy="strict-origin-when-cross-origin"
                     allowfullscreen
                   ></iframe>`
                : `${
                    subs.length
                      ? `<div id="cgSubTopBadge" class="cg-sub-badge-top" ${STATE.cgSubEnabled ? "" : "hidden"}>
                           <span class="live-dot"></span>
                           <span>${esc(ui("cgSubLiveBadge"))}</span>
                         </div>`
                      : ""
                  }
                  <video
                    id="cgActivePlayer"
                    class="cg-native-video"
                    controls
                    playsinline
                    preload="metadata"
                    poster="${esc(activeCg.cover_url)}"
                    src="${esc(activeCg.mp4_url)}"
                  >${
                    vttBlobUrl
                      ? `<track kind="subtitles" srclang="${esc(STATE.lang)}" label="${esc(
                          ui("cgSubLiveBadge")
                        )}" src="${esc(vttBlobUrl)}" ${STATE.cgSubEnabled ? "default" : ""} />`
                      : ""
                  }</video>
                  <div id="cgLiveSubOverlay" class="cg-live-sub-overlay" aria-live="polite"></div>`
            }
          </div>
          <div class="cg-yt-inline-bar">
            <div class="cg-yt-inline-brand">
              <img src="/assets/icons/yt_channel_avatar.png" alt="${esc(ui("ytSubChannelName"))}" class="cg-yt-inline-avatar" loading="lazy" />
              <div class="cg-yt-inline-copy">
                <span class="cg-yt-inline-name">${esc(ui("ytSubChannelName"))}</span>
                <span class="cg-yt-inline-handle mono">@TramCotTruyenGame</span>
              </div>
              <a
                class="cg-yt-inline-sub-btn"
                href="https://www.youtube.com/@TramCotTruyenGame?sub_confirmation=1"
                target="_blank"
                rel="noopener noreferrer"
              >
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                  <path d="M23.5 6.2a3.02 3.02 0 0 0-2.12-2.14C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.38.56A3.02 3.02 0 0 0 .5 6.2 31.6 31.6 0 0 0 0 12a31.6 31.6 0 0 0 .5 5.8 3.02 3.02 0 0 0 2.12 2.14c1.88.56 9.38.56 9.38.56s7.5 0 9.38-.56a3.02 3.02 0 0 0 2.12-2.14A31.6 31.6 0 0 0 24 12a31.6 31.6 0 0 0-.5-5.8ZM9.6 15.6V8.4l6.27 3.6-6.27 3.6Z"/>
                </svg>
                <span>${esc(ui("ytSubBtn"))}</span>
              </a>
            </div>
            <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
              ${
                hasCloudEmbed
                  ? `<button type="button" id="btnToggleCgSource" class="btn btn-xs ${useCloudEmbed ? "btn-primary" : ""}">
                       ${ICONS.video}
                       <span>${esc(
                         useCloudEmbed
                           ? hasYoutube
                             ? ui("cgSourceYoutubeBtn")
                             : ui("cgSourceDriveBtn")
                           : ui("cgSourceDirectBtn")
                       )}</span>
                     </button>
                     ${
                       hasYoutube
                         ? `<a class="btn btn-xs" href="${esc(ytWatchUrl)}" target="_blank" rel="noopener noreferrer">
                              ${ICONS.external}
                              <span>${esc(ui("cgWatchYoutubeBtn"))}</span>
                            </a>`
                         : ""
                     }`
                  : ""
              }
              <a class="btn btn-xs" href="https://www.youtube.com/playlist?list=PLcFrV6Z9-ydU" target="_blank" rel="noopener noreferrer">
                ${ICONS.external}
                <span>${esc(ui("cgPlaylistBtn"))}</span>
              </a>
              ${
                !useCloudEmbed && subs.length
                  ? `<button type="button" id="btnToggleCgSub" class="btn btn-xs ${
                      STATE.cgSubEnabled ? "btn-primary" : ""
                    }">
                       <span>${esc(STATE.cgSubEnabled ? ui("cgSubOnBtn") : ui("cgSubOffBtn"))}</span>
                     </button>`
                  : ""
              }
              <button type="button" id="btnToggleCgFav" class="btn btn-xs ${isFavCg ? "btn-primary" : ""}">
                <span>${esc(isFavCg ? ui("cgFavSavedBtn") : ui("cgFavAddBtn"))}${
        Number(activeCg.likesCount) > 0 ? ` (${Number(activeCg.likesCount)})` : ""
      }</span>
              </button>
              <button type="button" id="btnCgFullscreen" class="btn btn-xs">
                ${ICONS.expand}
                <span>${esc(ui("cgFullscreenBtn"))}</span>
              </button>
              ${
                subs.length
                  ? `<button type="button" id="btnDownloadCgSrt" class="btn btn-xs">
                       <span>${esc(ui("cgDownloadSrtBtn"))}</span>
                     </button>`
                  : ""
              }
              <a class="btn btn-xs" href="${esc(activeCg.mp4_url)}" target="_blank" rel="noopener noreferrer">
                ${ICONS.external}
                <span>${esc(ui("cgDirectMp4Btn"))}</span>
              </a>
            </div>
          </div>
          ${featHeroesHtml}
        </div>
        <div class="cg-lore-panel">
          <div>
            <div style="display:flex;align-items:center;gap:7px;flex-wrap:wrap;">
              <span class="tag tag-gold">${esc(t(activeCg.category_label))}</span>
              ${activeCg.date ? `<span class="tag mono">${esc(activeCg.date)}</span>` : ""}
              ${
                Number(activeCg.viewsCount) > 0
                  ? `<span class="tag mono" id="cgLiveViewsTag">${Number(activeCg.viewsCount)} ${esc(ui("cgViewsUnit"))}</span>`
                  : ""
              }
            </div>
            <h2 class="cg-theater-title">${esc(t(activeCg.title))}</h2>
          </div>

          <div>
            <div class="section-kicker" style="margin-bottom:6px;">${esc(ui("cgSynopsisLabel"))}</div>
            <div class="cg-synopsis-box">${esc(t(activeCg.synopsis))}</div>
          </div>

          ${dialogueOrTranscriptHtml}
        </div>
      </section>

      <div class="filter-toolbar">
        <div class="pill-group">
          ${cats
            .map(
              (ck) =>
                `<button type="button" class="filter-pill ${cf.cat === ck ? "active" : ""}" data-cg-cat="${ck}">${esc(
                  getCatLabel(ck)
                )}</button>`
            )
            .join("")}
        </div>
        <input type="search" id="cgInlineSearch" class="inline-search" value="${esc(cf.q)}" placeholder="${esc(
      ui("cgSearchPlaceholder")
    )}" />
      </div>

      <div id="cgGalleryMount" class="cg-gallery-grid"></div>
    `;

    const videoEl = container.querySelector("#cgActivePlayer");
    const stageWrap = container.querySelector("#cgStageWrap");
    const liveOverlay = container.querySelector("#cgLiveSubOverlay");
    const transcriptBox = container.querySelector("#cgTranscriptBox");
    const topSubBadge = container.querySelector("#cgSubTopBadge");
    const subLineBtns = transcriptBox ? Array.from(transcriptBox.querySelectorAll(".cg-sub-line")) : [];
    let lastActiveSubIdx = -1;

    const syncCgSubtitleAtTime = (tNow) => {
      if (!subs.length) return;
      let activeIdx = -1;
      for (let i = 0; i < subs.length; i += 1) {
        const st = Number(subs[i].start) || 0;
        const rawEn = Number(subs[i].end) || st + 1.8;
        const nextSt = i + 1 < subs.length ? Number(subs[i + 1].start) || Infinity : Infinity;
        const effectiveEnd = Math.min(rawEn + 0.35, nextSt - 0.06);
        if (tNow >= st - 0.12 && tNow <= Math.max(rawEn, effectiveEnd)) {
          activeIdx = i;
          break;
        }
      }

      if (liveOverlay) {
        if (STATE.cgSubEnabled && activeIdx >= 0) {
          const txt = getCgSubLineText(subs[activeIdx]).trim();
          liveOverlay.textContent = txt;
          liveOverlay.classList.toggle("is-visible", Boolean(txt));
        } else {
          liveOverlay.classList.remove("is-visible");
        }
      }

      if (activeIdx !== lastActiveSubIdx) {
        if (lastActiveSubIdx >= 0 && subLineBtns[lastActiveSubIdx]) {
          subLineBtns[lastActiveSubIdx].classList.remove("is-active");
        }
        if (activeIdx >= 0 && subLineBtns[activeIdx]) {
          const rowEl = subLineBtns[activeIdx];
          rowEl.classList.add("is-active");
          if (transcriptBox) {
            const targetScroll =
              rowEl.offsetTop - transcriptBox.offsetTop - transcriptBox.clientHeight / 2 + rowEl.clientHeight / 2;
            transcriptBox.scrollTo({ top: Math.max(0, targetScroll), behavior: "smooth" });
          }
        }
        lastActiveSubIdx = activeIdx;
      }
    };

    if (videoEl && subs.length) {
      ["timeupdate", "seeked", "play", "loadedmetadata"].forEach((ev) => {
        videoEl.addEventListener(ev, () => syncCgSubtitleAtTime(videoEl.currentTime || 0));
      });
    }

    subLineBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const targetSec = Math.max(0, (Number(btn.dataset.subStart) || 0) + 0.03);
        const ytFrame = container.querySelector("#cgYoutubeFrame");
        if (ytFrame && activeCg.youtube_id) {
          ytFrame.src = `https://www.youtube.com/embed/${encodeURIComponent(activeCg.youtube_id)}?rel=0&modestbranding=1&playsinline=1&autoplay=1&start=${Math.floor(targetSec)}`;
          return;
        }
        if (!videoEl) return;
        try {
          videoEl.currentTime = targetSec;
        } catch {}
        syncCgSubtitleAtTime(targetSec);
        videoEl.play().catch(() => {});
      });
    });

    container.querySelector("#btnToggleCgSource")?.addEventListener("click", () => {
      STATE.cgPlayerSource = STATE.cgPlayerSource === "direct" ? "youtube" : "direct";
      renderCgGallery(container);
    });

    container.querySelector("#btnToggleCgSub")?.addEventListener("click", (e) => {
      STATE.cgSubEnabled = !STATE.cgSubEnabled;
      localStorage.setItem("onmyoji_cg_sub", STATE.cgSubEnabled ? "1" : "0");
      const btn = e.currentTarget;
      btn.classList.toggle("btn-primary", STATE.cgSubEnabled);
      btn.innerHTML = `<span>${esc(STATE.cgSubEnabled ? ui("cgSubOnBtn") : ui("cgSubOffBtn"))}</span>`;
      if (topSubBadge) topSubBadge.hidden = !STATE.cgSubEnabled;
      if (videoEl && videoEl.textTracks && videoEl.textTracks[0]) {
        videoEl.textTracks[0].mode = STATE.cgSubEnabled ? "showing" : "disabled";
      }
      syncCgSubtitleAtTime(videoEl ? videoEl.currentTime || 0 : 0);
    });

    container.querySelector("#btnToggleCgFav")?.addEventListener("click", async () => {
      if (!STATE.authUser) {
        openAuthModal();
        return;
      }
      await toggleCgFavoriteMongo(activeCg.id);
      renderCgGallery(container);
    });

    container.querySelector("#btnCgFullscreen")?.addEventListener("click", () => {
      if (document.fullscreenElement) {
        document.exitFullscreen().catch(() => {});
        return;
      }
      if (stageWrap && stageWrap.requestFullscreen) {
        stageWrap.requestFullscreen().catch(() => {
          if (videoEl && videoEl.requestFullscreen) videoEl.requestFullscreen().catch(() => {});
        });
      } else if (videoEl && videoEl.webkitEnterFullscreen) {
        videoEl.webkitEnterFullscreen();
      }
    });

    container.querySelector("#btnDownloadCgSrt")?.addEventListener("click", () => {
      const srtText = buildCgSrtContent(subs);
      if (!srtText) return;
      const blob = new Blob([srtText], { type: "text/plain;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `${activeCg.id}_${STATE.lang}.srt`;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 1500);
    });

    const paintCgGrid = () => {
      const q = STATE.cgFilter.q.trim().toLowerCase();
      const curFavSet = new Set(Array.isArray(STATE.mongoUser?.cgLibrary?.favoriteCgIds) ? STATE.mongoUser.cgLibrary.favoriteCgIds : []);
      const filtered = cgs.filter((item) => {
        if (STATE.cgFilter.cat === "fav" && !curFavSet.has(item.id)) return false;
        if (STATE.cgFilter.cat !== "all" && STATE.cgFilter.cat !== "fav" && item.category !== STATE.cgFilter.cat) return false;
        if (q) {
          const matchTitle = matchesI18nQuery(item.title, q);
          const matchSyn = matchesI18nQuery(item.synopsis, q);
          const matchHero = (item.featured_heroes || []).some((fh) => {
            const fullHero = fh.heroid ? findHeroById(fh.heroid) : fh.name?.zh ? findHeroByCn(fh.name.zh) : null;
            return fullHero ? matchesHeroQuery(fullHero, q) : matchesI18nQuery(fh.name, q);
          });
          if (!matchTitle && !matchSyn && !matchHero) return false;
        }
        return true;
      });
      const mount = container.querySelector("#cgGalleryMount");
      mount.innerHTML = filtered.length
        ? filtered
            .map(
              (item) => `
            <article class="cg-card ${item.id === STATE.cgFilter.activeId ? "active" : ""}" data-select-cg="${esc(item.id)}">
              <div class="cg-thumb-wrap">
                <img src="${esc(item.cover_url)}" alt="${esc(t(item.title))}" loading="lazy" referrerpolicy="no-referrer" />
                ${
                  item.youtube_id
                    ? `<span class="cg-yt-badge">${esc(ui("cgYoutubeBadge"))}</span>`
                    : item.drive_id
                      ? `<span class="cg-yt-badge is-drive">${esc(ui("cgDriveBadge"))}</span>`
                      : ""
                }
                <span class="cg-play-pill">${ICONS.video}</span>
              </div>
              <div class="cg-card-body">
                <div style="display:flex;align-items:center;justify-content:space-between;gap:6px;">
                  <span class="tag tag-gold">${esc(t(item.category_label))}</span>
                  ${item.date ? `<span style="font-size:11px;color:var(--text-muted);" class="mono">${esc(item.date)}</span>` : ""}
                </div>
                <div class="cg-card-title">${esc(t(item.title))}</div>
                <div class="cg-card-desc">${esc(t(item.synopsis))}</div>
              </div>
            </article>`
            )
            .join("")
        : `<div style="color:var(--text-muted);padding:24px;">${esc(ui("searchEmpty"))}</div>`;

      mount.querySelectorAll("[data-select-cg]").forEach((card) => {
        card.addEventListener("click", () => {
          STATE.cgFilter.activeId = card.dataset.selectCg;
          renderCgGallery(container);
          window.scrollTo({ top: 0, behavior: "smooth" });
          const vid = container.querySelector("#cgActivePlayer");
          vid?.play().catch(() => {});
        });
      });
    };

    container.querySelectorAll("[data-cg-cat]").forEach((b) => {
      b.addEventListener("click", () => {
        STATE.cgFilter.cat = b.dataset.cgCat;
        renderCgGallery(container);
      });
    });

    container.querySelector("#cgInlineSearch")?.addEventListener("input", (e) => {
      STATE.cgFilter.q = e.target.value;
      paintCgGrid();
    });

    paintCgGrid();
    bindCommonCardActions(container);
  }

  /* ========================================================================
     View 8: In-Game Guild Wish & Shikigami Shard Exchange (Cầu & Đổi Mảnh)
     ======================================================================== */

  function getDefaultMaxShards(hero) {
    if (!hero) return 50;
    if (hero.rarity === "SP" || hero.rarity === "UR") return 60;
    if (hero.rarity === "SR") return 40;
    return 50;
  }

  function getShardServerLabel(code) {
    const map = {
      global: ui("shardServerGlobal"),
      asia: ui("shardServerAsia"),
      cn: ui("shardServerCn"),
      jp: ui("shardServerJp"),
      twhk: ui("shardServerTwhk"),
    };
    return map[code] || ui("shardServerGlobal");
  }

  function getShardGuildRuleLabel(code) {
    const map = {
      can_move: ui("shardGuildMove"),
      stay_here: ui("shardGuildStay"),
      flexible: ui("shardGuildFlex"),
      friend_3: ui("shardGuildFriend3"),
    };
    return map[code] || ui("shardGuildFlex");
  }

  function getShardRatioLabel(code) {
    if (!code || code === "flex") return ui("shardRatioFlex");
    return `${ui("shardRatioPrefix")} ${code}`;
  }

  function getAuthUserDisplay(user) {
    if (!user) return { name: "", avatar: "", provider: "oauth" };
    const meta = user.user_metadata || {};
    const appMeta = user.app_metadata || {};
    const name =
      meta.full_name ||
      meta.name ||
      (user.email ? user.email.split("@")[0] : "") ||
      "Onmyoji";
    const avatar = meta.avatar_url || meta.picture || "";
    const rawProv = String(appMeta.provider || "").toLowerCase();
    const provider = rawProv === "facebook" ? "facebook" : rawProv === "google" ? "google" : "oauth";
    return { name: String(name).slice(0, 60), avatar: String(avatar).slice(0, 450), provider };
  }

  function renderAuthHeader() {
    const mount = document.getElementById("authHeaderMount");
    if (!mount) return;
    const kickerEl = document.getElementById("authModalKicker");
    if (kickerEl) kickerEl.textContent = ui("authModalKicker");

    if (!STATE.authUser) {
      mount.innerHTML = `
        <button type="button" id="btnTopbarSignIn" class="auth-signin-btn">
          ${ICONS.userShield}
          <span class="auth-signin-text">${esc(ui("authSignInBtn"))}</span>
        </button>`;
      mount.querySelector("#btnTopbarSignIn")?.addEventListener("click", () => openAuthModal());
      return;
    }

    const info = getAuthUserDisplay(STATE.authUser);
    const initial = (info.name[0] || "O").toUpperCase();
    const unreadCnt = getUnreadTradeCount();
    mount.innerHTML = `
      <div style="display:inline-flex;align-items:center;gap:6px;">
        <button type="button" id="btnTopbarTradeInbox" class="trade-inbox-topbtn ${unreadCnt > 0 ? "has-unread" : ""}">
          ${ICONS.tradeBell}
          <span class="auth-signin-text">${esc(ui("tradeTopbarBtn"))}</span>
          ${unreadCnt > 0 ? `<span class="trade-unread-badge">${unreadCnt}</span>` : ""}
        </button>
        <div class="auth-user-chip">
          <span class="auth-user-name">${esc(info.name)}</span>
          <button type="button" id="btnTopbarSignOut" class="auth-signout-mini">${esc(ui("authSignOutBtn"))}</button>
        </div>
      </div>`;

    mount.querySelector("#btnTopbarTradeInbox")?.addEventListener("click", () => {
      STATE.shardFilter.subtab = "inbox";
      setView("shards");
      markVisibleTradeRequestsRead();
    });

    mount.querySelector("#btnTopbarSignOut")?.addEventListener("click", async () => {
      if (STATE.sbClient) {
        try {
          await STATE.sbClient.auth.signOut();
        } catch {}
      }
      STATE.authUser = null;
      STATE.tradeRequests = [];
      renderAuthHeader();
      if (STATE.view === "shards") renderViewport();
      showToast(ui("toastSignedOut"));
    });
  }

  function closeAuthModal(preservePending = false) {
    const ov = document.getElementById("authModalOverlay");
    if (ov) ov.hidden = true;
    STATE.authNoticeMsg = "";
    if (!preservePending && !STATE.authUser) {
      setPendingTradeResume(null);
    }
  }

  function openAuthModal() {
    const ov = document.getElementById("authModalOverlay");
    const kickerEl = document.getElementById("authModalKicker");
    const bodyEl = document.getElementById("authModalBody");
    if (!ov || !bodyEl) return;
    if (kickerEl) kickerEl.textContent = ui("authModalKicker");

    const paint = () => {
      bodyEl.innerHTML = `
        <div class="auth-hero-box">
          <div class="shard-torii-badge" style="width:58px;height:58px;">
            <img src="/assets/icons/guild_icon.png" alt="" style="width:40px;height:40px;" />
          </div>
          <h2 class="auth-hero-title">${esc(ui("authModalTitle"))}</h2>
          <p class="auth-hero-desc">${esc(ui("authModalDesc"))}</p>
        </div>

        ${STATE.authNoticeMsg ? `<div class="auth-provider-notice">${esc(STATE.authNoticeMsg)}</div>` : ""}

        <div class="oauth-btn-stack">
          <button type="button" class="btn-oauth btn-oauth-google" data-oauth-provider="google">
            ${ICONS.google}
            <span>${esc(ui("authGoogleBtn"))}</span>
          </button>
          <button type="button" class="btn-oauth btn-oauth-facebook" data-oauth-provider="facebook">
            ${ICONS.facebook}
            <span>${esc(ui("authFacebookBtn"))}</span>
          </button>
        </div>

        <ul class="auth-benefits-list">
          <li>${esc(ui("authBenefit1"))}</li>
          <li>${esc(ui("authBenefit2"))}</li>
          <li>${esc(ui("authBenefit3"))}</li>
        </ul>
      `;

      bodyEl.querySelectorAll("[data-oauth-provider]").forEach((btn) => {
        btn.addEventListener("click", async () => {
          const provider = btn.dataset.oauthProvider;
          await startOAuthLogin(provider, paint);
        });
      });
    };

    paint();
    ov.hidden = false;
  }

  async function fetchOAuthExternalSettings() {
    if (STATE.oauthExternalSettings) return STATE.oauthExternalSettings;
    try {
      const r = await fetch(`${SUPABASE_URL}/auth/v1/settings`, {
        headers: { apikey: SUPABASE_PUBLISHABLE_KEY },
      });
      if (r.ok) {
        const j = await r.json();
        STATE.oauthExternalSettings = j?.external || null;
      }
    } catch {}
    return STATE.oauthExternalSettings;
  }

  async function startOAuthLogin(provider, repaintModal) {
    if (!STATE.sbClient) return;
    const ext = await fetchOAuthExternalSettings();
    if (ext && ext[provider] === false) {
      STATE.authNoticeMsg =
        provider === "google" ? ui("authProviderPendingGoogle") : ui("authProviderPendingFacebook");
      if (repaintModal) repaintModal();
      return;
    }
    STATE.authNoticeMsg = "";
    const redirectTo = `${window.location.origin}/?view=shards`;
    const { error } = await STATE.sbClient.auth.signInWithOAuth({
      provider,
      options: { redirectTo },
    });
    if (error) {
      STATE.authNoticeMsg = error.message || String(error);
      if (repaintModal) repaintModal();
    }
  }

  function hasValidPersonalShardVault() {
    const v = STATE.shardVault;
    if (!v || !String(v.ign || "").trim()) return false;
    return Array.isArray(v.offers) && v.offers.some((o) => Number(o?.heroid) > 0 && Number(o?.count) > 0);
  }

  async function getSupabaseAccessToken() {
    if (!STATE.sbClient) return "";
    try {
      const { data } = await STATE.sbClient.auth.getSession();
      return data?.session?.access_token || "";
    } catch {
      return "";
    }
  }

  async function mongoApiFetch(urlPath, { method = "GET", body = null, auth = false } = {}) {
    try {
      const headers = {};
      if (body !== null) headers["Content-Type"] = "application/json";
      if (auth) {
        const tok = await getSupabaseAccessToken();
        if (!tok) return null;
        headers.Authorization = `Bearer ${tok}`;
      }
      const res = await fetch(urlPath, {
        method,
        headers,
        body: body !== null ? JSON.stringify(body) : undefined,
      });
      if (!res.ok) return null;
      return await res.json();
    } catch {
      return null;
    }
  }

  async function hydrateCgStoriesFromMongo() {
    const data = await mongoApiFetch("/api/db/cg-stories");
    if (data && data.ok && Array.isArray(data.items) && data.items.length && STATE.hub) {
      const staticById = new Map((STATE.hub.cg_videos || []).map((c) => [c.id, c]));
      STATE.hub.cg_videos = data.items.map((it) => {
        const st = staticById.get(it.id);
        const ytId = it.youtube_id || st?.youtube_id || "";
        const ytUrl = it.youtube_url || st?.youtube_url || (ytId ? `https://www.youtube.com/watch?v=${ytId}` : "");
        return { ...it, youtube_id: ytId, youtube_url: ytUrl };
      });
      if (STATE.view === "cg") renderViewport();
    }
  }

  async function hydrateSecretZonesFromMongo() {
    const data = await mongoApiFetch("/api/db/secret-zones");
    if (data && data.ok && Array.isArray(data.items) && data.items.length) {
      STATE.secretZones = data.items;
      if (STATE.view === "secretzone" || STATE.view === "builder") renderViewport();
    }
  }

  async function hydrateRiftBossesFromMongo() {
    const data = await mongoApiFetch("/api/db/rift-bosses");
    if (data && data.ok && Array.isArray(data.items) && data.items.length) {
      STATE.riftBosses = data.items;
      if (STATE.view === "guild" || STATE.view === "riftboss" || STATE.view === "builder") renderViewport();
    }
  }

  async function hydrateGuildKirinFromMongo() {
    const data = await mongoApiFetch("/api/db/guild-kirin");
    if (data && data.ok && Array.isArray(data.items) && data.items.length) {
      STATE.guildKirin = data.items;
      if (STATE.view === "guild" || STATE.view === "kirin" || STATE.view === "builder") renderViewport();
    }
  }

  async function hydrateBossDefenseFromMongo() {
    const data = await mongoApiFetch("/api/db/boss-defense");
    if (data && data.ok && Array.isArray(data.items) && data.items.length) {
      STATE.bossDefense = data.items;
      if (STATE.view === "guild" || STATE.view === "bossdefense" || STATE.view === "builder") renderViewport();
    }
  }

  async function recordCgViewMongo(cgId) {
    const data = await mongoApiFetch("/api/db/cg-stories", {
      method: "POST",
      body: { action: "view", cgId },
    });
    if (data && data.ok && STATE.hub && Array.isArray(STATE.hub.cg_videos)) {
      const item = STATE.hub.cg_videos.find((x) => x.id === cgId);
      if (item) {
        item.viewsCount = Number(data.viewsCount) || (Number(item.viewsCount) || 0) + 1;
      }
    }
  }

  async function toggleCgFavoriteMongo(cgId) {
    const data = await mongoApiFetch("/api/db/cg-stories", {
      method: "POST",
      auth: true,
      body: { action: "toggle_favorite", cgId },
    });
    if (data && data.ok) {
      if (!STATE.mongoUser) STATE.mongoUser = { cgLibrary: { favoriteCgIds: [], watchHistory: [] } };
      if (!STATE.mongoUser.cgLibrary) STATE.mongoUser.cgLibrary = { favoriteCgIds: [], watchHistory: [] };
      STATE.mongoUser.cgLibrary.favoriteCgIds = Array.isArray(data.favoriteCgIds) ? data.favoriteCgIds : [];
      if (STATE.hub && Array.isArray(STATE.hub.cg_videos)) {
        const item = STATE.hub.cg_videos.find((x) => x.id === cgId);
        if (item && typeof data.likesCount === "number") item.likesCount = data.likesCount;
      }
      showToast(data.favorited ? ui("toastCgFavSaved") : ui("toastCgFavRemoved"));
    }
  }

  async function syncMongoUserProfile(extraPayload = null) {
    if (!STATE.authUser) {
      STATE.mongoUser = null;
      return;
    }
    const data = extraPayload
      ? await mongoApiFetch("/api/db/users", { method: "POST", auth: true, body: extraPayload })
      : await mongoApiFetch("/api/db/users", { method: "GET", auth: true });
    if (data && data.ok && data.user) {
      STATE.mongoUser = data.user;
    }
  }

  async function flushShardVaultCloudNow() {
    try {
      localStorage.setItem(getVaultLocalStorageKey(), JSON.stringify(STATE.shardVault));
    } catch {}
    clearTimeout(STATE._vaultSyncTimer);
    if (!STATE.sbClient || !STATE.authUser) return;
    const v = STATE.shardVault;
    try {
      await STATE.sbClient.from("user_shard_vaults").upsert(
        {
          user_id: STATE.authUser.id,
          ign: String(v.ign || "").slice(0, 60),
          guild_name: String(v.guildName || "").slice(0, 60),
          server: ["global", "asia", "cn", "jp", "twhk"].includes(v.server) ? v.server : "global",
          guild_rule: ["can_move", "stay_here", "flexible", "friend_3"].includes(v.guildRule) ? v.guildRule : "flexible",
          ratio: ["1:1", "1:2", "2:1", "flex"].includes(v.ratio) ? v.ratio : "1:1",
          contact_url: String(v.contactUrl || "").slice(0, 200),
          note: String(v.note || "").slice(0, 200),
          wishes: Array.isArray(v.wishes) ? v.wishes.slice(0, 4) : [],
          offers: Array.isArray(v.offers) ? v.offers.slice(0, 60) : [],
        },
        { onConflict: "user_id" }
      );
      await mongoApiFetch("/api/db/shards", { method: "POST", auth: true, body: { action: "save_vault", vault: v } });
    } catch {}
  }

  function setPendingTradeResume(payload) {
    STATE._pendingTradeResume = payload || null;
    try {
      if (payload) sessionStorage.setItem("onmyoji_pending_trade_resume", JSON.stringify(payload));
      else sessionStorage.removeItem("onmyoji_pending_trade_resume");
    } catch {}
  }

  function redirectToVaultSetupForAction(resumePayload, customToast = "") {
    setPendingTradeResume(resumePayload);
    STATE.view = "shards";
    STATE.shardFilter.subtab = "vault";
    renderChrome();
    renderViewport();
    showToast(customToast || ui("toastNeedVaultBeforeTrade"));
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function getVaultLocalStorageKey() {
    return STATE.authUser?.id ? `onmyoji_shard_vault_u_${STATE.authUser.id}` : "onmyoji_shard_vault_guest_v2";
  }

  async function loadCloudShardVault() {
    clearTimeout(STATE._vaultSyncTimer);
    if (!STATE.sbClient || !STATE.authUser) {
      STATE.shardVault = createEmptyShardVault();
      return;
    }
    const uid = STATE.authUser.id;
    // Always start with an isolated empty vault before hydrating this specific account
    STATE.shardVault = createEmptyShardVault();
    try {
      const { data, error } = await STATE.sbClient
        .from("user_shard_vaults")
        .select("*")
        .eq("user_id", uid)
        .maybeSingle();
      if (!error && data) {
        STATE.shardVault = sanitizePersonalVault({
          ign: data.ign || "",
          guildName: data.guild_name || "",
          server: data.server || "global",
          guildRule: data.guild_rule || "flexible",
          ratio: data.ratio || "1:1",
          contactUrl: data.contact_url || "",
          note: data.note || "",
          wishes: Array.isArray(data.wishes) ? data.wishes : [],
          offers: Array.isArray(data.offers) ? data.offers : [],
        });
        try {
          localStorage.setItem(getVaultLocalStorageKey(), JSON.stringify(STATE.shardVault));
        } catch {}
      } else if (!error && !data) {
        // Brand-new account starts with its own completely empty vault (no pre-filled shards!)
        STATE.shardVault = createEmptyShardVault();
        saveShardVaultLocal();
      }
    } catch {}
  }

  function saveShardVaultLocal() {
    try {
      localStorage.setItem(getVaultLocalStorageKey(), JSON.stringify(STATE.shardVault));
    } catch {}
    if (STATE.sbClient && STATE.authUser) {
      const targetUid = STATE.authUser.id;
      clearTimeout(STATE._vaultSyncTimer);
      STATE._vaultSyncTimer = setTimeout(async () => {
        if (!STATE.sbClient || !STATE.authUser || STATE.authUser.id !== targetUid) return;
        const v = STATE.shardVault;
        try {
          await STATE.sbClient.from("user_shard_vaults").upsert(
            {
              user_id: targetUid,
              ign: String(v.ign || "").slice(0, 60),
              guild_name: String(v.guildName || "").slice(0, 60),
              server: ["global", "asia", "cn", "jp", "twhk"].includes(v.server) ? v.server : "global",
              guild_rule: ["can_move", "stay_here", "flexible", "friend_3"].includes(v.guildRule) ? v.guildRule : "flexible",
              ratio: ["1:1", "1:2", "2:1", "flex"].includes(v.ratio) ? v.ratio : "1:1",
              contact_url: String(v.contactUrl || "").slice(0, 200),
              note: String(v.note || "").slice(0, 200),
              wishes: Array.isArray(v.wishes) ? v.wishes.slice(0, 4) : [],
              offers: Array.isArray(v.offers) ? v.offers.slice(0, 60) : [],
            },
            { onConflict: "user_id" }
          );
          await mongoApiFetch("/api/db/shards", { method: "POST", auth: true, body: { action: "save_vault", vault: v } });
        } catch {}
      }, 350);
    }
  }

  function normalizeWishTargets(rawWishes, fallbackHeroId, fallbackCur, fallbackMax) {
    const out = [];
    if (Array.isArray(rawWishes)) {
      rawWishes.forEach((w) => {
        const hid = Number(w?.heroid);
        if (!hid || out.some((x) => x.heroid === hid) || out.length >= 4) return;
        const mx = Math.min(80, Math.max(1, Number(w?.maxCount) || 50));
        const cr = Math.min(mx, Math.max(0, Number(w?.curCount) || 0));
        out.push({ heroid: hid, curCount: cr, maxCount: mx });
      });
    }
    if (!out.length && Number(fallbackHeroId)) {
      const mx = Math.min(80, Math.max(1, Number(fallbackMax) || 50));
      const cr = Math.min(mx, Math.max(0, Number(fallbackCur) || 0));
      out.push({ heroid: Number(fallbackHeroId), curCount: cr, maxCount: mx });
    }
    return out;
  }

  function mapDbRowToListing(row) {
    const wantWishes = normalizeWishTargets(row.want_wishes, row.want_hero_id, row.cur_count, row.max_count);
    const primary = wantWishes[0] || { heroid: Number(row.want_hero_id) || 0, curCount: 0, maxCount: 50 };
    return {
      id: row.id,
      userId: row.user_id,
      authorName: row.author_name || "",
      authorAvatar: "",
      authProvider: row.auth_provider || "oauth",
      wantWishes,
      wantHeroId: primary.heroid,
      curCount: primary.curCount,
      maxCount: primary.maxCount,
      bowlOpened: Boolean(row.bowl_opened),
      haveShards: Array.isArray(row.have_shards) ? row.have_shards : [],
      pendingMap: row.pending_map && typeof row.pending_map === "object" ? row.pending_map : {},
      server: row.server || "global",
      guildRule: row.guild_rule || "flexible",
      ratio: row.ratio || "1:1",
      ign: row.ign || "",
      guildName: row.guild_name || "",
      contactUrl: row.contact_url || "",
      note: row.note || "",
      createdAt: row.created_at,
      updatedAt: row.updated_at,
    };
  }

  function playTradeChime() {
    try {
      const AudioCtx = window.AudioContext || window.webkitAudioContext;
      if (!AudioCtx) return;
      const ctx = new AudioCtx();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = "sine";
      osc.frequency.setValueAtTime(660, ctx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(880, ctx.currentTime + 0.14);
      gain.gain.setValueAtTime(0.08, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.36);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      osc.stop(ctx.currentTime + 0.37);
    } catch {}
  }

  function fireBrowserTradeNotification(bodyText) {
    playTradeChime();
    showToast(bodyText);
    try {
      if ("Notification" in window && Notification.permission === "granted") {
        const n = new Notification(ui("brandTitle"), {
          body: bodyText,
          icon: "/assets/icons/app-logo.png",
        });
        n.onclick = () => {
          window.focus();
          STATE.shardFilter.subtab = "inbox";
          setView("shards");
        };
      }
    } catch {}
  }

  function getUnreadTradeCount() {
    if (!STATE.authUser) return 0;
    const uid = STATE.authUser.id;
    return (STATE.tradeRequests || []).filter(
      (r) => (r.owner_id === uid && r.owner_unread) || (r.requester_id === uid && r.requester_unread)
    ).length;
  }

  async function fetchTradeRequests() {
    if (!STATE.sbClient || !STATE.authUser) {
      STATE.tradeRequests = [];
      return;
    }
    try {
      const uid = STATE.authUser.id;
      const { data, error } = await STATE.sbClient
        .from("shard_trade_requests")
        .select("*")
        .or(`owner_id.eq.${uid},requester_id.eq.${uid}`)
        .order("updated_at", { ascending: false })
        .limit(100);
      if (!error && Array.isArray(data)) {
        STATE.tradeRequests = data;
        renderAuthHeader();
      }
    } catch {}
  }

  async function markVisibleTradeRequestsRead() {
    if (!STATE.sbClient || !STATE.authUser) return;
    const uid = STATE.authUser.id;
    const unreadOwnerIds = STATE.tradeRequests.filter((r) => r.owner_id === uid && r.owner_unread).map((r) => r.id);
    const unreadReqIds = STATE.tradeRequests.filter((r) => r.requester_id === uid && r.requester_unread).map((r) => r.id);
    if (!unreadOwnerIds.length && !unreadReqIds.length) return;
    STATE.tradeRequests.forEach((r) => {
      if (r.owner_id === uid) r.owner_unread = false;
      if (r.requester_id === uid) r.requester_unread = false;
    });
    renderAuthHeader();
    try {
      if (unreadOwnerIds.length) {
        await STATE.sbClient.from("shard_trade_requests").update({ owner_unread: false }).in("id", unreadOwnerIds);
      }
      if (unreadReqIds.length) {
        await STATE.sbClient.from("shard_trade_requests").update({ requester_unread: false }).in("id", unreadReqIds);
      }
    } catch {}
  }

  function setupSupabaseRealtime() {
    if (!STATE.sbClient) return;
    if (STATE._rtChannel) {
      try {
        STATE.sbClient.removeChannel(STATE._rtChannel);
      } catch {}
    }
    const ch = STATE.sbClient
      .channel("onmyoji_shards_realtime")
      .on("postgres_changes", { event: "*", schema: "public", table: "shard_listings" }, async () => {
        await fetchShardListings();
        if (STATE.view === "shards" && STATE.shardFilter.subtab === "board") renderViewport();
      })
      .on("postgres_changes", { event: "*", schema: "public", table: "shard_trade_requests" }, async (payload) => {
        if (!STATE.authUser) return;
        const uid = STATE.authUser.id;
        const nr = payload.new || {};
        const or = payload.old || {};
        if (payload.eventType === "INSERT" && nr.owner_id === uid) {
          fireBrowserTradeNotification(ui("notifNewTradeToast"));
        } else if (payload.eventType === "UPDATE" && nr.requester_id === uid && nr.status === "accepted" && nr.requester_unread) {
          fireBrowserTradeNotification(ui("notifAcceptedToast"));
        }
        if (STATE._tradeDecisionBusy) return;
        if (
          payload.eventType === "UPDATE" &&
          or.status &&
          nr.status === or.status &&
          Number(nr.shard_qty) === Number(or.shard_qty)
        ) {
          // Unread-flag-only update: update badge without detaching active Inbox buttons mid-click
          await fetchTradeRequests();
          return;
        }
        await Promise.all([loadCloudShardVault(), fetchTradeRequests(), fetchShardListings()]);
        if (STATE.view === "shards") renderViewport();
      })
      .subscribe();
    STATE._rtChannel = ch;
  }

  async function initSupabaseAuth() {
    if (!window.supabase || !window.supabase.createClient) return;
    STATE.sbClient = window.supabase.createClient(SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY, {
      auth: {
        persistSession: true,
        autoRefreshToken: true,
        detectSessionInUrl: true,
      },
    });

    try {
      const savedPending = JSON.parse(sessionStorage.getItem("onmyoji_pending_trade_resume") || "null");
      if (savedPending && savedPending.type) STATE._pendingTradeResume = savedPending;
    } catch {}

    const handleResumeAfterSignIn = async () => {
      if (!STATE._pendingTradeResume) return;
      const pending = STATE._pendingTradeResume;
      if (hasValidPersonalShardVault()) {
        setPendingTradeResume(null);
        if (pending.type === "trade") {
          await fetchShardListings();
          const target = STATE.shardListings.find((x) => x.id === pending.listingId);
          if (target) openTradeRequestModal(target, pending.offerHid || 0);
        } else if (pending.type === "post") {
          openShardPostModal(pending.seed || null);
        }
      } else {
        STATE.view = "shards";
        STATE.shardFilter.subtab = "vault";
        renderChrome();
        renderViewport();
        showToast(ui("toastNeedVaultBeforeTrade"));
      }
    };

    try {
      const { data } = await STATE.sbClient.auth.getSession();
      if (data?.session?.user) {
        STATE.authUser = data.session.user;
        await Promise.all([loadCloudShardVault(), fetchTradeRequests(), syncMongoUserProfile({ preferences: { lang: STATE.lang, theme: STATE.theme } })]);
        await handleResumeAfterSignIn();
      }
    } catch {}

    setupSupabaseRealtime();

    STATE.sbClient.auth.onAuthStateChange(async (_event, session) => {
      const prevId = STATE.authUser?.id || null;
      const nextId = session?.user?.id || null;
      STATE.authUser = session?.user || null;
      if (nextId && nextId !== prevId) {
        closeAuthModal(true);
        await Promise.all([loadCloudShardVault(), fetchTradeRequests(), syncMongoUserProfile({ preferences: { lang: STATE.lang, theme: STATE.theme } })]);
        setupSupabaseRealtime();
        if (STATE._pendingShardHeroId) {
          const hid = STATE._pendingShardHeroId;
          STATE._pendingShardHeroId = null;
          openShardPostModal({ wantHeroId: hid });
        } else if (STATE._pendingTradeResume) {
          await handleResumeAfterSignIn();
        }
      } else if (!nextId) {
        clearTimeout(STATE._vaultSyncTimer);
        STATE.tradeRequests = [];
        STATE.mongoUser = null;
        setPendingTradeResume(null);
        STATE.shardVault = createEmptyShardVault();
      }
      renderAuthHeader();
      if (STATE.view === "shards") renderViewport();
    });

    // Periodic background check fallback so notifications work even across strict networks
    setInterval(() => {
      if (STATE.authUser && document.visibilityState === "visible") {
        fetchTradeRequests();
      }
    }, 28000);
  }

  async function fetchShardListings() {
    if (STATE.sbClient) {
      try {
        const { data, error } = await STATE.sbClient
          .from("shard_listings")
          .select("*")
          .order("updated_at", { ascending: false })
          .limit(200);
        if (!error && Array.isArray(data)) {
          STATE.shardListings = data.map(mapDbRowToListing);
          STATE.shardLoadedOnce = true;
          return;
        }
      } catch {}
    }
    STATE.shardLoadedOnce = true;
  }

  function evaluateListingMatch(item) {
    const myWishIds = new Set(
      (STATE.shardVault.wishes || [])
        .filter((w) => Number(w.heroid) > 0 && (Number(w.maxCount) || 50) - (Number(w.curCount) || 0) > 0)
        .map((w) => Number(w.heroid))
    );
    const myOfferIds = new Set(
      (STATE.shardVault.offers || [])
        .filter((o) => Number(o.heroid) > 0 && Number(o.count) > 0)
        .map((o) => Number(o.heroid))
    );
    const theyHaveMyWish = (item.haveShards || []).some((o) => Number(o.count) > 0 && myWishIds.has(Number(o.heroid)));
    const itemWishes = Array.isArray(item.wantWishes) && item.wantWishes.length
      ? item.wantWishes
      : [{ heroid: item.wantHeroId, curCount: item.curCount, maxCount: item.maxCount }];
    const theyWantMyOffer = itemWishes.some(
      (w) => myOfferIds.has(Number(w.heroid)) && (Number(w.maxCount) || 50) - (Number(w.curCount) || 0) > 0
    );
    return {
      is2Way: theyHaveMyWish && theyWantMyOffer,
      theyHaveMyWish,
      theyWantMyOffer,
    };
  }

  function getTradableHeroes() {
    if (!STATE.hub || !Array.isArray(STATE.hub.shikigami)) return [];
    return STATE.hub.shikigami.filter((h) => ["UR", "SP", "SSR", "SR"].includes(h.rarity));
  }

  function closeShardModal() {
    const ov = document.getElementById("shardModalOverlay");
    if (ov) ov.hidden = true;
  }

  function openShardPostModal(seed = null) {
    if (!STATE.authUser) {
      setPendingTradeResume({ type: "post", seed: seed || null });
      openAuthModal();
      return;
    }
    const isEditingExisting = Boolean(seed && seed.id);
    if (!isEditingExisting && !hasValidPersonalShardVault()) {
      redirectToVaultSetupForAction({ type: "post", seed: seed || null });
      return;
    }
    const ov = document.getElementById("shardModalOverlay");
    const titleEl = document.getElementById("shardModalTitle");
    const bodyEl = document.getElementById("shardModalBody");
    if (!ov || !bodyEl || !STATE.hub) return;
    if (titleEl) titleEl.textContent = ui("shardEditModalTitle");

    const heroes = getTradableHeroes();
    const seedWishes =
      Array.isArray(seed?.wantWishes) && seed.wantWishes.length
        ? seed.wantWishes.map((w) => ({
            heroid: Number(w.heroid),
            curCount: Number(w.curCount) || 0,
            maxCount: Number(w.maxCount) || getDefaultMaxShards(findHeroById(w.heroid)),
          }))
        : seed?.wantHeroId
        ? [
            {
              heroid: Number(seed.wantHeroId),
              curCount: seed.curCount ?? 0,
              maxCount: seed.maxCount ?? getDefaultMaxShards(findHeroById(seed.wantHeroId)),
            },
          ]
        : Array.isArray(STATE.shardVault.wishes) && STATE.shardVault.wishes.length
        ? STATE.shardVault.wishes.slice(0, 4).map((w) => ({
            heroid: Number(w.heroid),
            curCount: Number(w.curCount) || 0,
            maxCount: Number(w.maxCount) || getDefaultMaxShards(findHeroById(w.heroid)),
          }))
        : [{ heroid: Number(heroes[0]?.heroid || 596), curCount: 0, maxCount: 50 }];

    const nextUnpickedHeroId = (list) => {
      const used = new Set((list || []).map((w) => Number(w.heroid)));
      const found = heroes.find((h) => !used.has(Number(h.heroid)));
      return Number(found?.heroid || heroes[0]?.heroid || 596);
    };

    const draft = {
      id: seed?.id || "",
      wishes: seedWishes,
      addWantHeroId: nextUnpickedHeroId(seedWishes),
      wantQ: "",
      server: seed?.server || STATE.shardVault.server || "global",
      guildRule: seed?.guildRule || STATE.shardVault.guildRule || "flexible",
      ratio: seed?.ratio || STATE.shardVault.ratio || "1:1",
      ign: seed?.ign || STATE.shardVault.ign || "",
      guildName: seed?.guildName || STATE.shardVault.guildName || "",
      contactUrl: seed?.contactUrl || STATE.shardVault.contactUrl || "",
      note: seed?.note || STATE.shardVault.note || "",
    };

    const renderModalForm = () => {
      if (!draft.wishes.length) {
        draft.wishes.push({ heroid: Number(heroes[0]?.heroid || 596), curCount: 0, maxCount: 50 });
      }
      const wantPool = draft.wantQ
        ? heroes.filter((h) => matchesHeroQuery(h, draft.wantQ) || Number(h.heroid) === Number(draft.addWantHeroId))
        : heroes;

      bodyEl.innerHTML = `
        <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
          <span style="font-size:12.5px;color:var(--text-secondary);">${esc(ui("shardBannerDesc"))}</span>
          <button type="button" id="btnModalFillVault" class="btn btn-xs">
            <span>${esc(ui("shardLoadFromVaultBtn"))}</span>
          </button>
        </div>

        <div>
          <div class="section-kicker" style="margin-bottom:7px;">${esc(ui("shardVaultWishesTitle"))}</div>
          <div class="wish-add-bar">
            <input type="search" id="modalWantSearch" class="vault-input wish-add-search" value="${esc(
              draft.wantQ || ""
            )}" placeholder="${esc(ui("heroSearchPlaceholder"))}" />
            <select id="modalWantSelect" class="vault-input wish-add-select">
              ${wantPool
                .map(
                  (h) =>
                    `<option value="${h.heroid}" ${Number(h.heroid) === Number(draft.addWantHeroId) ? "selected" : ""}>[${esc(
                      h.is_collab ? `${h.rarity} • ${ui("collabTag")}` : h.rarity
                    )}] ${esc(t(h.name))}</option>`
                )
                .join("")}
            </select>
            <button type="button" id="btnModalAddWish" class="btn btn-xs btn-primary wish-add-btn" ${draft.wishes.length >= 4 ? "disabled" : ""}>
              <span>${esc(ui("shardAddWishBtn"))}</span>
            </button>
          </div>
          <div class="vault-wish-rows">
            ${draft.wishes
              .map((w, idx) => {
                const wh = findHeroById(w.heroid);
                if (!wh) return "";
                const pct = Math.min(100, Math.round(((Number(w.curCount) || 0) / Math.max(1, Number(w.maxCount) || 50)) * 100));
                return `
                  <div class="vault-wish-item">
                    <div class="vault-wish-left" style="flex:1;min-width:200px;">
                      <img src="${esc(wh.avatar_url)}" alt="${esc(t(wh.name))}" />
                      <div style="flex:1;min-width:0;">
                        <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-bottom:4px;">
                          <span style="font-size:13.5px;font-weight:700;">${esc(t(wh.name))}</span>
                          ${renderMissingShardBadge(w.curCount, w.maxCount, "is-compact")}
                        </div>
                        <div class="shard-progress-track" style="height:17px;">
                          <div class="shard-progress-fill" style="width:${pct}%;"></div>
                          <div class="shard-progress-label" style="font-size:10.8px;">${w.curCount} / ${w.maxCount}</div>
                        </div>
                      </div>
                    </div>
                    <div class="vault-num-pair">
                      <input type="number" class="vault-mini-num" min="0" max="80" value="${w.curCount}" data-mwish-cur="${idx}" />
                      <span>/</span>
                      <input type="number" class="vault-mini-num" min="1" max="80" value="${w.maxCount}" data-mwish-max="${idx}" />
                      ${
                        draft.wishes.length > 1
                          ? `<button type="button" class="vault-remove-x" data-mwish-rm="${idx}">×</button>`
                          : ""
                      }
                    </div>
                  </div>`;
              })
              .join("")}
          </div>
          <div class="vault-attached-proof" style="margin-top:9px;">${esc(ui("shardModalVaultManagedNote"))}</div>
        </div>

        <div class="vault-form-grid">
          <div class="vault-field">
            <label>${esc(ui("shardIgnLabel"))}</label>
            <input type="text" id="modalIgn" class="vault-input" value="${esc(draft.ign)}" placeholder="${esc(ui("shardIgnPlaceholder"))}" />
          </div>
          <div class="vault-field">
            <label>${esc(ui("shardGuildNameLabel"))}</label>
            <input type="text" id="modalGuildName" class="vault-input" value="${esc(draft.guildName)}" placeholder="${esc(ui("shardGuildNamePlaceholder"))}" />
          </div>
          <div class="vault-field">
            <label>${esc(ui("shardServerLabel"))}</label>
            <select id="modalServer" class="vault-input">
              ${["global", "asia", "cn", "jp", "twhk"]
                .map((sv) => `<option value="${sv}" ${draft.server === sv ? "selected" : ""}>${esc(getShardServerLabel(sv))}</option>`)
                .join("")}
            </select>
          </div>
          <div class="vault-field">
            <label>${esc(ui("shardGuildRuleLabel"))}</label>
            <select id="modalGuildRule" class="vault-input">
              ${["can_move", "stay_here", "flexible", "friend_3"]
                .map((gr) => `<option value="${gr}" ${draft.guildRule === gr ? "selected" : ""}>${esc(getShardGuildRuleLabel(gr))}</option>`)
                .join("")}
            </select>
          </div>
          <div class="vault-field">
            <label>${esc(ui("shardRatioLabel"))}</label>
            <select id="modalRatio" class="vault-input">
              ${["1:1", "1:2", "2:1", "flex"]
                .map((rt) => `<option value="${rt}" ${draft.ratio === rt ? "selected" : ""}>${esc(getShardRatioLabel(rt))}</option>`)
                .join("")}
            </select>
          </div>
          <div class="vault-field">
            <label>${esc(ui("shardContactLabel"))}</label>
            <input type="text" id="modalContact" class="vault-input" value="${esc(draft.contactUrl)}" placeholder="${esc(ui("shardContactPlaceholder"))}" />
          </div>
          <div class="vault-field is-full">
            <label>${esc(ui("shardNoteLabel"))}</label>
            <input type="text" id="modalNote" class="vault-input" value="${esc(draft.note)}" placeholder="${esc(ui("shardNotePlaceholder"))}" />
          </div>
        </div>

        <div style="display:flex;justify-content:flex-end;gap:10px;padding-top:4px;">
          <button type="button" id="btnCancelShardPost" class="btn">${esc(ui("ariaClose"))}</button>
          <button type="button" id="btnSubmitShardPost" class="btn btn-primary">${esc(ui("shardSubmitPostBtn"))}</button>
        </div>
      `;

      const syncTextDraft = () => {
        draft.ign = bodyEl.querySelector("#modalIgn")?.value || "";
        draft.guildName = bodyEl.querySelector("#modalGuildName")?.value || "";
        draft.server = bodyEl.querySelector("#modalServer")?.value || "global";
        draft.guildRule = bodyEl.querySelector("#modalGuildRule")?.value || "flexible";
        draft.ratio = bodyEl.querySelector("#modalRatio")?.value || "1:1";
        draft.contactUrl = bodyEl.querySelector("#modalContact")?.value || "";
        draft.note = bodyEl.querySelector("#modalNote")?.value || "";
      };

      bodyEl.querySelector("#btnModalFillVault")?.addEventListener("click", () => {
        const v = STATE.shardVault;
        if (Array.isArray(v.wishes) && v.wishes.length) {
          draft.wishes = v.wishes.slice(0, 4).map((w) => ({
            heroid: Number(w.heroid),
            curCount: Number(w.curCount) || 0,
            maxCount: Number(w.maxCount) || getDefaultMaxShards(findHeroById(w.heroid)),
          }));
          draft.addWantHeroId = nextUnpickedHeroId(draft.wishes);
        }
        draft.ign = v.ign || draft.ign;
        draft.guildName = v.guildName || draft.guildName;
        draft.server = v.server || draft.server;
        draft.guildRule = v.guildRule || draft.guildRule;
        draft.ratio = v.ratio || draft.ratio;
        draft.contactUrl = v.contactUrl || draft.contactUrl;
        draft.note = v.note || draft.note;
        renderModalForm();
      });

      bodyEl.querySelector("#modalWantSearch")?.addEventListener("input", (e) => {
        syncTextDraft();
        draft.wantQ = e.target.value;
        const firstHit = heroes.find((h) => matchesHeroQuery(h, draft.wantQ));
        if (draft.wantQ.trim() && firstHit) {
          draft.addWantHeroId = Number(firstHit.heroid);
        }
        renderModalForm();
        const inp = bodyEl.querySelector("#modalWantSearch");
        if (inp) {
          inp.focus();
          const len = inp.value.length;
          inp.setSelectionRange(len, len);
        }
      });

      bodyEl.querySelector("#modalWantSelect")?.addEventListener("change", (e) => {
        draft.addWantHeroId = Number(e.target.value);
      });

      bodyEl.querySelector("#btnModalAddWish")?.addEventListener("click", () => {
        syncTextDraft();
        const hid = Number(bodyEl.querySelector("#modalWantSelect")?.value || draft.addWantHeroId);
        if (!hid || draft.wishes.length >= 4) return;
        const existingIdx = draft.wishes.findIndex((w) => Number(w.heroid) === hid);
        if (existingIdx < 0) {
          const nh = findHeroById(hid);
          draft.wishes.push({ heroid: hid, curCount: 0, maxCount: getDefaultMaxShards(nh) });
        }
        draft.wantQ = "";
        draft.addWantHeroId = nextUnpickedHeroId(draft.wishes);
        renderModalForm();
      });

      bodyEl.querySelectorAll("[data-mwish-cur]").forEach((inp) => {
        inp.addEventListener("change", (e) => {
          syncTextDraft();
          const idx = Number(inp.dataset.mwishCur);
          if (draft.wishes[idx]) {
            draft.wishes[idx].curCount = Math.min(draft.wishes[idx].maxCount, Math.max(0, Number(e.target.value) || 0));
            renderModalForm();
          }
        });
      });

      bodyEl.querySelectorAll("[data-mwish-max]").forEach((inp) => {
        inp.addEventListener("change", (e) => {
          syncTextDraft();
          const idx = Number(inp.dataset.mwishMax);
          if (draft.wishes[idx]) {
            draft.wishes[idx].maxCount = Math.max(1, Math.min(80, Number(e.target.value) || 50));
            draft.wishes[idx].curCount = Math.min(draft.wishes[idx].curCount, draft.wishes[idx].maxCount);
            renderModalForm();
          }
        });
      });

      bodyEl.querySelectorAll("[data-mwish-rm]").forEach((btn) => {
        btn.addEventListener("click", () => {
          syncTextDraft();
          const idx = Number(btn.dataset.mwishRm);
          if (draft.wishes.length > 1) {
            draft.wishes.splice(idx, 1);
            draft.addWantHeroId = nextUnpickedHeroId(draft.wishes);
            renderModalForm();
          }
        });
      });

      bodyEl.querySelector("#btnCancelShardPost")?.addEventListener("click", closeShardModal);

      bodyEl.querySelector("#btnSubmitShardPost")?.addEventListener("click", async () => {
        syncTextDraft();
        if (!draft.ign.trim()) {
          showToast(ui("toastShardIgnReq"));
          bodyEl.querySelector("#modalIgn")?.focus();
          return;
        }
        await publishShardListing(draft);
        closeShardModal();
      });
    };

    renderModalForm();
    ov.hidden = false;
  }

  async function publishShardListing(draft) {
    if (!STATE.sbClient || !STATE.authUser) {
      openAuthModal();
      return;
    }

    const cleanWishes = normalizeWishTargets(draft.wishes, draft.wantHeroId, draft.curCount, draft.maxCount);
    if (!cleanWishes.length) return;
    if (!(STATE.shardVault.offers || []).some((o) => Number(o.count) > 0)) {
      showToast(ui("toastShardOffersReq"));
      return;
    }
    const primaryWish = cleanWishes[0];
    const wishIdSet = new Set(cleanWishes.map((w) => Number(w.heroid)));

    STATE.shardVault.ign = draft.ign.trim();
    STATE.shardVault.guildName = (draft.guildName || "").trim();
    STATE.shardVault.server = draft.server;
    STATE.shardVault.guildRule = draft.guildRule;
    STATE.shardVault.ratio = draft.ratio;
    STATE.shardVault.contactUrl = (draft.contactUrl || "").trim();
    STATE.shardVault.note = (draft.note || "").trim();
    STATE.shardVault.wishes = cleanWishes.map((w) => ({ ...w }));
    STATE.shardVault.offers = (STATE.shardVault.offers || []).filter((o) => !wishIdSet.has(Number(o.heroid)));
    saveShardVaultLocal();

    const uInfo = getAuthUserDisplay(STATE.authUser);
    const prevListing = draft.id ? STATE.shardListings.find((x) => x.id === draft.id) : null;
    const prevResMap = {};
    if (prevListing && Array.isArray(prevListing.haveShards)) {
      prevListing.haveShards.forEach((po) => {
        prevResMap[Number(po.heroid)] = Number(po.reserved) || 0;
      });
    }
    const vaultLinkedShards = (STATE.shardVault.offers || [])
      .filter((o) => Number(o.heroid) > 0 && !wishIdSet.has(Number(o.heroid)))
      .slice(0, 24)
      .map((o) => ({
        heroid: Number(o.heroid),
        count: Math.min(999, Math.max(0, Number(o.count) ?? 1)),
        reserved: prevResMap[Number(o.heroid)] || 0,
      }));
    const rowPayload = {
      user_id: STATE.authUser.id,
      author_name: uInfo.name,
      author_avatar: "",
      auth_provider: uInfo.provider,
      want_hero_id: Number(primaryWish.heroid),
      cur_count: primaryWish.curCount,
      max_count: primaryWish.maxCount,
      want_wishes: cleanWishes,
      bowl_opened: primaryWish.curCount > 0,
      have_shards: vaultLinkedShards,
      server: ["global", "asia", "cn", "jp", "twhk"].includes(draft.server) ? draft.server : "global",
      guild_rule: ["can_move", "stay_here", "flexible", "friend_3"].includes(draft.guildRule) ? draft.guildRule : "flexible",
      ratio: ["1:1", "1:2", "2:1", "flex"].includes(draft.ratio) ? draft.ratio : "1:1",
      ign: draft.ign.trim().slice(0, 60),
      guild_name: (draft.guildName || "").trim().slice(0, 60),
      contact_url: (draft.contactUrl || "").trim().slice(0, 200),
      note: (draft.note || "").trim().slice(0, 200),
    };

    try {
      let savedId = draft.id || "";
      let errObj = null;
      if (draft.id) {
        const { error } = await STATE.sbClient
          .from("shard_listings")
          .update(rowPayload)
          .eq("id", draft.id)
          .eq("user_id", STATE.authUser.id);
        errObj = error;
      } else {
        const { data: insRow, error } = await STATE.sbClient.from("shard_listings").insert(rowPayload).select("id").maybeSingle();
        if (insRow?.id) savedId = insRow.id;
        errObj = error;
      }
      if (errObj) {
        if (String(errObj.message || "").includes("Maximum 6")) {
          showToast(ui("toastQuotaReached"));
        }
        return;
      }
      mongoApiFetch("/api/db/shards", {
        method: "POST",
        auth: true,
        body: {
          action: "save_listing",
          listing: {
            id: savedId,
            wantWishes: cleanWishes,
            server: rowPayload.server,
            guildRule: rowPayload.guild_rule,
            ratio: rowPayload.ratio,
            ign: rowPayload.ign,
            guildName: rowPayload.guild_name,
            contactUrl: rowPayload.contact_url,
            note: rowPayload.note,
          },
        },
      });
      await fetchShardListings();
      STATE.shardFilter.subtab = "board";
      renderViewport();
      showToast(ui("toastShardSaved"));
    } catch {}
  }

  async function exportShardPosterPng() {
    const v = STATE.shardVault;
    const wishes = (v.wishes || []).filter((w) => findHeroById(w.heroid));
    const offers = (v.offers || []).filter((o) => findHeroById(o.heroid));

    const loadImg = (src) =>
      new Promise((resolve) => {
        const im = new Image();
        im.crossOrigin = "anonymous";
        im.onload = () => resolve(im);
        im.onerror = () => resolve(null);
        im.src = src;
      });

    const uniqueUrls = new Set();
    wishes.forEach((w) => {
      const h = findHeroById(w.heroid);
      if (h?.avatar_url) uniqueUrls.add(h.avatar_url);
    });
    offers.forEach((o) => {
      const h = findHeroById(o.heroid);
      if (h?.avatar_url) uniqueUrls.add(h.avatar_url);
    });
    uniqueUrls.add("/assets/icons/guild_icon.png");

    const imgMap = {};
    await Promise.all(
      Array.from(uniqueUrls).map(async (u) => {
        imgMap[u] = await loadImg(u);
      })
    );

    const W = 1160;
    const wishRows = Math.max(1, Math.ceil(wishes.length / 2));
    const offerCols = 4;
    const offerRows = Math.max(1, Math.ceil(Math.max(1, offers.length) / offerCols));
    const H = 195 + wishRows * 108 + 70 + offerRows * 68 + (v.note ? 58 : 0) + 64;

    const dpr = 2;
    const canvas = document.createElement("canvas");
    canvas.width = W * dpr;
    canvas.height = H * dpr;
    const ctx = canvas.getContext("2d");
    ctx.scale(dpr, dpr);

    const rRect = (x, y, w, h, r) => {
      ctx.beginPath();
      ctx.moveTo(x + r, y);
      ctx.arcTo(x + w, y, x + w, y + h, r);
      ctx.arcTo(x + w, y + h, x, y + h, r);
      ctx.arcTo(x, y + h, x, y, r);
      ctx.arcTo(x, y, x + w, y, r);
      ctx.closePath();
    };

    // Dark Heian Lacquer Background
    const bgGrad = ctx.createLinearGradient(0, 0, W, H);
    bgGrad.addColorStop(0, "#100e0b");
    bgGrad.addColorStop(0.5, "#191510");
    bgGrad.addColorStop(1, "#0e0c0a");
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, W, H);

    // Double Gold Border
    rRect(14, 14, W - 28, H - 28, 16);
    ctx.strokeStyle = "rgba(208, 165, 88, 0.72)";
    ctx.lineWidth = 2;
    ctx.stroke();

    rRect(21, 21, W - 42, H - 42, 12);
    ctx.strokeStyle = "rgba(208, 165, 88, 0.22)";
    ctx.lineWidth = 1;
    ctx.stroke();

    // Header Section
    const torii = imgMap["/assets/icons/guild_icon.png"];
    if (torii) ctx.drawImage(torii, 42, 38, 52, 52);

    ctx.fillStyle = "#f4d58d";
    ctx.font = "700 22px 'Be Vietnam Pro', 'Noto Sans SC', sans-serif";
    ctx.fillText(ui("shardPosterHeader"), 108, 62);

    const ignDisplay = v.ign?.trim() || "Onmyoji";
    const metaLine = [
      ignDisplay,
      v.guildName ? `[${v.guildName.trim()}]` : "",
      getShardServerLabel(v.server),
      getShardGuildRuleLabel(v.guildRule),
      getShardRatioLabel(v.ratio),
    ]
      .filter(Boolean)
      .join("  •  ");
    ctx.fillStyle = "#d4c7b0";
    ctx.font = "600 14.5px 'Be Vietnam Pro', 'Noto Sans SC', sans-serif";
    ctx.fillText(metaLine, 108, 87);

    ctx.strokeStyle = "rgba(208, 165, 88, 0.28)";
    ctx.beginPath();
    ctx.moveTo(42, 110);
    ctx.lineTo(W - 42, 110);
    ctx.stroke();

    // Section 1: Wishing For
    let curY = 138;
    ctx.fillStyle = "#e8be6b";
    ctx.font = "700 13.5px 'Be Vietnam Pro', 'Noto Sans SC', sans-serif";
    ctx.fillText(`◆ ${ui("shardWishingLabel")}`, 42, curY);
    curY += 16;

    const cardW = (W - 84 - 18) / 2;
    wishes.forEach((w, idx) => {
      const hero = findHeroById(w.heroid);
      if (!hero) return;
      const col = idx % 2;
      const row = Math.floor(idx / 2);
      const cx = 42 + col * (cardW + 18);
      const cy = curY + row * 106;

      rRect(cx, cy, cardW, 94, 12);
      ctx.fillStyle = "rgba(33, 28, 21, 0.92)";
      ctx.fill();
      ctx.strokeStyle = "rgba(216, 170, 88, 0.55)";
      ctx.lineWidth = 1.4;
      ctx.stroke();

      // Circular Avatar
      const av = imgMap[hero.avatar_url];
      const ax = cx + 45;
      const ay = cy + 47;
      ctx.save();
      ctx.beginPath();
      ctx.arc(ax, ay, 30, 0, Math.PI * 2);
      ctx.closePath();
      ctx.clip();
      if (av) ctx.drawImage(av, ax - 30, ay - 30, 60, 60);
      ctx.restore();

      ctx.beginPath();
      ctx.arc(ax, ay, 31, 0, Math.PI * 2);
      ctx.strokeStyle = "#e8be6b";
      ctx.lineWidth = 2.4;
      ctx.stroke();

      // Name + Missing shard count highlight
      ctx.fillStyle = "#fff8eb";
      ctx.font = "700 16px 'Be Vietnam Pro', 'Noto Sans SC', sans-serif";
      const hName = `[${hero.is_collab ? ui("collabTag") : hero.rarity}] ${t(hero.name)}`;
      ctx.fillText(hName.slice(0, 32), cx + 90, cy + 31);

      const remCnt = Math.max(0, (Number(w.maxCount) || 50) - (Number(w.curCount) || 0));
      const missTxt = remCnt > 0 ? `${ui("shardRemainPrefix")} ${remCnt} ${ui("shardPieceUnit")}` : `✓ ${ui("shardCompleteTag")}`;
      ctx.font = "700 12.5px 'Be Vietnam Pro', 'Noto Sans SC', sans-serif";
      const mtw = ctx.measureText(missTxt).width + 16;
      rRect(cx + 90, cy + 36, mtw, 20, 6);
      ctx.fillStyle = remCnt > 0 ? "rgba(224, 82, 54, 0.26)" : "rgba(39, 174, 122, 0.24)";
      ctx.fill();
      ctx.strokeStyle = remCnt > 0 ? "rgba(235, 110, 82, 0.65)" : "rgba(74, 222, 128, 0.55)";
      ctx.lineWidth = 1;
      ctx.stroke();
      ctx.fillStyle = remCnt > 0 ? "#ffb09c" : "#6ee7b7";
      ctx.fillText(missTxt, cx + 98, cy + 50.5);

      // Golden Progress Bar
      const bx = cx + 90;
      const by = cy + 60;
      const bw = cardW - 108;
      const bh = 20;
      rRect(bx, by, bw, bh, 10);
      ctx.fillStyle = "#110e0a";
      ctx.fill();
      ctx.strokeStyle = "rgba(215, 168, 85, 0.45)";
      ctx.lineWidth = 1;
      ctx.stroke();

      const fillPct = Math.min(1, Math.max(0, (Number(w.curCount) || 0) / Math.max(1, Number(w.maxCount) || 50)));
      if (fillPct > 0) {
        rRect(bx, by, Math.max(14, bw * fillPct), bh, 10);
        const pGrad = ctx.createLinearGradient(bx, by, bx + bw, by);
        pGrad.addColorStop(0, "#915f17");
        pGrad.addColorStop(0.65, "#cf983d");
        pGrad.addColorStop(1, "#f4d78a");
        ctx.fillStyle = pGrad;
        ctx.fill();
      }

      ctx.fillStyle = "#fff9ed";
      ctx.font = "700 12px 'JetBrains Mono', monospace";
      const fracTxt = `${w.curCount} / ${w.maxCount}`;
      const tw = ctx.measureText(fracTxt).width;
      ctx.fillText(fracTxt, bx + (bw - tw) / 2, by + 14.5);
    });

    curY += wishRows * 106 + 26;

    // Section 2: Offering Shards
    ctx.fillStyle = "#e8be6b";
    ctx.font = "700 13.5px 'Be Vietnam Pro', 'Noto Sans SC', sans-serif";
    ctx.fillText(`◆ ${ui("shardOfferingLabel")}`, 42, curY);
    curY += 16;

    const tileW = (W - 84 - (offerCols - 1) * 12) / offerCols;
    offers.forEach((o, idx) => {
      const hero = findHeroById(o.heroid);
      if (!hero) return;
      const col = idx % offerCols;
      const row = Math.floor(idx / offerCols);
      const tx = 42 + col * (tileW + 12);
      const ty = curY + row * 66;

      rRect(tx, ty, tileW, 56, 10);
      ctx.fillStyle = "rgba(28, 24, 19, 0.92)";
      ctx.fill();
      ctx.strokeStyle = "rgba(200, 157, 84, 0.34)";
      ctx.lineWidth = 1;
      ctx.stroke();

      const av = imgMap[hero.avatar_url];
      const ax = tx + 28;
      const ay = ty + 28;
      ctx.save();
      ctx.beginPath();
      ctx.arc(ax, ay, 20, 0, Math.PI * 2);
      ctx.closePath();
      ctx.clip();
      if (av) ctx.drawImage(av, ax - 20, ay - 20, 40, 40);
      ctx.restore();

      ctx.beginPath();
      ctx.arc(ax, ay, 20.5, 0, Math.PI * 2);
      ctx.strokeStyle = "#d6a756";
      ctx.lineWidth = 1.5;
      ctx.stroke();

      ctx.fillStyle = "#f5efe2";
      ctx.font = "600 13px 'Be Vietnam Pro', 'Noto Sans SC', sans-serif";
      ctx.fillText(t(hero.name).slice(0, 15), tx + 56, ty + 33);

      const qtyStr = `×${o.count}`;
      ctx.font = "700 13px 'JetBrains Mono', monospace";
      const qw = ctx.measureText(qtyStr).width + 14;
      rRect(tx + tileW - qw - 9, ty + 16, qw, 24, 6);
      ctx.fillStyle = "rgba(215, 168, 85, 0.18)";
      ctx.fill();
      ctx.fillStyle = "#f5d386";
      ctx.fillText(qtyStr, tx + tileW - qw - 2, ty + 32.5);
    });

    curY += offerRows * 66 + 14;

    if (v.note) {
      rRect(42, curY, W - 84, 40, 8);
      ctx.fillStyle = "rgba(215, 168, 85, 0.09)";
      ctx.fill();
      ctx.fillStyle = "#e3d6be";
      ctx.font = "500 13px 'Be Vietnam Pro', 'Noto Sans SC', sans-serif";
      ctx.fillText(v.note.slice(0, 110), 56, curY + 25);
      curY += 54;
    }

    // Footer
    ctx.fillStyle = "rgba(212, 199, 176, 0.65)";
    ctx.font = "500 12px 'Be Vietnam Pro', 'Noto Sans SC', sans-serif";
    ctx.fillText(ui("shardPosterFooter"), 42, H - 30);
    if (v.contactUrl) {
      const cw = ctx.measureText(v.contactUrl).width;
      ctx.fillText(v.contactUrl, W - 42 - cw, H - 30);
    }

    canvas.toBlob((blob) => {
      if (!blob) return;
      const u = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = u;
      a.download = `bang-doi-manh-onmyoji-${Date.now().toString(36)}.png`;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(u), 2000);
      showToast(ui("toastPosterReady"));
    }, "image/png");
  }

  function buildFacebookShardPostText() {
    const v = STATE.shardVault;
    const wishesLines = (v.wishes || [])
      .map((w) => {
        const h = findHeroById(w.heroid);
        if (!h) return "";
        const rem = Math.max(0, (Number(w.maxCount) || 50) - (Number(w.curCount) || 0));
        const remLabel = rem > 0 ? `${ui("shardRemainPrefix")} ${rem} ${ui("shardPieceUnit")}` : ui("shardCompleteTag");
        return `• [${h.is_collab ? ui("collabTag") : h.rarity}] ${t(h.name)}: ${w.curCount}/${w.maxCount} (${remLabel})`;
      })
      .filter(Boolean)
      .join("\n");

    const offersLines = (v.offers || [])
      .map((o) => {
        const h = findHeroById(o.heroid);
        return h ? `${t(h.name)} ×${o.count}` : "";
      })
      .filter(Boolean)
      .join(" | ");

    return [
      `【${ui("shardPosterHeader")}】`,
      `• ${v.ign || "Onmyoji"} ${v.guildName ? `(${v.guildName})` : ""} — ${getShardServerLabel(v.server)}`,
      `• ${getShardGuildRuleLabel(v.guildRule)} • ${getShardRatioLabel(v.ratio)}`,
      "",
      `◆ ${ui("shardWishingLabel")}:`,
      wishesLines || "—",
      "",
      `◆ ${ui("shardOfferingLabel")}:`,
      offersLines || ui("shardNoOffersHint"),
      v.note ? `\n• ${v.note}` : "",
      v.contactUrl ? `• ${v.contactUrl}` : "",
    ]
      .filter((line) => line !== null)
      .join("\n")
      .trim();
  }

  function renderMissingShardBadge(curCount, maxCount, extraClass = "") {
    const remain = Math.max(0, (Number(maxCount) || 50) - (Number(curCount) || 0));
    if (remain <= 0) {
      return `<div class="wish-missing-callout is-complete ${extraClass}">
        <span class="wish-missing-check">✓</span>
        <span>${esc(ui("shardCompleteTag"))}</span>
      </div>`;
    }
    return `<div class="wish-missing-callout ${extraClass}">
      <span class="wish-missing-icon">${ICONS.shardCrystal}</span>
      <span class="wish-missing-prefix">${esc(ui("shardRemainPrefix"))}</span>
      <strong class="wish-missing-num">${remain}</strong>
      <span class="wish-missing-unit">${esc(ui("shardPieceUnit"))}</span>
    </div>`;
  }

  function closeTradeReqModal() {
    const ov = document.getElementById("tradeReqModalOverlay");
    if (ov) ov.hidden = true;
  }

  function openTradeRequestModal(listing, preselectedOfferHid = 0) {
    if (!listing) return;
    if (!STATE.authUser) {
      setPendingTradeResume({ type: "trade", listingId: listing.id, offerHid: preselectedOfferHid });
      openAuthModal();
      return;
    }
    if (listing.userId === STATE.authUser.id) return;
    if (!hasValidPersonalShardVault()) {
      redirectToVaultSetupForAction({ type: "trade", listingId: listing.id, offerHid: preselectedOfferHid });
      return;
    }
    const ov = document.getElementById("tradeReqModalOverlay");
    const kickerEl = document.getElementById("tradeReqModalKicker");
    const bodyEl = document.getElementById("tradeReqModalBody");
    if (!ov || !bodyEl) return;
    if (kickerEl) kickerEl.textContent = ui("tradeModalTitle");

    const myVaultOffers = (STATE.shardVault.offers || []).filter((o) => Number(o.heroid) > 0 && Number(o.count) > 0);
    const myOfferMap = new Map(myVaultOffers.map((o) => [Number(o.heroid), Number(o.count)]));

    const listingWishes =
      Array.isArray(listing.wantWishes) && listing.wantWishes.length
        ? listing.wantWishes
        : [{ heroid: listing.wantHeroId, curCount: listing.curCount, maxCount: listing.maxCount }];
    const eligibleGiveWishes = listingWishes.filter((w) => {
      const hid = Number(w.heroid);
      const myCnt = myOfferMap.get(hid) || 0;
      const remain = (Number(w.maxCount) || 50) - (Number(w.curCount) || 0);
      return myCnt > 0 && remain > 0;
    });

    const offers = Array.isArray(listing.haveShards) ? listing.haveShards : [];
    const pickValidOfferHid = (giveHid, preferredHid = 0) => {
      if (
        preferredHid &&
        Number(preferredHid) !== Number(giveHid) &&
        offers.some((o) => Number(o.heroid) === Number(preferredHid) && Number(o.count) > 0)
      ) {
        return Number(preferredHid);
      }
      const availOther = offers.find((o) => Number(o.count) > 0 && Number(o.heroid) !== Number(giveHid));
      return availOther ? Number(availOther.heroid) : 0;
    };

    const initGiveHid = eligibleGiveWishes.length ? Number(eligibleGiveWishes[0].heroid) : 0;
    const initHid = pickValidOfferHid(initGiveHid, preselectedOfferHid);

    const form = {
      giveHeroId: initGiveHid,
      offerHeroId: initHid,
      qty: 10,
      ign: STATE.shardVault.ign || getAuthUserDisplay(STATE.authUser).name || "",
      contact: STATE.shardVault.contactUrl || "",
      msg: "",
    };

    const getSelectedGiveWish = () =>
      listingWishes.find((w) => Number(w.heroid) === Number(form.giveHeroId)) || null;

    const getMaxAllowedQty = () => {
      if (!form.giveHeroId) return 0;
      const myOwnedOfGive = myOfferMap.get(Number(form.giveHeroId)) || 0;
      if (myOwnedOfGive <= 0) return 0;
      const gw = getSelectedGiveWish();
      const wishRemain = gw ? Math.max(0, (Number(gw.maxCount) || 50) - (Number(gw.curCount) || 0)) : 0;
      if (wishRemain <= 0) return 0;
      const giveCap = Math.min(wishRemain, myOwnedOfGive);
      if (!offers.length) return giveCap;
      if (!form.offerHeroId || Number(form.offerHeroId) === Number(form.giveHeroId)) return 0;
      const found = offers.find((o) => Number(o.heroid) === Number(form.offerHeroId));
      const avail = found ? Math.max(0, Number(found.count) || 0) : 0;
      if (avail <= 0) return 0;
      return Math.min(avail, giveCap);
    };
    const initMax = getMaxAllowedQty();
    form.qty = initMax > 0 ? Math.min(form.qty, initMax) : 0;

    const paintModal = () => {
      if (form.giveHeroId && Number(form.offerHeroId) === Number(form.giveHeroId)) {
        form.offerHeroId = pickValidOfferHid(form.giveHeroId, 0);
      }
      const maxAllowed = getMaxAllowedQty();
      if (maxAllowed <= 0) {
        form.qty = 0;
      } else {
        if (form.qty <= 0) form.qty = Math.min(10, maxAllowed);
        if (form.qty > maxAllowed) form.qty = maxAllowed;
      }
      const hasMatchingShard = eligibleGiveWishes.length > 0 && form.giveHeroId > 0;
      const canSubmitTrade =
        hasMatchingShard &&
        maxAllowed >= 1 &&
        form.qty >= 1 &&
        form.qty <= maxAllowed &&
        (!offers.length || (form.offerHeroId > 0 && Number(form.offerHeroId) !== Number(form.giveHeroId)));

      bodyEl.innerHTML = `
        <div class="vault-field">
          <label>${esc(ui("tradeYouGiveLabel"))} (${esc(listing.ign)})</label>
          <div style="display:flex;flex-direction:column;gap:6px;">
            ${listingWishes
              .map((w) => {
                const wh = findHeroById(w.heroid);
                if (!wh) return "";
                const myCnt = myOfferMap.get(Number(w.heroid)) || 0;
                const wishRemain = Math.max(0, (Number(w.maxCount) || 50) - (Number(w.curCount) || 0));
                const canGive = myCnt > 0 && wishRemain > 0;
                const isSel = canGive && Number(form.giveHeroId) === Number(w.heroid);
                return `
                  <div class="trade-pick-option ${isSel ? "active" : ""} ${!canGive ? "disabled" : ""}" data-pick-give-hid="${
                  canGive ? w.heroid : ""
                }">
                    <div style="display:flex;align-items:center;gap:8px;min-width:0;">
                      <img src="${esc(wh.avatar_url)}" alt="" style="width:30px;height:30px;border-radius:50%;flex-shrink:0;" />
                      <div style="min-width:0;">
                        <div style="font-size:13px;font-weight:700;">${esc(t(wh.name))}</div>
                        <div style="font-size:11px;color:${myCnt > 0 ? "#4ade80" : "#f87171"};font-weight:600;">
                          ${myCnt > 0 ? `${esc(ui("tradeYourVaultHas"))} ${myCnt} ${esc(ui("shardPieceUnit"))}` : esc(ui("tradeYourVaultZero"))}
                        </div>
                      </div>
                    </div>
                    ${renderMissingShardBadge(w.curCount, w.maxCount, "is-compact")}
                  </div>`;
              })
              .join("")}
          </div>
          ${
            !hasMatchingShard
              ? `<div class="trade-missing-wanted-alert">
                  <div>${esc(ui("tradeMissingWantedBanner"))}</div>
                  <div>
                    <button type="button" id="btnJumpUpdateVaultFromModal" class="btn btn-xs btn-primary">${esc(
                      ui("tradeUpdateVaultBtn")
                    )}</button>
                  </div>
                </div>`
              : `<div class="vault-attached-proof">${esc(ui("tradeVaultAttachedNote"))} (${myVaultOffers.length})</div>`
          }
        </div>

        <div class="vault-field">
          <label>${esc(ui("tradeSelectTakeLabel"))}</label>
          <div style="display:flex;flex-direction:column;gap:6px;max-height:190px;overflow-y:auto;">
            ${
              offers.length
                ? offers
                    .map((o) => {
                      const oh = findHeroById(o.heroid);
                      if (!oh) return "";
                      const avail = Math.max(0, Number(o.count) || 0);
                      const resv = Math.max(0, Number(o.reserved) || 0);
                      const pInfo = listing.pendingMap?.[String(o.heroid)];
                      const soldOut = avail <= 0;
                      const isSameHero = form.giveHeroId > 0 && Number(o.heroid) === Number(form.giveHeroId);
                      const blocked = soldOut || isSameHero || !hasMatchingShard;
                      const isSel = !blocked && Number(form.offerHeroId) === Number(o.heroid);
                      return `
                        <div class="trade-pick-option ${isSel ? "active" : ""} ${blocked ? "disabled" : ""}" data-pick-trade-hid="${
                        blocked ? "" : o.heroid
                      }">
                          <div style="display:flex;align-items:center;gap:8px;">
                            <img src="${esc(oh.avatar_url)}" alt="" style="width:30px;height:30px;border-radius:50%;" />
                            <span style="font-size:13px;font-weight:600;">${esc(t(oh.name))}</span>
                          </div>
                          <div style="display:flex;align-items:center;gap:5px;">
                            ${
                              isSameHero
                                ? `<span class="offer-shard-sold">${esc(ui("tradeSameHeroBlocked"))}</span>`
                                : soldOut
                                ? `<span class="offer-shard-sold">${esc(ui("shardStockSoldOut"))}</span>`
                                : `<span class="offer-shard-qty">${esc(ui("shardStockLeftPrefix"))} ${avail}</span>`
                            }
                            ${resv > 0 ? `<span class="offer-shard-reserved">${esc(ui("shardStockLockedPrefix"))} ${resv}</span>` : ""}
                            ${
                              pInfo && pInfo.reqs > 0 && !soldOut
                                ? `<span class="offer-shard-pending">⏳ ${pInfo.reqs} (${pInfo.qty})</span>`
                                : ""
                            }
                          </div>
                        </div>`;
                    })
                    .join("")
                : `<div class="trade-pick-option ${hasMatchingShard ? "active" : "disabled"}" data-pick-trade-hid="${
                    hasMatchingShard ? "0" : ""
                  }"><span>${esc(ui("tradeFlexibleOption"))}</span></div>`
            }
          </div>
        </div>

        <div class="vault-form-grid">
          <div class="vault-field">
            <label>${esc(ui("tradeQtyLabel"))} ${maxAllowed > 0 ? `(1 – ${maxAllowed})` : "(0)"}</label>
            <input type="number" id="trQtyInput" class="vault-input mono" min="${maxAllowed > 0 ? 1 : 0}" max="${maxAllowed}" value="${
        form.qty
      }" ${!canSubmitTrade ? "disabled" : ""} />
          </div>
          <div class="vault-field">
            <label>${esc(ui("shardIgnLabel"))}</label>
            <input type="text" id="trIgnInput" class="vault-input" value="${esc(form.ign)}" placeholder="${esc(ui("shardIgnPlaceholder"))}" ${
        !canSubmitTrade ? "disabled" : ""
      } />
          </div>
          <div class="vault-field is-full">
            <label>${esc(ui("shardContactLabel"))}</label>
            <input type="text" id="trContactInput" class="vault-input" value="${esc(form.contact)}" placeholder="${esc(
        ui("shardContactPlaceholder")
      )}" ${!canSubmitTrade ? "disabled" : ""} />
          </div>
          <div class="vault-field is-full">
            <label>${esc(ui("tradeMsgLabel"))}</label>
            <input type="text" id="trMsgInput" class="vault-input" value="${esc(form.msg)}" placeholder="${esc(ui("tradeMsgPlaceholder"))}" ${
        !canSubmitTrade ? "disabled" : ""
      } />
          </div>
        </div>

        <div style="display:flex;justify-content:flex-end;gap:9px;padding-top:4px;">
          <button type="button" id="btnCancelTradeReq" class="btn">${esc(ui("ariaClose"))}</button>
          <button type="button" id="btnConfirmTradeReq" class="btn btn-primary" ${!canSubmitTrade ? "disabled" : ""}>${esc(
        ui("tradeSubmitBtn")
      )}</button>
        </div>
      `;

      const syncFields = () => {
        if (maxAllowed > 0) {
          form.qty = Math.max(1, Math.min(maxAllowed, Number(bodyEl.querySelector("#trQtyInput")?.value) || 1));
        } else {
          form.qty = 0;
        }
        form.ign = bodyEl.querySelector("#trIgnInput")?.value || "";
        form.contact = bodyEl.querySelector("#trContactInput")?.value || "";
        form.msg = bodyEl.querySelector("#trMsgInput")?.value || "";
      };

      bodyEl.querySelector("#btnJumpUpdateVaultFromModal")?.addEventListener("click", () => {
        closeTradeReqModal();
        redirectToVaultSetupForAction(
          {
            type: "trade",
            listingId: listing.id,
            offerHid: preselectedOfferHid || form.offerHeroId || 0,
          },
          ui("toastRequesterMissingShard")
        );
      });

      bodyEl.querySelectorAll("[data-pick-give-hid]").forEach((el) => {
        el.addEventListener("click", () => {
          const val = el.dataset.pickGiveHid;
          if (!val) return;
          syncFields();
          form.giveHeroId = Number(val);
          if (Number(form.offerHeroId) === Number(form.giveHeroId)) {
            form.offerHeroId = pickValidOfferHid(form.giveHeroId, 0);
          }
          paintModal();
        });
      });

      bodyEl.querySelectorAll("[data-pick-trade-hid]").forEach((el) => {
        el.addEventListener("click", () => {
          const val = el.dataset.pickTradeHid;
          if (val === "") return;
          syncFields();
          form.offerHeroId = Number(val);
          paintModal();
        });
      });

      bodyEl.querySelector("#btnCancelTradeReq")?.addEventListener("click", closeTradeReqModal);

      bodyEl.querySelector("#btnConfirmTradeReq")?.addEventListener("click", async () => {
        syncFields();
        const ownedCnt = myOfferMap.get(Number(form.giveHeroId)) || 0;
        if (!canSubmitTrade || !form.giveHeroId || ownedCnt < form.qty || form.qty < 1) {
          showToast(ui("toastRequesterMissingShard"));
          return;
        }
        if (form.offerHeroId > 0 && Number(form.offerHeroId) === Number(form.giveHeroId)) {
          showToast(ui("toastSameHeroSwap"));
          return;
        }
        if (!form.ign.trim()) {
          showToast(ui("toastShardIgnReq"));
          bodyEl.querySelector("#trIgnInput")?.focus();
          return;
        }
        try {
          if ("Notification" in window && Notification.permission === "default") {
            Notification.requestPermission().catch(() => {});
          }
        } catch {}
        try {
          const { data: insReq, error } = await STATE.sbClient.from("shard_trade_requests").insert({
            listing_id: listing.id,
            owner_id: listing.userId,
            requester_id: STATE.authUser.id,
            want_hero_id: Number(form.giveHeroId),
            offer_hero_id: Number(form.offerHeroId) || 0,
            shard_qty: form.qty,
            requester_ign: form.ign.trim().slice(0, 60),
            requester_contact: form.contact.trim().slice(0, 200),
            message: form.msg.trim().slice(0, 200),
            requester_vault_snapshot: myVaultOffers.slice(0, 24).map((o) => ({
              heroid: Number(o.heroid),
              count: Number(o.count) || 1,
            })),
          }).select("id").maybeSingle();
          if (error) {
            const em = String(error.message || "");
            if (em.includes("WISH_ALREADY_FULL")) {
              showToast(ui("toastWishAlreadyFull"));
              await fetchShardListings();
              mongoApiFetch("/api/db/shards", {
            method: "POST",
            auth: true,
            body: {
              action: "create_trade",
              id: insReq?.id || "",
              listingId: listing.id,
              wantHeroId: Number(form.giveHeroId),
              offerHeroId: Number(form.offerHeroId) || 0,
              shardQty: form.qty,
              requesterIgn: form.ign.trim().slice(0, 60),
              requesterContact: form.contact.trim().slice(0, 200),
              message: form.msg.trim().slice(0, 200),
            },
          });
          closeTradeReqModal();
              if (STATE.view === "shards") renderViewport();
            } else if (em.includes("REQUESTER_INSUFFICIENT_SHARD") || em.includes("INVALID_WANTED_SHARD")) {
              showToast(ui("toastRequesterMissingShard"));
              await loadCloudShardVault();
              paintModal();
            } else if (em.includes("SAME_SHIKIGAMI_SWAP")) {
              showToast(ui("toastSameHeroSwap"));
            } else if (em.includes("INSUFFICIENT_SHARDS")) {
              showToast(ui("toastTradeInsufficient"));
              await fetchShardListings();
            }
            return;
          }
          mongoApiFetch("/api/db/shards", {
            method: "POST",
            auth: true,
            body: {
              action: "create_trade",
              id: insReq?.id || "",
              listingId: listing.id,
              wantHeroId: Number(form.giveHeroId),
              offerHeroId: Number(form.offerHeroId) || 0,
              shardQty: form.qty,
              requesterIgn: form.ign.trim().slice(0, 60),
              requesterContact: form.contact.trim().slice(0, 200),
              message: form.msg.trim().slice(0, 200),
            },
          });
          closeTradeReqModal();
          await Promise.all([fetchTradeRequests(), fetchShardListings()]);
          if (STATE.view === "shards") renderViewport();
          showToast(ui("toastTradeReqSent"));
        } catch {}
      });
    };

    paintModal();
    ov.hidden = false;
  }

  function renderShardsView(container) {
    const sf = STATE.shardFilter;
    const heroes = getTradableHeroes();
    const unreadCnt = getUnreadTradeCount();

    if (!STATE.shardLoadedOnce) {
      fetchShardListings().then(() => {
        if (STATE.view === "shards") renderShardsView(container);
      });
    }

    const bannerHtml = `
      <section class="shard-hero-banner">
        <div class="shard-banner-left">
          <div class="shard-torii-badge">
            <img src="/assets/icons/guild_icon.png" alt="" />
          </div>
          <div class="shard-banner-copy">
            <span class="section-kicker">${esc(ui("shardBannerKicker"))}</span>
            <h2 class="shard-banner-title">${esc(ui("shardBannerTitle"))}</h2>
            <p class="shard-banner-desc">${esc(ui("shardBannerDesc"))}</p>
          </div>
        </div>
        <div class="shard-banner-actions">
          <button type="button" id="btnOpenPostShardModal" class="btn btn-primary">
            <span>${esc(ui("shardPostBtn"))}</span>
          </button>
        </div>
      </section>

      <div class="shard-subtabs-bar">
        <div class="pill-group">
          <button type="button" class="filter-pill ${sf.subtab === "board" ? "active" : ""}" data-shard-tab="board">
            ${esc(ui("shardTabBoard"))}
          </button>
          <button type="button" class="filter-pill ${sf.subtab === "inbox" ? "active" : ""}" data-shard-tab="inbox" style="display:inline-flex;align-items:center;gap:6px;">
            <span>${esc(ui("shardTabInbox"))}</span>
            ${unreadCnt > 0 ? `<span class="trade-unread-badge">${unreadCnt}</span>` : ""}
          </button>
          <button type="button" class="filter-pill ${sf.subtab === "vault" ? "active" : ""}" data-shard-tab="vault">
            ${esc(ui("shardTabVault"))}
          </button>
        </div>
      </div>
    `;

    if (sf.subtab === "board") {
      const q = sf.q.trim().toLowerCase();

      const filtered = (STATE.shardListings || []).filter((item) => {
        if (sf.focusPostId && item.id === sf.focusPostId) return true;
        const itemWishes = (Array.isArray(item.wantWishes) && item.wantWishes.length
          ? item.wantWishes
          : [{ heroid: item.wantHeroId, curCount: item.curCount, maxCount: item.maxCount }]
        ).filter((w) => findHeroById(w.heroid));
        if (!itemWishes.length) return false;
        if (sf.rarity === "COLLAB" && !itemWishes.some((w) => findHeroById(w.heroid)?.is_collab)) return false;
        if (
          sf.rarity !== "all" &&
          sf.rarity !== "COLLAB" &&
          !itemWishes.some((w) => findHeroById(w.heroid)?.rarity === sf.rarity)
        )
          return false;
        if (sf.server !== "all" && item.server !== sf.server) return false;
        if (sf.guildRule !== "all" && item.guildRule !== sf.guildRule) return false;
        if (sf.autoMatch) {
          const m = evaluateListingMatch(item);
          if (!m.theyHaveMyWish && !m.theyWantMyOffer) return false;
        }
        if (q) {
          const inWant = itemWishes.some((w) => matchesHeroQuery(findHeroById(w.heroid), q));
          const inIgn =
            foldSearchText(item.ign || "").includes(foldSearchText(q)) ||
            foldSearchText(item.guildName || "").includes(foldSearchText(q)) ||
            (item.ign || "").toLowerCase().includes(q) ||
            (item.guildName || "").toLowerCase().includes(q);
          if (!inWant && !inIgn) return false;
        }
        return true;
      });

      const cardsHtml = filtered.length
        ? filtered
            .map((item) => {
              const itemWishes = (Array.isArray(item.wantWishes) && item.wantWishes.length
                ? item.wantWishes
                : [{ heroid: item.wantHeroId, curCount: item.curCount, maxCount: item.maxCount }]
              ).filter((w) => findHeroById(w.heroid));
              if (!itemWishes.length) return "";
              const isMine = Boolean(STATE.authUser && item.userId === STATE.authUser.id);
              const match = evaluateListingMatch(item);
              const totalRemain = itemWishes.reduce(
                (acc, w) => acc + Math.max(0, (Number(w.maxCount) || 50) - (Number(w.curCount) || 0)),
                0
              );

              let matchBadgeHtml = "";
              if (!isMine) {
                if (match.is2Way) {
                  matchBadgeHtml = `<span class="wish-match-badge m-2way">${esc(ui("shardMatch2Way"))}</span>`;
                } else if (match.theyHaveMyWish) {
                  matchBadgeHtml = `<span class="wish-match-badge m-have">${esc(ui("shardMatchHave"))}</span>`;
                } else if (match.theyWantMyOffer) {
                  matchBadgeHtml = `<span class="wish-match-badge m-want">${esc(ui("shardMatchWant"))}</span>`;
                }
              }

              const wishesStackHtml = `
                <div class="wish-targets-grid ${itemWishes.length === 1 ? "is-single-wish" : ""}">
                  ${itemWishes
                    .map((w, wIdx) => {
                      const wh = findHeroById(w.heroid);
                      if (!wh) return "";
                      const curC = Number(w.curCount) || 0;
                      const maxC = Math.max(1, Number(w.maxCount) || 50);
                      const isFull = curC >= maxC;
                      const pct = Math.min(100, Math.round((curC / maxC) * 100));
                      const rPipClass = wh.is_collab ? "r-COLLAB" : `r-${wh.rarity}`;
                      const rPipText = wh.is_collab ? ui("collabTag") : wh.rarity;
                      const hitWantSearch = Boolean(q && matchesHeroQuery(wh, q));
                      return `
                        <div class="wish-target-box ${hitWantSearch ? "is-search-hit" : ""} ${isFull ? "is-wish-complete" : ""}">
                          <div class="shard-medallion-wrap" data-open-heroid="${wh.heroid}">
                            <div class="shard-medallion-ring">
                              <img src="${esc(wh.avatar_url)}" alt="${esc(t(wh.name))}" />
                            </div>
                            <span class="shard-rarity-pip ${esc(rPipClass)}">${esc(rPipText)}</span>
                            <span class="shard-crystal-notch">${ICONS.shardCrystal}</span>
                          </div>
                          <div class="wish-target-info">
                            <div class="wish-target-top">
                              <span class="wish-target-name" data-open-heroid="${wh.heroid}">${esc(t(wh.name))}</span>
                            </div>
                            <div class="shard-progress-row">
                              ${
                                isMine
                                  ? `<button type="button" class="shard-step-btn" data-shard-delta="-1" data-shard-id="${esc(
                                      item.id
                                    )}" data-wish-idx="${wIdx}">−</button>`
                                  : ""
                              }
                              <div class="shard-progress-track">
                                <div class="shard-progress-fill ${isFull ? "is-full" : ""}" style="width:${pct}%;"></div>
                                <div class="shard-progress-label">${curC} / ${maxC}</div>
                              </div>
                              ${
                                isMine
                                  ? `<button type="button" class="shard-step-btn" data-shard-delta="1" data-shard-id="${esc(
                                      item.id
                                    )}" data-wish-idx="${wIdx}" ${isFull ? "disabled" : ""}>+</button>`
                                  : ""
                              }
                            </div>
                            ${renderMissingShardBadge(curC, maxC)}
                          </div>
                        </div>`;
                    })
                    .join("")}
                </div>`;

              const hasHttpContact = /^https?:\/\//i.test(item.contactUrl || "");
              const hasAnyAvailShard =
                !item.haveShards || !item.haveShards.length || item.haveShards.some((o) => Number(o.count) > 0);

              return `
                <article class="wish-scroll-card ${match.is2Way && !isMine ? "is-match-2way" : ""} ${isMine ? "is-mine" : ""}">
                  <div class="wish-card-head">
                    <div class="wish-player-meta">
                      <span class="wish-player-ign">${esc(item.ign)}</span>
                      ${item.guildName ? `<span class="wish-guild-label">• ${esc(item.guildName)}</span>` : ""}
                      <span class="tag tag-gold">${esc(getShardServerLabel(item.server))}</span>
                      <span class="tag">${esc(getShardGuildRuleLabel(item.guildRule))}</span>
                      <span class="tag mono">${esc(getShardRatioLabel(item.ratio))}</span>
                      ${isMine ? `<span class="tag tag-jade">${esc(ui("shardMineTag"))}</span>` : ""}
                    </div>
                    <div>${matchBadgeHtml}</div>
                  </div>

                  ${wishesStackHtml}

                  ${item.note ? `<div class="wish-card-note">${esc(item.note)}</div>` : ""}

                  <div class="wish-card-foot">
                    <div class="wish-foot-actions">
                      ${
                        totalRemain <= 0
                          ? `<span class="tag tag-jade">${esc(ui("shardAllWishesFullTag"))}</span>`
                          : !isMine && hasAnyAvailShard
                          ? STATE.authUser && hasValidPersonalShardVault() && !match.theyWantMyOffer
                            ? `<button type="button" class="btn btn-xs is-lacking-shard" data-req-trade="${esc(item.id)}">
                                 <span>${esc(ui("tradeNoMatchingShardBtn"))}</span>
                               </button>`
                            : `<button type="button" class="btn btn-xs btn-primary" data-req-trade="${esc(item.id)}">
                                 <span>${esc(ui("tradeSendBtn"))}</span>
                               </button>`
                          : ""
                      }
                      ${
                        hasHttpContact
                          ? `<a class="btn btn-xs ${isMine ? "btn-primary" : ""}" href="${esc(item.contactUrl)}" target="_blank" rel="noopener noreferrer">
                               ${ICONS.external}
                               <span>${esc(ui("shardContactBtn"))}</span>
                             </a>`
                          : item.contactUrl
                          ? `<button type="button" class="btn btn-xs ${isMine ? "btn-primary" : ""}" data-copy="${esc(item.contactUrl)}">
                               ${ICONS.copy}
                               <span>${esc(ui("shardContactBtn"))}</span>
                             </button>`
                          : ""
                      }
                      <button type="button" class="btn btn-xs" data-copy="${esc(item.ign)}">
                        ${ICONS.copy}
                        <span>${esc(ui("shardCopyIgnBtn"))}</span>
                      </button>
                      <button type="button" class="btn btn-xs" data-share-shard="${esc(item.id)}">
                        <span>${esc(ui("shardShareBtn"))}</span>
                      </button>
                    </div>
                    ${
                      isMine
                        ? `<div class="wish-foot-actions">
                             <button type="button" class="btn btn-xs btn-primary" data-shard-delta="1" data-shard-id="${esc(item.id)}" ${
                            totalRemain <= 0 ? "disabled" : ""
                          }>
                               <span>${esc(ui("shardPlusOneBtn"))}</span>
                             </button>
                             <button type="button" class="btn btn-xs" data-edit-shard="${esc(item.id)}">
                               <span>${esc(ui("shardEditBtn"))}</span>
                             </button>
                             <button type="button" class="btn btn-xs" data-del-shard="${esc(item.id)}">
                               <span>${esc(ui("shardDeleteBtn"))}</span>
                             </button>
                           </div>`
                        : ""
                    }
                  </div>
                </article>`;
            })
            .join("")
        : `
          <div class="coming-soon-hero" style="padding:32px 24px;">
            <div class="shard-torii-badge" style="width:62px;height:62px;">
              <img src="/assets/icons/guild_icon.png" alt="" style="width:44px;height:44px;" />
            </div>
            <h3 style="margin:0;font-size:17px;">${esc(ui("shardEmptyBoardTitle"))}</h3>
            <p style="margin:0;max-width:560px;font-size:13px;color:var(--text-secondary);line-height:1.6;">
              ${esc(ui("shardEmptyBoardDesc"))}
            </p>
            <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:6px;">
              <button type="button" id="btnEmptyPostShard" class="btn btn-primary">${esc(ui("shardPostBtn"))}</button>
              <button type="button" class="btn" data-shard-tab="vault">${esc(ui("shardTabVault"))}</button>
            </div>
          </div>`;

      container.innerHTML = `
        ${bannerHtml}
        <div class="filter-toolbar">
          <div class="shard-filter-row">
            <div class="pill-group">
              ${["all", "UR", "SP", "SSR", "COLLAB", "SR"]
                .map(
                  (rk) =>
                    `<button type="button" class="filter-pill ${sf.rarity === rk ? "active" : ""}" data-shard-rk="${rk}">${esc(
                      rk === "all" ? ui("filterAll") : rk === "COLLAB" ? ui("collabTag") : rk
                    )}</button>`
                )
                .join("")}
            </div>
            <select id="shardServerFilter" class="shard-select">
              <option value="all" ${sf.server === "all" ? "selected" : ""}>${esc(ui("shardServerAll"))}</option>
              ${["global", "asia", "cn", "jp", "twhk"]
                .map((sv) => `<option value="${sv}" ${sf.server === sv ? "selected" : ""}>${esc(getShardServerLabel(sv))}</option>`)
                .join("")}
            </select>
            <select id="shardGuildFilter" class="shard-select">
              <option value="all" ${sf.guildRule === "all" ? "selected" : ""}>${esc(ui("shardGuildAll"))}</option>
              ${["can_move", "stay_here", "flexible", "friend_3"]
                .map((gr) => `<option value="${gr}" ${sf.guildRule === gr ? "selected" : ""}>${esc(getShardGuildRuleLabel(gr))}</option>`)
                .join("")}
            </select>
            <button type="button" id="btnShardAutoMatch" class="match-toggle-pill ${sf.autoMatch ? "active" : ""}">
              <span>⇄ ${esc(ui("shardAutoMatchBtn"))}</span>
            </button>
            <input type="search" id="shardBoardSearch" class="inline-search" style="flex:1;min-width:220px;" value="${esc(
              sf.q
            )}" placeholder="${esc(ui("shardSearchPlaceholder"))}" />
          </div>
        </div>

        <div class="wish-cards-list">${cardsHtml}</div>
      `;

      container.querySelectorAll("[data-shard-rk]").forEach((b) => {
        b.addEventListener("click", () => {
          sf.rarity = b.dataset.shardRk;
          sf.focusPostId = "";
          renderShardsView(container);
        });
      });

      container.querySelector("#shardServerFilter")?.addEventListener("change", (e) => {
        sf.server = e.target.value;
        sf.focusPostId = "";
        renderShardsView(container);
      });

      container.querySelector("#shardGuildFilter")?.addEventListener("change", (e) => {
        sf.guildRule = e.target.value;
        sf.focusPostId = "";
        renderShardsView(container);
      });

      container.querySelector("#btnShardAutoMatch")?.addEventListener("click", () => {
        sf.autoMatch = !sf.autoMatch;
        sf.focusPostId = "";
        renderShardsView(container);
      });

      container.querySelector("#shardBoardSearch")?.addEventListener("input", (e) => {
        sf.q = e.target.value;
        sf.focusPostId = "";
        renderShardsView(container);
        const inp = container.querySelector("#shardBoardSearch");
        if (inp) {
          inp.focus();
          inp.setSelectionRange(inp.value.length, inp.value.length);
        }
      });

      container.querySelectorAll("[data-shard-delta]").forEach((btn) => {
        btn.addEventListener("click", async () => {
          if (!STATE.sbClient || !STATE.authUser) return;
          const pid = btn.dataset.shardId;
          const delta = Number(btn.dataset.shardDelta) || 0;
          const curItem = STATE.shardListings.find((x) => x.id === pid);
          if (!curItem || curItem.userId !== STATE.authUser.id) return;
          const wishesClone = (Array.isArray(curItem.wantWishes) && curItem.wantWishes.length
            ? curItem.wantWishes
            : [{ heroid: curItem.wantHeroId, curCount: curItem.curCount, maxCount: curItem.maxCount }]
          ).map((w) => ({ ...w }));
          let targetIdx = btn.dataset.wishIdx !== undefined ? Number(btn.dataset.wishIdx) : -1;
          if (targetIdx < 0 || !wishesClone[targetIdx]) {
            targetIdx = wishesClone.findIndex((w) => (Number(w.curCount) || 0) < (Number(w.maxCount) || 50));
            if (targetIdx < 0) targetIdx = 0;
          }
          const tw = wishesClone[targetIdx];
          if (!tw) return;
          tw.curCount = Math.min(tw.maxCount, Math.max(0, (Number(tw.curCount) || 0) + delta));
          const p0 = wishesClone[0];
          try {
            const { error } = await STATE.sbClient
              .from("shard_listings")
              .update({
                want_wishes: wishesClone,
                want_hero_id: p0.heroid,
                cur_count: p0.curCount,
                max_count: p0.maxCount,
                bowl_opened: p0.curCount > 0,
              })
              .eq("id", pid)
              .eq("user_id", STATE.authUser.id);
            if (!error) {
              mongoApiFetch("/api/db/shards", {
                method: "POST",
                auth: true,
                body: {
                  action: "save_listing",
                  listing: {
                    id: pid,
                    wantWishes: wishesClone,
                    server: curItem.server,
                    guildRule: curItem.guildRule,
                    ratio: curItem.ratio,
                    ign: curItem.ign,
                    guildName: curItem.guildName,
                    contactUrl: curItem.contactUrl,
                    note: curItem.note,
                  },
                },
              });
              if (STATE.shardVault && Array.isArray(STATE.shardVault.wishes)) {
                const vw = STATE.shardVault.wishes.find((w) => Number(w.heroid) === Number(tw.heroid));
                if (vw) {
                  vw.curCount = tw.curCount;
                  saveShardVaultLocal();
                }
              }
              await fetchShardListings();
              renderShardsView(container);
            }
          } catch {}
        });
      });

      container.querySelectorAll("[data-edit-shard]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const item = STATE.shardListings.find((x) => x.id === btn.dataset.editShard);
          if (item) openShardPostModal(item);
        });
      });

      container.querySelectorAll("[data-del-shard]").forEach((btn) => {
        btn.addEventListener("click", async () => {
          if (!STATE.sbClient || !STATE.authUser) return;
          const pid = btn.dataset.delShard;
          try {
            const { error } = await STATE.sbClient
              .from("shard_listings")
              .delete()
              .eq("id", pid)
              .eq("user_id", STATE.authUser.id);
            if (!error) {
              mongoApiFetch("/api/db/shards", { method: "POST", auth: true, body: { action: "delete_listing", id: pid } });
              await fetchShardListings();
              renderShardsView(container);
              showToast(ui("toastShardDeleted"));
            }
          } catch {}
        });
      });

      container.querySelectorAll("[data-share-shard]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const shareUrl = `${window.location.origin}/?view=shards&post=${encodeURIComponent(btn.dataset.shareShard)}`;
          copyText(shareUrl);
        });
      });

      container.querySelectorAll("[data-req-trade]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const item = STATE.shardListings.find((x) => x.id === btn.dataset.reqTrade);
          if (item) openTradeRequestModal(item, 0);
        });
      });

      container.querySelectorAll("[data-quick-trade-listing]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const item = STATE.shardListings.find((x) => x.id === btn.dataset.quickTradeListing);
          const hid = Number(btn.dataset.quickTradeHid) || 0;
          if (item) openTradeRequestModal(item, hid);
        });
      });
    } else if (sf.subtab === "inbox") {
      // Sub-Tab: Real-Time Trade Requests & Notifications Inbox
      if (!STATE.authUser) {
        container.innerHTML = `
          ${bannerHtml}
          <div class="coming-soon-hero" style="padding:32px 24px;">
            <div class="shard-torii-badge" style="width:58px;height:58px;">
              <img src="/assets/icons/guild_icon.png" alt="" style="width:40px;height:40px;" />
            </div>
            <h3 style="margin:0;font-size:17px;">${esc(ui("authModalTitle"))}</h3>
            <p style="margin:0;max-width:520px;font-size:13px;color:var(--text-secondary);line-height:1.6;">${esc(ui("authModalDesc"))}</p>
            <button type="button" id="btnInboxSignIn" class="btn btn-primary" style="margin-top:6px;">${esc(ui("authSignInBtn"))}</button>
          </div>`;
        container.querySelector("#btnInboxSignIn")?.addEventListener("click", () => openAuthModal());
      } else {
        const uid = STATE.authUser.id;
        const incoming = (STATE.tradeRequests || []).filter((r) => r.owner_id === uid);
        const outgoing = (STATE.tradeRequests || []).filter((r) => r.requester_id === uid);
        const pushGranted = "Notification" in window && Notification.permission === "granted";
        const canAskPush = "Notification" in window && Notification.permission === "default";

        const statusLabel = (st) => {
          if (st === "accepted") return ui("tradeStatusAccepted");
          if (st === "declined") return ui("tradeStatusDeclined");
          if (st === "cancelled") return ui("tradeStatusCancelled");
          return ui("tradeStatusPending");
        };

        const renderReqCard = (r, isIncoming) => {
          const giveH = findHeroById(r.want_hero_id);
          const takeH = r.offer_hero_id ? findHeroById(r.offer_hero_id) : null;
          const hasHttp = /^https?:\/\//i.test(r.requester_contact || "");
          const isUnread = isIncoming ? r.owner_unread : r.requester_unread;

          return `
            <div class="trade-req-card ${isUnread ? "is-unread" : ""}">
              <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;">
                <span style="font-size:13.5px;font-weight:700;">${esc(r.requester_ign)}</span>
                <span class="trade-status-pill st-${esc(r.status)}">${esc(statusLabel(r.status))}</span>
              </div>

              <div class="trade-req-pair">
                <span style="font-size:11.5px;color:var(--text-secondary);">${esc(
                  isIncoming ? ui("tradeGiveVerb") : ui("tradeYouGiveOutVerb")
                )}</span>
                ${
                  giveH
                    ? `<span class="trade-req-unit"><img src="${esc(giveH.avatar_url)}" alt="" /><span>${esc(t(giveH.name))} ×${
                        r.shard_qty
                      }</span></span>`
                    : ""
                }
                <span style="color:var(--accent-gold);font-weight:700;">⇄</span>
                <span style="font-size:11.5px;color:var(--text-secondary);">${esc(ui("tradeTakeVerb"))}</span>
                ${
                  takeH
                    ? `<span class="trade-req-unit"><img src="${esc(takeH.avatar_url)}" alt="" /><span>${esc(t(takeH.name))} ×${
                        r.shard_qty
                      }</span></span>`
                    : `<span style="font-size:12px;font-weight:600;">${esc(ui("tradeFlexibleOption"))} ×${r.shard_qty}</span>`
                }
              </div>

              ${r.message ? `<div class="wish-card-note" style="padding:6px 10px;">${esc(r.message)}</div>` : ""}

              ${
                Array.isArray(r.requester_vault_snapshot) && r.requester_vault_snapshot.length
                  ? `<div class="req-vault-snapshot-box">
                      <div class="section-kicker" style="font-size:10px;margin-bottom:5px;">${esc(ui("tradeReqVaultSnapshotTitle"))}</div>
                      <div style="display:flex;flex-wrap:wrap;gap:5px;">
                        ${r.requester_vault_snapshot
                          .map((sv) => {
                            const sh = findHeroById(sv.heroid);
                            if (!sh) return "";
                            const matchesOwnerWish =
                              isIncoming && (STATE.shardVault.wishes || []).some((w) => Number(w.heroid) === Number(sv.heroid));
                            return `
                              <span class="offer-shard-chip ${matchesOwnerWish ? "is-wanted-by-me" : ""}" style="cursor:default;padding:3px 7px 3px 4px;">
                                <img src="${esc(sh.avatar_url)}" alt="" style="width:22px;height:22px;" />
                                <span style="font-size:11.3px;font-weight:600;">${esc(t(sh.name))}</span>
                                <span class="offer-shard-qty">×${Number(sv.count) || 0}</span>
                              </span>`;
                          })
                          .join("")}
                      </div>
                    </div>`
                  : ""
              }

              <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;">
                <div style="display:flex;gap:6px;flex-wrap:wrap;">
                  ${
                    hasHttp
                      ? `<a class="btn btn-xs" href="${esc(r.requester_contact)}" target="_blank" rel="noopener noreferrer">${
                          ICONS.external
                        }<span>${esc(ui("shardContactBtn"))}</span></a>`
                      : r.requester_contact
                      ? `<button type="button" class="btn btn-xs" data-copy="${esc(r.requester_contact)}">${ICONS.copy}<span>${esc(
                          ui("shardContactBtn")
                        )}</span></button>`
                      : ""
                  }
                  <button type="button" class="btn btn-xs" data-copy="${esc(r.requester_ign)}">${ICONS.copy}<span>${esc(
            ui("shardCopyIgnBtn")
          )}</span></button>
                </div>

                <div style="display:flex;gap:6px;flex-wrap:wrap;">
                  ${
                    isIncoming && r.status === "pending"
                      ? `<button type="button" class="btn btn-xs btn-primary" data-trade-decide="accept" data-trade-id="${esc(r.id)}">${esc(
                          ui("tradeAcceptBtn")
                        )}</button>
                         <button type="button" class="btn btn-xs" data-trade-decide="decline" data-trade-id="${esc(r.id)}">${esc(
                          ui("tradeDeclineBtn")
                        )}</button>`
                      : isIncoming && r.status === "accepted"
                      ? `<button type="button" class="btn btn-xs" data-trade-decide="restore" data-trade-id="${esc(r.id)}">${esc(
                          ui("tradeRestoreBtn")
                        )}</button>`
                      : !isIncoming && r.status === "pending"
                      ? `<button type="button" class="btn btn-xs" data-trade-cancel-own="${esc(r.id)}">${esc(ui("tradeCancelReqBtn"))}</button>`
                      : ""
                  }
                </div>
              </div>
            </div>`;
        };

        container.innerHTML = `
          ${bannerHtml}
          <div class="cloud-sync-strip is-synced" style="margin-bottom:14px;">
            <span>${esc(ui("tradePushEnabledTag"))}</span>
            ${
              canAskPush && !pushGranted
                ? `<button type="button" id="btnEnableBrowserPush" class="btn btn-xs btn-primary">${esc(ui("tradeEnablePushBtn"))}</button>`
                : ""
            }
          </div>
          <div class="trade-inbox-grid">
            <section class="vault-panel-card">
              <div class="section-kicker">${esc(ui("tradeInboxIncomingTitle"))}</div>
              <div class="trade-req-list">
                ${
                  incoming.length
                    ? incoming.map((r) => renderReqCard(r, true)).join("")
                    : `<div style="font-size:12.6px;color:var(--text-muted);padding:12px 4px;">${esc(ui("tradeInboxEmptyIn"))}</div>`
                }
              </div>
            </section>
            <section class="vault-panel-card">
              <div class="section-kicker">${esc(ui("tradeInboxOutgoingTitle"))}</div>
              <div class="trade-req-list">
                ${
                  outgoing.length
                    ? outgoing.map((r) => renderReqCard(r, false)).join("")
                    : `<div style="font-size:12.6px;color:var(--text-muted);padding:12px 4px;">${esc(ui("tradeInboxEmptyOut"))}</div>`
                }
              </div>
            </section>
          </div>
        `;

        markVisibleTradeRequestsRead();

        container.querySelector("#btnEnableBrowserPush")?.addEventListener("click", async () => {
          try {
            await Notification.requestPermission();
            renderShardsView(container);
          } catch {}
        });

        container.querySelectorAll("[data-trade-decide]").forEach((btn) => {
          btn.addEventListener("click", async () => {
            if (STATE._tradeDecisionBusy) return;
            const rid = btn.dataset.tradeId;
            const dec = btn.dataset.tradeDecide;
            if (!rid || !dec) return;
            STATE._tradeDecisionBusy = true;
            btn.disabled = true;
            try {
              const { error } = await STATE.sbClient.rpc("owner_respond_trade_request", {
                p_request_id: rid,
                p_decision: dec,
              });
              if (error) {
                const em = String(error.message || "");
                if (em.includes("WISH_ALREADY_FULL")) {
                  showToast(ui("toastWishAlreadyFull"));
                } else if (em.includes("REQUESTER_INSUFFICIENT_SHARD")) {
                  showToast(ui("toastOwnerAcceptRequesterEmpty"));
                } else if (em.includes("SAME_SHIKIGAMI_SWAP")) {
                  showToast(ui("toastSameHeroSwap"));
                } else if (em.includes("INSUFFICIENT_SHARDS")) {
                  showToast(ui("toastTradeInsufficient"));
                } else {
                  showToast(ui("toastTradeActionError"));
                }
                btn.disabled = false;
                return;
              }
              mongoApiFetch("/api/db/shards", {
                method: "POST",
                auth: true,
                body: { action: "respond_trade", requestId: rid, decision: dec },
              });
              await Promise.all([loadCloudShardVault(), fetchTradeRequests(), fetchShardListings()]);
              renderShardsView(container);
              if (dec === "accept") showToast(ui("toastTradeAccepted"));
              else if (dec === "decline") showToast(ui("toastTradeDeclined"));
              else if (dec === "restore") showToast(ui("toastTradeRestored"));
            } catch {
              btn.disabled = false;
              showToast(ui("toastTradeActionError"));
            } finally {
              STATE._tradeDecisionBusy = false;
            }
          });
        });

        container.querySelectorAll("[data-trade-cancel-own]").forEach((btn) => {
          btn.addEventListener("click", async () => {
            const rid = btn.dataset.tradeCancelOwn;
            try {
              await STATE.sbClient.from("shard_trade_requests").delete().eq("id", rid).eq("requester_id", uid);
              await Promise.all([fetchTradeRequests(), fetchShardListings()]);
              renderShardsView(container);
            } catch {}
          });
        });
      }
    } else {
      // Sub-Tab 2: Personal Shard Vault & Live In-Game Poster Builder
      const v = STATE.shardVault;
      const pickPool = heroes.filter((h) => {
        if (sf.vaultPickRarity === "COLLAB" && !h.is_collab) return false;
        if (sf.vaultPickRarity !== "all" && sf.vaultPickRarity !== "COLLAB" && h.rarity !== sf.vaultPickRarity) return false;
        if (sf.vaultPickQ && !matchesHeroQuery(h, sf.vaultPickQ)) return false;
        return true;
      });
      const vaultWishPool = sf.wishPickQ
        ? heroes.filter((h) => matchesHeroQuery(h, sf.wishPickQ) || Number(h.heroid) === Number(sf.wishPickHeroId))
        : heroes;

      const pendingGate = STATE._pendingTradeResume;
      const gateCalloutHtml = pendingGate
        ? `
        <div class="vault-gate-callout">
          <div style="flex:1;min-width:220px;">
            <div class="vault-gate-title">${esc(ui("vaultGateTitle"))}</div>
            <div class="vault-gate-desc">${esc(ui("vaultGateDesc"))}</div>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button type="button" id="btnVaultSaveAndResume" class="btn btn-primary">
              <span>${esc(pendingGate.type === "post" ? ui("vaultGateResumePostBtn") : ui("vaultGateResumeTradeBtn"))}</span>
            </button>
            <button type="button" id="btnVaultCancelResume" class="btn">
              <span>${esc(ui("vaultGateCancelBtn"))}</span>
            </button>
          </div>
        </div>`
        : "";

      container.innerHTML = `
        ${bannerHtml}
        ${gateCalloutHtml}
        <div class="cloud-sync-strip ${STATE.authUser ? "is-synced" : ""}" style="margin-bottom:14px;">
          <div style="display:flex;align-items:center;gap:8px;">
            <span class="live-dot" style="background:${STATE.authUser ? "#4ade80" : "var(--accent-gold)"};"></span>
            <span>${esc(STATE.authUser ? ui("authCloudSyncedText") : ui("authCloudGuestText"))}</span>
          </div>
          ${
            STATE.authUser
              ? ""
              : `<button type="button" id="btnVaultSignInSync" class="btn btn-xs btn-primary">${esc(ui("authSyncLoginBtn"))}</button>`
          }
        </div>
        <div class="vault-workspace-grid">
          <div class="vault-panel-card">
            <div>
              <div class="section-kicker" style="margin-bottom:8px;">${esc(ui("shardVaultProfileTitle"))}</div>
              <div class="vault-form-grid">
                <div class="vault-field">
                  <label>${esc(ui("shardIgnLabel"))}</label>
                  <input type="text" id="vIgn" class="vault-input" value="${esc(v.ign)}" placeholder="${esc(ui("shardIgnPlaceholder"))}" />
                </div>
                <div class="vault-field">
                  <label>${esc(ui("shardGuildNameLabel"))}</label>
                  <input type="text" id="vGuild" class="vault-input" value="${esc(v.guildName)}" placeholder="${esc(
        ui("shardGuildNamePlaceholder")
      )}" />
                </div>
                <div class="vault-field">
                  <label>${esc(ui("shardServerLabel"))}</label>
                  <select id="vServer" class="vault-input">
                    ${["global", "asia", "cn", "jp", "twhk"]
                      .map((sv) => `<option value="${sv}" ${v.server === sv ? "selected" : ""}>${esc(getShardServerLabel(sv))}</option>`)
                      .join("")}
                  </select>
                </div>
                <div class="vault-field">
                  <label>${esc(ui("shardGuildRuleLabel"))}</label>
                  <select id="vGuildRule" class="vault-input">
                    ${["can_move", "stay_here", "flexible", "friend_3"]
                      .map((gr) => `<option value="${gr}" ${v.guildRule === gr ? "selected" : ""}>${esc(getShardGuildRuleLabel(gr))}</option>`)
                      .join("")}
                  </select>
                </div>
                <div class="vault-field">
                  <label>${esc(ui("shardRatioLabel"))}</label>
                  <select id="vRatio" class="vault-input">
                    ${["1:1", "1:2", "2:1", "flex"]
                      .map((rt) => `<option value="${rt}" ${v.ratio === rt ? "selected" : ""}>${esc(getShardRatioLabel(rt))}</option>`)
                      .join("")}
                  </select>
                </div>
                <div class="vault-field">
                  <label>${esc(ui("shardContactLabel"))}</label>
                  <input type="text" id="vContact" class="vault-input" value="${esc(v.contactUrl)}" placeholder="${esc(
        ui("shardContactPlaceholder")
      )}" />
                </div>
                <div class="vault-field is-full">
                  <label>${esc(ui("shardNoteLabel"))}</label>
                  <input type="text" id="vNote" class="vault-input" value="${esc(v.note)}" placeholder="${esc(ui("shardNotePlaceholder"))}" />
                </div>
              </div>
            </div>

            <div>
              <div class="section-kicker" style="margin-bottom:8px;">${esc(ui("shardVaultWishesTitle"))}</div>
              <div class="wish-add-bar">
                <input type="search" id="vWishHeroSearch" class="vault-input wish-add-search" value="${esc(
                  sf.wishPickQ || ""
                )}" placeholder="${esc(ui("heroSearchPlaceholder"))}" />
                <select id="vWishHeroPicker" class="vault-input wish-add-select">
                  ${vaultWishPool
                    .map(
                      (h) =>
                        `<option value="${h.heroid}" ${Number(h.heroid) === Number(sf.wishPickHeroId) ? "selected" : ""}>[${esc(
                          h.is_collab ? `${h.rarity} • ${ui("collabTag")}` : h.rarity
                        )}] ${esc(t(h.name))}</option>`
                    )
                    .join("")}
                </select>
                <button type="button" id="btnVaultAddWish" class="btn btn-xs btn-primary wish-add-btn" ${(v.wishes || []).length >= 4 ? "disabled" : ""}>
                  <span>${esc(ui("shardAddWishBtn"))}</span>
                </button>
              </div>
              <div class="vault-wish-rows">
                ${(v.wishes || [])
                  .map((w, idx) => {
                    const wh = findHeroById(w.heroid);
                    if (!wh) return "";
                    return `
                      <div class="vault-wish-item">
                        <div class="vault-wish-left">
                          <img src="${esc(wh.avatar_url)}" alt="${esc(t(wh.name))}" />
                          <div>
                            <div style="font-size:13px;font-weight:700;margin-bottom:3px;">${esc(t(wh.name))}</div>
                            ${renderMissingShardBadge(w.curCount, w.maxCount, "is-compact")}
                          </div>
                        </div>
                        <div class="vault-num-pair">
                          <input type="number" class="vault-mini-num" min="0" max="80" value="${w.curCount}" data-vwish-cur="${idx}" />
                          <span>/</span>
                          <input type="number" class="vault-mini-num" min="1" max="80" value="${w.maxCount}" data-vwish-max="${idx}" />
                          <button type="button" class="vault-remove-x" data-vwish-rm="${idx}">×</button>
                        </div>
                      </div>`;
                  })
                  .join("")}
              </div>
            </div>

            <div>
              <div class="section-kicker" style="margin-bottom:8px;">${esc(ui("shardVaultOffersTitle"))}</div>
              <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
                <div class="pill-group">
                  ${["all", "UR", "SP", "SSR", "COLLAB", "SR"]
                    .map(
                      (rk) =>
                        `<button type="button" class="filter-pill ${sf.vaultPickRarity === rk ? "active" : ""}" data-vpick-rk="${rk}">${esc(
                          rk === "all" ? ui("filterAll") : rk === "COLLAB" ? ui("collabTag") : rk
                        )}</button>`
                    )
                    .join("")}
                </div>
                <input type="search" id="vOfferSearch" class="inline-search" style="min-width:180px;height:29px;" value="${esc(
                  sf.vaultPickQ
                )}" placeholder="${esc(ui("heroSearchPlaceholder"))}" />
              </div>
              <div class="vault-picker-grid">
                ${pickPool
                  .slice(0, 96)
                  .map((h) => {
                    const sel = (v.offers || []).some((o) => Number(o.heroid) === Number(h.heroid));
                    return `
                      <button type="button" class="vault-pick-tile ${sel ? "is-selected" : ""}" data-voffer-toggle="${h.heroid}">
                        <img src="${esc(h.avatar_url)}" alt="${esc(t(h.name))}" loading="lazy" />
                        <span>${esc(t(h.name))}</span>
                      </button>`;
                  })
                  .join("")}
              </div>
              ${
                (v.offers || []).length
                  ? `
                <div style="margin-top:10px;">
                  <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-bottom:6px;">
                    <span style="font-size:11.5px;color:var(--text-secondary);">${esc(ui("shardOffersSelectedLabel"))}</span>
                    <button type="button" id="btnVaultClearOffers" class="btn btn-xs">${esc(ui("shardClearOffersBtn"))}</button>
                  </div>
                  <div class="vault-owned-chips">
                    ${v.offers
                      .map((o, idx) => {
                        const oh = findHeroById(o.heroid);
                        if (!oh) return "";
                        return `
                          <div class="vault-owned-chip">
                            <img src="${esc(oh.avatar_url)}" alt="${esc(t(oh.name))}" />
                            <span style="font-size:12px;font-weight:600;">${esc(t(oh.name))}</span>
                            <input type="number" min="1" max="999" value="${o.count}" data-voffer-qty="${idx}" />
                            <button type="button" class="vault-remove-x" data-voffer-rm="${idx}">×</button>
                          </div>`;
                      })
                      .join("")}
                  </div>
                </div>`
                  : `<div style="margin-top:9px;font-size:12px;color:var(--text-muted);font-style:italic;">${esc(
                      ui("shardOffersEmptyHint")
                    )}</div>`
              }
            </div>
          </div>

          <div class="vault-panel-card">
            <div class="section-kicker">${esc(ui("shardPreviewKicker"))}</div>
            <div class="poster-preview-scroll">
              <div class="poster-preview-head">
                <div>
                  <div class="poster-preview-title">${esc(ui("shardPreviewTitle"))}</div>
                  <div class="poster-preview-sub">
                    ${esc(v.ign || "Onmyoji")} ${v.guildName ? `• [${esc(v.guildName)}]` : ""} • ${esc(getShardServerLabel(v.server))}
                  </div>
                </div>
                <div style="display:flex;gap:6px;flex-wrap:wrap;">
                  <span class="tag tag-gold">${esc(getShardGuildRuleLabel(v.guildRule))}</span>
                  <span class="tag mono">${esc(getShardRatioLabel(v.ratio))}</span>
                </div>
              </div>

              <div>
                <div class="section-kicker" style="color:#e8be6b;margin-bottom:8px;">◆ ${esc(ui("shardWishingLabel"))}</div>
                <div style="display:flex;flex-direction:column;gap:9px;">
                  ${(v.wishes || [])
                    .map((w) => {
                      const wh = findHeroById(w.heroid);
                      if (!wh) return "";
                      const pct = Math.min(100, Math.round(((Number(w.curCount) || 0) / Math.max(1, Number(w.maxCount) || 50)) * 100));
                      const rPipClass = wh.is_collab ? "r-COLLAB" : `r-${wh.rarity}`;
                      const rPipText = wh.is_collab ? ui("collabTag") : wh.rarity;
                      return `
                        <div class="wish-target-box" style="background:rgba(28,23,17,0.85);border-color:rgba(216,170,88,0.5);">
                          <div class="shard-medallion-wrap" data-open-heroid="${wh.heroid}">
                            <div class="shard-medallion-ring">
                              <img src="${esc(wh.avatar_url)}" alt="${esc(t(wh.name))}" />
                            </div>
                            <span class="shard-rarity-pip ${esc(rPipClass)}">${esc(rPipText)}</span>
                            <span class="shard-crystal-notch">${ICONS.shardCrystal}</span>
                          </div>
                          <div class="wish-target-info">
                            <div class="wish-target-top">
                              <span style="font-size:14px;font-weight:700;color:#fff8eb;">${esc(t(wh.name))}</span>
                            </div>
                            <div class="shard-progress-track">
                              <div class="shard-progress-fill" style="width:${pct}%;"></div>
                              <div class="shard-progress-label">${w.curCount} / ${w.maxCount}</div>
                            </div>
                            ${renderMissingShardBadge(w.curCount, w.maxCount, "is-poster-dark")}
                          </div>
                        </div>`;
                    })
                    .join("")}
                </div>
              </div>

              <div>
                <div class="section-kicker" style="color:#e8be6b;margin-bottom:8px;">◆ ${esc(ui("shardOfferingLabel"))}</div>
                <div class="wish-offers-grid">
                  ${(v.offers || [])
                    .map((o) => {
                      const oh = findHeroById(o.heroid);
                      if (!oh) return "";
                      return `
                        <div class="offer-shard-chip" style="background:rgba(28,24,19,0.92);border-color:rgba(200,157,84,0.38);" data-open-heroid="${oh.heroid}">
                          <img src="${esc(oh.avatar_url)}" alt="${esc(t(oh.name))}" />
                          <span class="offer-shard-name" style="color:#f5efe2;">${esc(t(oh.name))}</span>
                          <span class="offer-shard-qty">×${o.count}</span>
                        </div>`;
                    })
                    .join("")}
                </div>
              </div>

              ${v.note ? `<div class="wish-card-note" style="background:rgba(215,168,85,0.1);color:#e6dac4;">${esc(v.note)}</div>` : ""}
            </div>

            <div style="display:flex;flex-direction:column;gap:9px;">
              <button type="button" id="btnExportShardPng" class="btn btn-primary" style="justify-content:center;height:38px;">
                <span>${esc(ui("shardExportPngBtn"))}</span>
              </button>
              <div class="vault-export-subgrid">
                <button type="button" id="btnCopyShardFbText" class="btn" style="justify-content:center;">
                  ${ICONS.copy}
                  <span>${esc(ui("shardCopyPostBtn"))}</span>
                </button>
                <button type="button" id="btnPublishVaultToBoard" class="btn" style="justify-content:center;">
                  <span>${esc(ui("shardPublishVaultBtn"))}</span>
                </button>
              </div>
            </div>
          </div>
        </div>
      `;

      const bindVaultInputs = () => {
        const readProfile = () => {
          v.ign = container.querySelector("#vIgn")?.value || "";
          v.guildName = container.querySelector("#vGuild")?.value || "";
          v.server = container.querySelector("#vServer")?.value || "global";
          v.guildRule = container.querySelector("#vGuildRule")?.value || "flexible";
          v.ratio = container.querySelector("#vRatio")?.value || "1:1";
          v.contactUrl = container.querySelector("#vContact")?.value || "";
          v.note = container.querySelector("#vNote")?.value || "";
          saveShardVaultLocal();
        };

        ["#vIgn", "#vGuild", "#vContact", "#vNote"].forEach((sel) => {
          container.querySelector(sel)?.addEventListener("change", () => {
            readProfile();
            renderShardsView(container);
          });
        });

        ["#vServer", "#vGuildRule", "#vRatio"].forEach((sel) => {
          container.querySelector(sel)?.addEventListener("change", () => {
            readProfile();
            renderShardsView(container);
          });
        });

        container.querySelector("#vWishHeroPicker")?.addEventListener("change", (e) => {
          sf.wishPickHeroId = Number(e.target.value);
        });

        container.querySelector("#btnVaultAddWish")?.addEventListener("click", () => {
          readProfile();
          const hid = Number(container.querySelector("#vWishHeroPicker")?.value || sf.wishPickHeroId);
          if (!hid || (v.wishes || []).length >= 4) return;
          if (!v.wishes.some((w) => Number(w.heroid) === hid)) {
            const h = findHeroById(hid);
            v.wishes.push({ heroid: hid, curCount: 0, maxCount: getDefaultMaxShards(h) });
          }
          v.offers = (v.offers || []).filter((o) => Number(o.heroid) !== hid);
          sf.wishPickQ = "";
          const used = new Set((v.wishes || []).map((w) => Number(w.heroid)));
          const nextAvail = heroes.find((h) => !used.has(Number(h.heroid)));
          if (nextAvail) sf.wishPickHeroId = Number(nextAvail.heroid);
          saveShardVaultLocal();
          renderShardsView(container);
        });

        container.querySelectorAll("[data-vwish-cur]").forEach((inp) => {
          inp.addEventListener("change", () => {
            readProfile();
            const idx = Number(inp.dataset.vwishCur);
            if (v.wishes[idx]) {
              v.wishes[idx].curCount = Math.max(0, Math.min(80, Number(inp.value) || 0));
              if (v.wishes[idx].curCount > 0) v.wishes[idx].bowlOpened = true;
              saveShardVaultLocal();
              renderShardsView(container);
            }
          });
        });

        container.querySelectorAll("[data-vwish-max]").forEach((inp) => {
          inp.addEventListener("change", () => {
            readProfile();
            const idx = Number(inp.dataset.vwishMax);
            if (v.wishes[idx]) {
              v.wishes[idx].maxCount = Math.max(1, Math.min(80, Number(inp.value) || 50));
              saveShardVaultLocal();
              renderShardsView(container);
            }
          });
        });

        container.querySelectorAll("[data-vwish-rm]").forEach((b) => {
          b.addEventListener("click", () => {
            readProfile();
            const idx = Number(b.dataset.vwishRm);
            v.wishes.splice(idx, 1);
            saveShardVaultLocal();
            renderShardsView(container);
          });
        });

        container.querySelectorAll("[data-vpick-rk]").forEach((b) => {
          b.addEventListener("click", () => {
            readProfile();
            sf.vaultPickRarity = b.dataset.vpickRk;
            renderShardsView(container);
          });
        });

        container.querySelector("#vWishHeroSearch")?.addEventListener("input", (e) => {
          readProfile();
          sf.wishPickQ = e.target.value;
          const firstHit = heroes.find((h) => matchesHeroQuery(h, sf.wishPickQ));
          if (sf.wishPickQ.trim() && firstHit) {
            sf.wishPickHeroId = Number(firstHit.heroid);
          }
          renderShardsView(container);
          const inp = container.querySelector("#vWishHeroSearch");
          if (inp) {
            inp.focus();
            inp.setSelectionRange(inp.value.length, inp.value.length);
          }
        });

        container.querySelector("#vOfferSearch")?.addEventListener("input", (e) => {
          readProfile();
          sf.vaultPickQ = e.target.value;
          renderShardsView(container);
          const inp = container.querySelector("#vOfferSearch");
          if (inp) {
            inp.focus();
            inp.setSelectionRange(inp.value.length, inp.value.length);
          }
        });

        container.querySelectorAll("[data-voffer-toggle]").forEach((b) => {
          b.addEventListener("click", () => {
            readProfile();
            const hid = Number(b.dataset.vofferToggle);
            if ((v.wishes || []).some((w) => Number(w.heroid) === hid)) {
              showToast(ui("toastHeroInWishesConflict"));
              return;
            }
            const idx = v.offers.findIndex((o) => Number(o.heroid) === hid);
            if (idx >= 0) v.offers.splice(idx, 1);
            else v.offers.push({ heroid: hid, count: 10 });
            saveShardVaultLocal();
            renderShardsView(container);
          });
        });

        container.querySelectorAll("[data-voffer-qty]").forEach((inp) => {
          inp.addEventListener("change", () => {
            readProfile();
            const idx = Number(inp.dataset.vofferQty);
            if (v.offers[idx]) {
              v.offers[idx].count = Math.max(1, Math.min(999, Number(inp.value) || 1));
              saveShardVaultLocal();
              renderShardsView(container);
            }
          });
        });

        container.querySelector("#btnVaultClearOffers")?.addEventListener("click", () => {
          readProfile();
          v.offers = [];
          saveShardVaultLocal();
          renderShardsView(container);
        });

        container.querySelectorAll("[data-voffer-rm]").forEach((b) => {
          b.addEventListener("click", () => {
            readProfile();
            const idx = Number(b.dataset.vofferRm);
            v.offers.splice(idx, 1);
            saveShardVaultLocal();
            renderShardsView(container);
          });
        });

        container.querySelector("#btnExportShardPng")?.addEventListener("click", () => {
          readProfile();
          exportShardPosterPng();
        });

        container.querySelector("#btnCopyShardFbText")?.addEventListener("click", () => {
          readProfile();
          copyText(buildFacebookShardPostText());
        });

        container.querySelector("#btnVaultSaveAndResume")?.addEventListener("click", async () => {
          readProfile();
          if (!v.ign.trim()) {
            showToast(ui("toastShardIgnReq"));
            container.querySelector("#vIgn")?.focus();
            return;
          }
          if (!(v.offers || []).some((o) => Number(o.count) > 0)) {
            showToast(ui("toastShardOffersReq"));
            container.querySelector("#vOfferSearch")?.focus();
            return;
          }
          await flushShardVaultCloudNow();
          const pending = STATE._pendingTradeResume;
          setPendingTradeResume(null);
          sf.subtab = "board";
          renderShardsView(container);
          if (pending?.type === "trade") {
            const target = STATE.shardListings.find((x) => x.id === pending.listingId);
            if (target) openTradeRequestModal(target, pending.offerHid || 0);
          } else if (pending?.type === "post") {
            openShardPostModal(pending.seed || null);
          }
        });

        container.querySelector("#btnVaultCancelResume")?.addEventListener("click", () => {
          setPendingTradeResume(null);
          renderShardsView(container);
        });

        container.querySelector("#btnPublishVaultToBoard")?.addEventListener("click", async () => {
          readProfile();
          if (!STATE.authUser) {
            openAuthModal();
            return;
          }
          if (!v.ign.trim()) {
            showToast(ui("toastShardIgnReq"));
            container.querySelector("#vIgn")?.focus();
            return;
          }
          if (!(v.offers || []).some((o) => Number(o.count) > 0)) {
            showToast(ui("toastShardOffersReq"));
            container.querySelector("#vOfferSearch")?.focus();
            return;
          }
          const myExisting = STATE.shardListings.find((x) => x.userId === STATE.authUser.id);
          const wishesToPost =
            Array.isArray(v.wishes) && v.wishes.length
              ? v.wishes.slice(0, 4)
              : [{ heroid: 596, curCount: 0, maxCount: 50 }];
          await publishShardListing({
            id: myExisting?.id || "",
            wishes: wishesToPost,
            haveShards: v.offers,
            server: v.server,
            guildRule: v.guildRule,
            ratio: v.ratio,
            ign: v.ign,
            guildName: v.guildName,
            contactUrl: v.contactUrl,
            note: v.note,
          });
        });

        container.querySelector("#btnVaultSignInSync")?.addEventListener("click", () => openAuthModal());
      };

      bindVaultInputs();
    }

    container.querySelectorAll("[data-shard-tab]").forEach((b) => {
      b.addEventListener("click", () => {
        sf.subtab = b.dataset.shardTab;
        renderShardsView(container);
      });
    });

    container.querySelector("#btnOpenPostShardModal")?.addEventListener("click", () => openShardPostModal());
    container.querySelector("#btnEmptyPostShard")?.addEventListener("click", () => openShardPostModal());
    bindCommonCardActions(container);
  }

  function renderViewport() {
    const vp = document.getElementById("mainViewport");
    if (!vp || !STATE.hub) return;
    if (STATE.view === "overview") renderOverview(vp);
    else if (STATE.view === "encounter") renderEncounter(vp);
    else if (STATE.view === "guild" || STATE.view === "kirin" || STATE.view === "guildraid" || STATE.view === "riftboss") renderGuildHub(vp);
    else if (STATE.view === "secretzone") renderSecretZone(vp);
    else if (STATE.view === "uber") renderUberBoss(vp);
    else if (STATE.view === "shikigami") renderShikigami(vp);
    else if (STATE.view === "souls") renderSouls(vp);
    else if (STATE.view === "pvp") renderPvp(vp);
    else if (STATE.view === "builder") renderBuilder(vp);
    else if (STATE.view === "shards") renderShardsView(vp);
    else if (STATE.view === "cg") renderCgGallery(vp);
  }

  /* Global Search Dropdown (Active Language Only) */
  function setupGlobalSearch() {
    const inp = document.getElementById("globalSearchInput");
    const dd = document.getElementById("globalSearchDropdown");

    inp.addEventListener("input", () => {
      const q = inp.value.trim().toLowerCase();
      if (!q || !STATE.hub) {
        dd.hidden = true;
        return;
      }

      const hits = [];
      const estWdaySearch = getCurrentEstWeekdayIndex();
      getAllGuildBossEntries().forEach((entry) => {
        if (hits.length < 7 && matchesGuildEntryQuery(entry, q)) {
          const r = entry.raw;
          const meta = getGuildEntryBadgeMeta(entry, estWdaySearch);
          hits.push({
            kind: `${ui("kindGuild")} • ${meta.groupBadge}`,
            name: t(r.title),
            img: r.boss_avatar,
            act: () => {
              STATE.guildHubState.activeUid = entry.uid;
              STATE.guildHubState.groupFilter = "all";
              STATE.guildHubState.q = "";
              setView("guild");
            },
          });
        }
      });
      getSecretZonesList().forEach((z) => {
        if (hits.length < 10 && matchesSecretZoneQuery(z, q)) {
          const zKind = z.kind === "blitz" ? `${ui("kindSecret")} • ${ui("secretTagBlitz")}` : ui("kindSecret");
          hits.push({
            kind: zKind,
            name: t(z.title),
            img: z.boss_avatar,
            act: () => {
              STATE.secretZoneState.zoneKey = z.key;
              STATE.secretZoneState.kindFilter = "all";
              STATE.secretZoneState.q = "";
              setView("secretzone");
            },
          });
        }
      });
      STATE.hub.encounter_bosses.forEach((b) => {
        if (matchesI18nQuery(b.name, q)) {
          hits.push({ kind: ui("kindBoss"), name: t(b.name), img: b.boss_icon_url, act: () => { STATE.selectedBossKey = b.boss_key; setView("encounter"); } });
        }
      });
      STATE.hub.shikigami.forEach((h) => {
        if (hits.length < 14 && matchesHeroQuery(h, q)) {
          const rTag = h.is_collab ? `${h.rarity} • ${ui("collabTag")}` : h.rarity;
          hits.push({ kind: `${ui("kindHero")} • ${rTag}`, name: t(h.name), img: h.avatar_url, act: () => openHeroDrawer(h.heroid) });
        }
      });
      STATE.hub.souls.forEach((s) => {
        if (hits.length < 18 && matchesI18nQuery(s.name, q)) {
          hits.push({
            kind: ui("kindSoul"),
            name: t(s.name),
            img: s.icon_url,
            act: () => {
              STATE.soulFilter.subtab = "souls";
              STATE.soulFilter.q = t(s.name);
              setView("souls");
            },
          });
        }
      });

      if (!hits.length) {
        dd.innerHTML = `<div style="padding:10px 12px;font-size:12.5px;color:var(--text-muted);">${esc(ui("searchEmpty"))}</div>`;
      } else {
        dd.innerHTML = hits
          .map(
            (h, idx) => `
            <button type="button" class="search-hit" data-hit-idx="${idx}">
              <img src="${esc(h.img)}" alt="" />
              <div class="search-hit-meta">
                <span class="search-hit-name">${esc(h.name)}</span>
                <span class="search-hit-kind">${esc(h.kind)}</span>
              </div>
            </button>`
          )
          .join("");
        dd.querySelectorAll("[data-hit-idx]").forEach((btn) => {
          btn.addEventListener("click", () => {
            const h = hits[Number(btn.dataset.hitIdx)];
            dd.hidden = true;
            inp.value = "";
            if (h) h.act();
          });
        });
      }
      dd.hidden = false;
    });

    document.addEventListener("click", (e) => {
      if (!e.target.closest(".global-search-wrap")) {
        dd.hidden = true;
      }
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "/" && document.activeElement !== inp && !["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement?.tagName)) {
        e.preventDefault();
        inp.focus();
      } else if (e.key === "Escape") {
        dd.hidden = true;
        closeHeroDrawer();
        closeWelcomeModal();
        closeShardModal();
        closeAuthModal();
        closeTradeReqModal();
      }
    });
  }

  /* ========================================================================
     Initialization & Live Clock Polling
     ======================================================================== */

  const ULTRA_ROTATION_ORDER = [
    "douhun",
    "jixing",
    "qiaojin",
    "yisui",
    "zhoushu",
    "menghuo",
    "kuangfeng",
  ];
  const ULTRA_BASE_MONDAY_UTC = Date.UTC(2026, 6, 27);

  function refreshLiveScheduleFlags(hub) {
    if (!hub || !Array.isArray(hub.encounter_bosses)) return;
    // Game server day follows EST (UTC - 5h), matching VN_TZ - 12h
    const estNow = new Date(Date.now() - 5 * 3600 * 1000);
    const estYear = estNow.getUTCFullYear();
    const estMonth = estNow.getUTCMonth();
    const estDate = estNow.getUTCDate();
    const jsDay = estNow.getUTCDay(); // 0=Sun..6=Sat
    const estWeekday = (jsDay + 6) % 7; // 0=Mon..6=Sun

    const todayUtcMidnight = Date.UTC(estYear, estMonth, estDate);
    const curMondayUtc = todayUtcMidnight - estWeekday * 86400000;
    const weekOffset = Math.floor((curMondayUtc - ULTRA_BASE_MONDAY_UTC) / (7 * 86400000));

    hub.encounter_bosses.forEach((b, idx) => {
      const dayIdx = typeof b.day_index === "number" ? b.day_index : idx;
      b.is_today = dayIdx === estWeekday;
      if (b.is_ultra && Array.isArray(b.buff_steps) && b.buff_steps.length) {
        const len = ULTRA_ROTATION_ORDER.length;
        const curIdx = (((dayIdx + weekOffset) % len) + len) % len;
        const nxtIdx = (((dayIdx + weekOffset + 1) % len) + len) % len;
        const thisKey = ULTRA_ROTATION_ORDER[curIdx];
        const nextKey = ULTRA_ROTATION_ORDER[nxtIdx];
        b.this_week_buff_key = thisKey;
        b.next_week_buff_key = nextKey;
        b.buff_steps.forEach((bs) => {
          bs.is_this_week = bs.buff_key === thisKey;
          bs.is_next_week = bs.buff_key === nextKey;
        });
      }
    });
  }

  const HUB_BUNDLE_VERSION = "20270102_v4";

  async function fetchHubPayload(bustCache = false) {
    const qs = bustCache ? `?v=${HUB_BUNDLE_VERSION}&t=${Date.now()}` : `?v=${HUB_BUNDLE_VERSION}`;
    for (const url of [`/data/hub_i18n.json${qs}`, `/api/hub${qs}`]) {
      try {
        const r = await fetch(url, { cache: bustCache ? "no-store" : "no-cache" });
        if (r.ok) {
          const data = await r.json();
          if (data && Array.isArray(data.shikigami)) {
            refreshLiveScheduleFlags(data);
            return data;
          }
        }
      } catch {
        /* try fallback endpoint */
      }
    }
    throw new Error("Failed to load hub dataset");
  }

  async function bootstrap() {
    applyTheme();
    applySidebarState();

    document.querySelectorAll(".lang-btn").forEach((btn) => {
      btn.addEventListener("click", () => setLanguage(btn.dataset.lang));
    });

    document.getElementById("btnThemeToggle")?.addEventListener("click", () => {
      STATE.theme = STATE.theme === "dark" ? "light" : "dark";
      localStorage.setItem("onmyoji_theme", STATE.theme);
      applyTheme();
    });

    document.getElementById("btnCloseDrawer")?.addEventListener("click", closeHeroDrawer);
    document.getElementById("heroDrawerOverlay")?.addEventListener("click", (e) => {
      if (e.target.id === "heroDrawerOverlay") closeHeroDrawer();
    });

    document.getElementById("btnCloseShardModal")?.addEventListener("click", closeShardModal);
    document.getElementById("shardModalOverlay")?.addEventListener("click", (e) => {
      if (e.target.id === "shardModalOverlay") closeShardModal();
    });

    document.getElementById("btnCloseAuthModal")?.addEventListener("click", closeAuthModal);
    document.getElementById("authModalOverlay")?.addEventListener("click", (e) => {
      if (e.target.id === "authModalOverlay") closeAuthModal();
    });

    document.getElementById("btnCloseTradeReqModal")?.addEventListener("click", closeTradeReqModal);
    document.getElementById("tradeReqModalOverlay")?.addEventListener("click", (e) => {
      if (e.target.id === "tradeReqModalOverlay") closeTradeReqModal();
    });

    document.getElementById("btnOpenWelcome")?.addEventListener("click", openWelcomeModal);
    document.getElementById("btnCloseWelcome")?.addEventListener("click", closeWelcomeModal);
    document.getElementById("btnConfirmWelcome")?.addEventListener("click", closeWelcomeModal);
    document.getElementById("welcomeModalOverlay")?.addEventListener("click", (e) => {
      if (e.target.id === "welcomeModalOverlay") closeWelcomeModal();
    });

    document.getElementById("btnToggleSidebar")?.addEventListener("click", () => {
      if (window.innerWidth <= 820) {
        const sb = document.getElementById("sidebar");
        const bd = document.getElementById("sidebarBackdrop");
        const open = sb.classList.toggle("open");
        bd.hidden = !open;
        document.body.style.overflow = open ? "hidden" : "";
      } else {
        STATE.sidebarCollapsed = !STATE.sidebarCollapsed;
        localStorage.setItem("onmyoji_sidebar_collapsed", STATE.sidebarCollapsed ? "1" : "0");
        applySidebarState();
      }
    });

    document.getElementById("btnMobileSearchToggle")?.addEventListener("click", () => {
      const tb = document.querySelector(".topbar");
      const btn = document.getElementById("btnMobileSearchToggle");
      if (!tb) return;
      const open = tb.classList.toggle("mobile-search-open");
      btn?.classList.toggle("active", open);
      if (open) {
        document.getElementById("globalSearchInput")?.focus();
      }
    });

    document.getElementById("sidebarBackdrop")?.addEventListener("click", () => {
      document.getElementById("sidebar").classList.remove("open");
      document.getElementById("sidebarBackdrop").hidden = true;
      document.body.style.overflow = "";
    });

    document.getElementById("btnSyncData")?.addEventListener("click", async () => {
      try {
        const isLocalPy = ["127.0.0.1", "localhost"].includes(window.location.hostname);
        if (isLocalPy) {
          const res = await fetch("/api/sync", { method: "POST" });
          if (res.ok) {
            const json = await res.json();
            if (json && json.hub) {
              refreshLiveScheduleFlags(json.hub);
              STATE.hub = json.hub;
              renderChrome();
              renderViewport();
              showToast(ui("toastSynced"));
              return;
            }
          }
        }
        STATE.hub = await fetchHubPayload(true);
        renderChrome();
        renderViewport();
        showToast(ui("toastSynced"));
      } catch {
        /* ignore */
      }
    });

    setupGlobalSearch();

    await initSupabaseAuth();
    STATE.hub = await fetchHubPayload(false);
    hydrateCgStoriesFromMongo();
    hydrateSecretZonesFromMongo();
    hydrateRiftBossesFromMongo();
    hydrateGuildKirinFromMongo();
    hydrateBossDefenseFromMongo();
    try {
      const sp = new URLSearchParams(window.location.search);
      const qView = sp.get("view");
      if (
        qView &&
        ["overview", "encounter", "guild", "kirin", "bossdefense", "guildraid", "riftboss", "secretzone", "uber", "shikigami", "souls", "pvp", "builder", "shards", "cg"].includes(qView)
      ) {
        if (qView === "kirin") {
          STATE.view = "guild";
          STATE.guildHubState.groupFilter = "kirin";
          STATE.guildHubState.activeUid = "kr__universal";
        } else if (qView === "bossdefense" || qView === "guildraid") {
          STATE.view = "guild";
          STATE.guildHubState.groupFilter = "defense";
          STATE.guildHubState.activeUid = "bd__defense_universal";
        } else if (qView === "riftboss") {
          STATE.view = "guild";
          STATE.guildHubState.groupFilter = "rift";
          STATE.guildHubState.activeUid = "rf__dragon";
        } else {
          STATE.view = qView;
        }
      }
      const qGuild = sp.get("guild");
      if (qGuild) {
        STATE.guildHubState.activeUid = qGuild;
      }
      const qKirin = sp.get("kirin");
      if (qKirin) {
        STATE.guildHubState.activeUid = `kr__${qKirin}`;
      }
      const qRift = sp.get("rift");
      if (qRift) {
        STATE.guildHubState.activeUid = `rf__${qRift}`;
      }
      const qZone = sp.get("zone");
      if (qZone) {
        STATE.secretZoneState.zoneKey = qZone;
      }
      if (sp.get("post")) {
        STATE.shardFilter.focusPostId = sp.get("post");
      }
      const qBvid = sp.get("bvid");
      if (qBvid && STATE.hub && Array.isArray(STATE.hub.encounter_bosses)) {
        for (const b of STATE.hub.encounter_bosses) {
          if ((b.normal_teams || []).some((t) => t.bvid === qBvid)) {
            STATE.view = "encounter";
            STATE.selectedBossKey = b.boss_key;
            break;
          }
          const hitBuff = (b.buff_steps || []).find((bs) => (bs.teams || []).some((t) => t.bvid === qBvid));
          if (hitBuff) {
            STATE.view = "encounter";
            STATE.selectedBossKey = b.boss_key;
            STATE.selectedBuffKeyByBoss[b.boss_key] = hitBuff.buff_key;
            break;
          }
        }
      }
    } catch {}
    renderChrome();
    renderViewport();
    renderTelemetry();

    if (!localStorage.getItem("onmyoji_welcome_v1")) {
      openWelcomeModal();
    }

    setInterval(renderTelemetry, 1000);
    setInterval(() => {
      if (STATE.hub) refreshLiveScheduleFlags(STATE.hub);
    }, 60000);
  }

  bootstrap();
})();
