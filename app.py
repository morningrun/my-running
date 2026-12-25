<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>복사골 통합 접수시스템</title>
    
    <!-- 카카오톡 대회/행사 접수 미리보기 -->
    <meta property="og:title" content="복사골 통합 접수시스템">
    <meta property="og:description" content="복사골 통합 접수시스템에서 대회 및 행사 참가 현황을 확인하세요!">
    <meta property="og:type" content="website">
    <meta property="og:url" content="https://morningrun.github.io/boksakol_TOTAL/">
    <meta property="og:image" content="https://morningrun.github.io/boksakol_TOTAL/BOKSAKOL_TOTAL.png">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">

    <!-- 스마트폰 홈 화면 추가 아이콘 및 앱 설정 -->
    <link rel="apple-touch-icon" href="https://morningrun.github.io/boksakol_TOTAL/BOKSAKOL_TOTAL.png">
    <link rel="icon" type="image/png" href="https://morningrun.github.io/boksakol_TOTAL/BOKSAKOL_TOTAL.png">
    <link rel="manifest" href="./manifest.json">

    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
    <meta name="theme-color" content="#1e293b">

    <style>
        :root {
            --primary: #0f172a;        
            --accent: #1d4ed8;          
            --accent-hover: #1e40af;
            --event-accent: #7e22ce;
            --event-accent-dark: #6b21a8;
            --etc-accent: #0f766e;
            --success: #059669;        
            --danger: #dc2626;          
            --bg-color: #f8fafc;       
            --card-bg: #ffffff;
            --text-main: #1e293b;
            --text-sub: #334155;        
            --border: #cbd5e1;
        }

        html { scroll-behavior: smooth; }

        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: var(--bg-color); margin: 0; padding: 10px; color: var(--text-main); -webkit-tap-highlight-color: transparent; }
        .container { max-width: 650px; margin: 0 auto; background: var(--card-bg); padding: 18px; border-radius: 16px; box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06); border: 1px solid #e2e8f0; }
        
        .main-title-box { text-align: center; margin: 6px 0 10px 0; }
        .main-title { font-size: 1.6rem; font-weight: 800; color: var(--primary); letter-spacing: -0.5px; }

        .privacy-notice-badge {
            font-size: 0.73rem;
            color: #64748b;
            background: #f1f5f9;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            padding: 5px 10px;
            text-align: center;
            margin-bottom: 12px;
            font-weight: 700;
            line-height: 1.3;
        }

        .sticky-tab-group {
            position: sticky;
            top: 0;
            z-index: 100;
            background: var(--card-bg);
            padding-top: 4px;
            padding-bottom: 8px;
        }

        .tab-group { display: flex; gap: 6px; background: #cbd5e1; padding: 4px; border-radius: 12px; backdrop-filter: blur(8px); box-shadow: 0 4px 12px rgba(0,0,0,0.05); }
        .tab-btn { flex: 1; padding: 11px 4px; font-size: 0.85rem; border: none; background: transparent; color: var(--text-sub); font-weight: 700; border-radius: 9px; cursor: pointer; transition: all 0.2s; text-align: center; white-space: nowrap; }
        .tab-btn.active { background: var(--card-bg); color: var(--accent); box-shadow: 0 3px 10px rgba(0,0,0,0.08); font-weight: 800; }

        .search-box { margin-bottom: 8px; }
        .search-input { width: 100%; padding: 7px 10px; font-size: 0.85rem; border: 1.5px solid var(--border); border-radius: 8px; background: #ffffff; outline: none; box-sizing: border-box; transition: border-color 0.2s; font-weight: 600; }
        .search-input:focus { border-color: var(--accent); }

        .content-card-box { background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 14px; padding: 12px; box-shadow: 0 2px 6px rgba(0,0,0,0.02); }
        .race-content-card-box { background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 14px; padding: 12px; margin-bottom: 16px; box-shadow: 0 2px 6px rgba(0,0,0,0.02); }

        .swipe-wrapper { overflow: hidden; width: 100%; position: relative; transition: height 0.25s ease-out; touch-action: pan-y; }
        .swipe-container { display: flex; width: 300%; transition: transform 0.25s cubic-bezier(0.25, 1, 0.5, 1); will-change: transform; align-items: flex-start; }
        
        .swipe-pane { width: 33.3333%; flex-shrink: 0; box-sizing: border-box; opacity: 0; transition: opacity 0.15s ease; pointer-events: none; height: 0; overflow: hidden; padding: 0; background: transparent; border: none; }
        .swipe-pane.active-pane { opacity: 1; pointer-events: auto; height: auto; overflow: visible; }

        #race-card-container { display: flex; flex-direction: column; gap: 8px; }

        .race-card-item { 
            background: #ffffff; 
            border: 1.5px solid #cbd5e1; 
            border-radius: 12px; 
            overflow: hidden; 
            cursor: pointer; 
            transition: transform 0.35s cubic-bezier(0.25, 1, 0.5, 1), border-color 0.3s ease, background-color 0.3s ease, box-shadow 0.3s ease; 
            box-shadow: 0 2px 5px rgba(15, 23, 42, 0.04); 
            will-change: transform;
            user-select: none;
        }
        
        .race-card-item:not(.selected-target).type-race-card { border-color: #cbd5e1 !important; border-left: 4px solid #3b82f6 !important; background: #ffffff; opacity: 0.96; }
        .race-card-item:not(.selected-target).type-event-card { border-color: #cbd5e1 !important; border-left: 4px solid #a855f7 !important; background: #ffffff; opacity: 0.96; }
        .race-card-item:not(.selected-target).type-etc-card { border-color: #cbd5e1 !important; border-left: 4px solid #0d9488 !important; background: #ffffff; opacity: 0.96; }
        .race-card-item:not(.selected-target):hover { opacity: 1; box-shadow: 0 4px 10px rgba(15, 23, 42, 0.08); }

        .race-card-item.selected-target.selected-race { border: 2px solid #1d4ed8 !important; box-shadow: 0 10px 24px rgba(29, 78, 216, 0.24); background: #ffffff !important; opacity: 1 !important; }
        .race-card-item.selected-target.selected-event { border: 2px solid #7e22ce !important; box-shadow: 0 10px 24px rgba(126, 34, 206, 0.24); background: #ffffff !important; opacity: 1 !important; }
        .race-card-item.selected-target.selected-etc { border: 2px solid #0f766e !important; box-shadow: 0 10px 24px rgba(15, 118, 110, 0.24); background: #ffffff !important; opacity: 1 !important; }

        .race-card-item.ended-race { background: #e2e8f0 !important; border: 1.5px solid #94a3b8 !important; border-left: 4px solid #64748b !important; opacity: 0.94; box-shadow: none; }
        .race-card-item.ended-race .race-card-header { background: #e2e8f0 !important; color: #334155 !important; }
        .race-card-item.ended-race .race-card-title-area { color: #334155 !important; }
        .race-card-item.ended-race.selected-target { background: #e2e8f0 !important; border: 2px solid #64748b !important; opacity: 1 !important; }
        .race-card-item.ended-race.selected-target .race-card-header { background: #cbd5e1 !important; color: #0f172a !important; }
        
        .race-card-header { padding: 13px 14px; display: flex; justify-content: space-between; align-items: center; background: #ffffff; width: 100%; box-sizing: border-box; transition: background-color 0.25s ease, color 0.25s ease; }
        .race-card-item.selected-target.selected-race:not(.ended-race) .race-card-header { background: linear-gradient(135deg, #2563eb 0%, #1e40af 100%) !important; color: #ffffff !important; }
        .race-card-item.selected-target.selected-event:not(.ended-race) .race-card-header { background: linear-gradient(135deg, #9333ea 0%, #6b21a8 100%) !important; color: #ffffff !important; }
        .race-card-item.selected-target.selected-etc:not(.ended-race) .race-card-header { background: linear-gradient(135deg, #0d9488 0%, #0f766e 100%) !important; color: #ffffff !important; }

        .race-card-title-area { font-size: 1.03rem; font-weight: 800; display: flex; align-items: center; gap: 6px; line-height: 1.3; color: #0f172a; flex-wrap: wrap; }
        .race-card-item.selected-target:not(.ended-race) .race-card-title-area { color: #ffffff !important; text-shadow: 0 1px 2px rgba(0,0,0,0.18); }
        
        .badge-type-race { font-size: 0.75rem; padding: 2px 8px; border-radius: 999px; font-weight: 900; background: #dbeafe; color: #1e40af; border: 1.5px solid #60a5fa; }
        .badge-type-event { font-size: 0.75rem; padding: 2px 8px; border-radius: 999px; font-weight: 900; background: #f3e8ff; color: #6b21a8; border: 1.5px solid #c084fc; }
        .badge-type-etc { font-size: 0.75rem; padding: 2px 8px; border-radius: 999px; font-weight: 900; background: #ccfbf1; color: #0f766e; border: 1.5px solid #5eead4; }

        .race-card-item.selected-target:not(.ended-race) .badge-type-race,
        .race-card-item.selected-target:not(.ended-race) .badge-type-event,
        .race-card-item.selected-target:not(.ended-race) .badge-type-etc { background: #ffffff; border-color: #ffffff; box-shadow: 0 2px 5px rgba(0, 0, 0, 0.16); }
        .race-card-item.selected-target:not(.ended-race) .badge-type-race { color: #1e40af; }
        .race-card-item.selected-target:not(.ended-race) .badge-type-event { color: #6b21a8; }
        .race-card-item.selected-target:not(.ended-race) .badge-type-etc { color: #0f766e; }

        .status-badge { font-size: 0.72rem; padding: 2px 7px; border-radius: 999px; font-weight: 800; white-space: nowrap; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; }
        .status-badge.active-badge { background: #dcfce7; color: #15803d; border: 1px solid #86efac; }
        .status-badge.extra-badge { background: #fef3c7; color: #b45309; border: 1px solid #fcd34d; }
        .status-badge.closed-badge { background: #fef2f2; color: #dc2626; border: 1px solid #fecaca; }
        .status-badge.ended { background: #cbd5e1; color: #334155; border: 1px solid #94a3b8; }

        .dday-badge { font-size: 0.72rem; padding: 2px 7px; border-radius: 999px; font-weight: 800; white-space: nowrap; background: #eff6ff; color: #1d4ed8; border: 1px solid #bfdbfe; }
        .dday-badge.d-day { background: #fef2f2; color: #dc2626; border: 1px solid #fecaca; }

        .race-toggle-icon { font-size: 0.8rem; color: #475569; transition: transform 0.2s ease; flex-shrink: 0; padding-left: 8px; }
        .race-card-item.selected-target:not(.ended-race) .race-toggle-icon { color: #ffffff !important; }
        .race-card-item.expanded .race-toggle-icon { transform: rotate(180deg); }

        .race-card-body { padding: 12px 14px 14px 16px; display: none; border-top: 1.5px solid #bfdbfe; border-left: 5px solid #1d4ed8; background: #eef6ff; width: 100%; box-sizing: border-box; color: #0f172a; }
        .race-card-item.selected-event:not(.ended-race) .race-card-body { border-top-color: #e9d5ff; border-left-color: #7e22ce; background: #f6eeff; }
        .race-card-item.selected-etc:not(.ended-race) .race-card-body { border-top-color: #99f6e4; border-left-color: #0f766e; background: #f0fdfa; }
        .race-card-item.expanded .race-card-body { display: flex; flex-direction: column; gap: 4px; }
        .race-card-item.ended-race .race-card-body { background: #f1f5f9 !important; border-top-color: #cbd5e1 !important; border-left-color: #64748b !important; color: #334155 !important; }

        .homepage-link-btn { display: inline-flex; align-items: center; gap: 4px; background: #ffffff; color: #1d4ed8; border: 1.5px solid #60a5fa; padding: 2px 8px; border-radius: 6px; font-size: 0.78rem; font-weight: 800; text-decoration: none; }
        .selected-event:not(.ended-race) .homepage-link-btn { color: #7e22ce; border-color: #c084fc; }
        .selected-etc:not(.ended-race) .homepage-link-btn { color: #0f766e; border-color: #5eead4; }

        .collapsible-section { display: flex; flex-direction: column; gap: 8px; max-height: 3000px; overflow: hidden; transition: max-height 0.4s ease, opacity 0.3s ease; opacity: 1; }
        .collapsible-section.hidden-animated { max-height: 0 !important; opacity: 0 !important; margin-top: 0 !important; padding-top: 0 !important; padding-bottom: 0 !important; border-width: 0 !important; pointer-events: none; }

        .ended-section-container { margin-top: 10px; border: 1.5px dashed #cbd5e1; border-radius: 12px; background: #ffffff; overflow: hidden; padding: 6px; }
        .ended-section-header { padding: 10px 12px; display: flex; justify-content: space-between; align-items: center; cursor: pointer; font-weight: 800; font-size: 0.9rem; color: #475569; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; user-select: none; }
        .ended-section-body { padding: 8px 4px 4px 4px; display: none; flex-direction: column; gap: 6px; }
        .ended-section-container.expanded .ended-section-body { display: flex; }
        .ended-section-container.expanded .ended-toggle-icon { transform: rotate(180deg); }

        .status-members-scroll { max-height: 280px; overflow-y: auto; padding-right: 2px; }
        .apply-group-scroll { max-height: 460px; overflow-y: auto; padding-right: 2px; }

        .member-card { display: flex; flex-direction: column; padding: 4px 8px; margin-bottom: 3px; background: #ffffff; border: 1.5px solid var(--border); border-radius: 6px; gap: 2px; }
        .member-info { display: flex; justify-content: space-between; align-items: center; gap: 4px; min-height: 22px; }
        .member-name-area { font-weight: 800; font-size: 0.85rem; color: var(--primary); display: flex; align-items: center; gap: 4px; overflow: hidden; }
        
        .applied-badge { font-size: 0.68rem; padding: 1px 5px; border-radius: 4px; font-weight: 800; display: inline-flex; align-items: center; gap: 2px; white-space: nowrap; }
        .applied-badge.style-full { background: #faf5ff; color: #7e22ce; border: 1px solid #e9d5ff; }
        .applied-badge.style-half { background: #fffbeb; color: #b45309; border: 1px solid #fde68a; }
        .applied-badge.style-10k { background: #f0f9ff; color: #0369a1; border: 1px solid #bae6fd; }
        .applied-badge.style-5k { background: #f0fdf4; color: #15803d; border: 1px solid #bbf7d0; }
        .applied-badge.style-attend { background: #f0f9ff; color: #0284c7; border: 1px solid #bae6fd; }
        .applied-badge.style-family { background: #faf5ff; color: #9333ea; border: 1px solid #e9d5ff; }
        .applied-badge.style-etc { background: #f0fdfa; color: #0f766e; border: 1px solid #99f6e4; }

        .btn-group { display: flex; gap: 3px; width: 100%; flex-wrap: wrap; margin-bottom: 2px; }
        .btn-group button { flex: 1; min-width: 60px; padding: 3px 2px; font-size: 0.72rem; border: 1.5px solid var(--border); border-radius: 4px; cursor: pointer; font-weight: 800; text-align: center; }
        
        .style-full { color: #7e22ce !important; }
        .style-half { color: #b45309 !important; }
        .style-10k { color: #0369a1 !important; }
        .style-5k { color: #15803d !important; }
        .style-attend { color: #0284c7 !important; }         
        .style-family { color: #9333ea !important; }         
        .style-etc { color: #0f766e !important; }

        .course-btn-style { background: #ffffff; color: var(--text-main); border-color: #cbd5e1; }
        button.selected-course { font-weight: 800; flex: 1.4 !important; cursor: default; font-size: 0.75rem !important; padding: 4px 2px !important; border-radius: 6px !important; }
        button.selected-course.style-10k { background: #f0f9ff !important; border-color: #bae6fd !important; color: #0369a1 !important; }
        button.selected-course.style-5k { background: #f0fdf4 !important; border-color: #bbf7d0 !important; color: #15803d !important; }
        button.selected-course.style-half { background: #fffbeb !important; border-color: #fde68a !important; color: #b45309 !important; }
        button.selected-course.style-full { background: #faf5ff !important; border-color: #e9d5ff !important; color: #7e22ce !important; }
        button.selected-course.style-attend { background: #f0f9ff !important; border-color: #bae6fd !important; color: #0284c7 !important; }
        button.selected-course.style-family { background: #faf5ff !important; border-color: #e9d5ff !important; color: #9333ea !important; }
        button.selected-course.style-etc { background: #f0fdfa !important; border-color: #99f6e4 !important; color: #0f766e !important; }
        button.btn-cancel { background: #fef2f2 !important; color: var(--danger) !important; border-color: #fecaca !important; font-weight: 800; flex: 0.6 !important; padding: 4px 2px !important; border-radius: 6px !important; }

        .admin-panel { background: var(--primary); color: white; padding: 16px; border-radius: 14px; margin-top: 24px; margin-bottom: 12px; box-shadow: 0 10px 25px rgba(15, 23, 42, 0.2); }
        .admin-panel h3 { margin: 12px 0 8px 0; font-size: 0.95rem; color: #38bdf8; }
        .admin-input-group { display: flex; flex-direction: column; gap: 6px; margin-bottom: 10px; }
        .admin-input-group input, .admin-input-group select, .admin-input-group textarea { padding: 9px 12px; border-radius: 8px; border: none; font-size: 0.88rem; outline: none; font-family: inherit; }
        .admin-link-box { display: flex; flex-direction: column; gap: 6px; background: #1e293b; padding: 10px; border-radius: 8px; border: 1px solid #334155; }
        .admin-link-top { display: flex; gap: 6px; }
        .admin-link-top select { background: #0f172a; color: white; font-weight: 700; flex: 1; }
        .admin-link-top input { flex: 1.2; min-width: 0; }
        
        .course-setting-grid { display: flex; flex-direction: column; gap: 6px; background: #1e293b; padding: 12px; border-radius: 10px; border: 1px solid #334155; margin-bottom: 6px; }
        .course-row { display: flex; align-items: center; justify-content: space-between; gap: 8px; font-size: 0.82rem; font-weight: 700; }
        .course-row label { display: flex; align-items: center; gap: 6px; cursor: pointer; min-width: 70px; }
        .course-row input[type="text"] { padding: 4px 8px; border-radius: 4px; border: 1px solid #475569; background: #0f172a; color: white; font-size: 0.8rem; text-align: right; width: 90px; }

        .etc-lines-wrap { display: flex; flex-direction: column; gap: 6px; }
        .etc-line-textarea {
            width: 100%;
            box-sizing: border-box;
            padding: 8px 12px;
            border-radius: 8px;
            border: none;
            background: #ffffff;
            color: #0f172a;
            font-size: 0.88rem;
            line-height: 1.4;
            resize: vertical;
            min-height: 40px;
            font-family: inherit;
        }
        
        #admin-race-list { max-height: 280px; overflow-y: auto; border: 1px solid #334155; border-radius: 10px; background: #0f172a; padding: 8px; }
        .race-admin-row, .member-admin-row { background: #1e293b; padding: 10px; border-radius: 8px; margin-bottom: 8px; border: 1px solid #334155; display: flex; justify-content: space-between; align-items: center; }
        .race-admin-row:last-child { margin-bottom: 0; }
        
        .excel-down-btn { background: var(--success); color: white; border: none; width: 100%; padding: 12px; border-radius: 8px; font-weight: 800; cursor: pointer; font-size: 0.95rem; margin-top: 10px; }
        .sync-loading { text-align: center; font-size: 0.75rem; color: #64748b; font-weight: 700; margin-top: 4px; }

        .footer-setting-box { display: flex; justify-content: space-between; align-items: center; margin-top: 24px; padding-top: 14px; border-top: 1.5px solid var(--border); }
        .footer-privacy-text { font-size: 0.7rem; color: #64748b; font-weight: 700; line-height: 1.3; }
        .admin-gear-icon-btn { background: #ffffff; border: 1.5px solid var(--border); font-size: 1.2rem; cursor: pointer; padding: 8px; color: var(--text-sub); border-radius: 50%; }

        .hidden { display: none; }
    </style>
</head>
<body>

<div class="container">
    <div class="main-title-box">
        <div class="main-title">복사골 통합 접수시스템</div>
        <div id="sync-status" class="sync-loading" style="display:none;"></div>
    </div>
    
    <div class="privacy-notice-badge">
        🔒 본 앱의 회원 정보 및 연락처는 동호회 행사 접수 목적으로만 사용되며 외부 유출이 엄격히 금지됩니다.
    </div>

    <div class="race-content-card-box" id="race-selector-wrapper">
        <div id="race-card-container"></div>
    </div>

    <div class="sticky-tab-group">
        <div class="tab-group">
            <button class="tab-btn active" id="tab-status-btn">접수 현황</button>
            <button class="tab-btn" id="tab-apply-btn">참가 신청</button>
            <button class="tab-btn" id="tab-members-btn">전체 회원현황</button>
        </div>
    </div>

    <div class="content-card-box">
        <div class="swipe-wrapper" id="swipe-wrapper" style="height: auto;">
            <div id="swipe-container" class="swipe-container">
                <div class="swipe-pane active-pane" id="pane-status">
                    <div id="status-summary-box" style="margin-bottom: 8px;"></div>
                    <div class="search-box">
                        <input type="text" id="status-search-input" class="search-input" placeholder="🔍 신청자 이름 검색 (예: 홍길동)" oninput="renderStatusTab()">
                    </div>
                    <div id="status-detail-list" style="margin-top: 6px;"></div>
                </div>
                <div class="swipe-pane" id="pane-apply">
                    <div class="search-box">
                        <input type="text" id="apply-search-input" class="search-input" placeholder="🔍 회원 이름 검색 (예: 홍길동)" oninput="renderMemberList()">
                    </div>
                    <div id="member-list-wrapper"></div>
                </div>
                <div class="swipe-pane" id="pane-members">
                    <div id="member-stats-summary"></div>
                    <div class="search-box" style="margin-top: 10px;">
                        <input type="text" id="members-search-input" class="search-input" placeholder="🔍 전체 회원 이름 검색 (예: 홍길동)" oninput="renderAllMembersTab()">
                    </div>
                    <div id="all-member-list-wrapper" style="margin-top: 10px;"></div>
                </div>
            </div>
        </div>
    </div>

    <!-- 관리자 통합 패널 -->
    <div id="admin-panel" class="admin-panel hidden">
        <h3>통합 관리자 설정 (마라톤 대회 / 행사 / 기타 관리)</h3>
        
        <div style="background:#1e293b; padding:12px; border-radius:10px; border:1px solid #334155; margin-bottom:14px;">
            <h3 style="margin:0 0 8px 0; color:#38bdf8;">현재 선택 항목 신청자 명부 엑셀 다운로드</h3>
            <button class="excel-down-btn" id="excel-down-action-btn" style="margin-top:0;">현재 선택된 항목 엑셀(CSV) 다운로드</button>
        </div>

        <h3 id="race-form-title" style="margin-top:6px;">새 항목 등록 (마라톤 대회 / 행사 / 기타)</h3>
        <div class="admin-input-group">
            <input type="hidden" id="edit-race-id" value="">
            
            <div style="display:flex; align-items:center; gap:8px; margin-bottom:4px;">
                <label style="font-size:0.85rem; font-weight:700; color:#38bdf8;">등록 구분:</label>
                <select id="new-item-type" onchange="toggleItemTypeFields(true)" style="flex:1; padding:7px; border-radius:6px; background:#0f172a; color:white; font-weight:700;">
                    <option value="race">🏃‍♂️ 마라톤 대회</option>
                    <option value="event">🎉 일반 행사 (송년회, 야유회 등)</option>
                    <option value="etc">📝 기타 (찬반투표, 설문, 참여여부 등)</option>
                </select>
            </div>

            <input type="text" id="new-race-name" placeholder="명칭 (예: 2027 후쿠오카 마라톤 / 회비 인상 찬반투표)">
            <input type="text" id="new-race-location" placeholder="장소 (예: 삼척시민운동장 / 대회의실)">
            <input type="text" id="new-race-date" placeholder="일자 및 요일 (예: 2026.04.13(일))">
            <input type="text" id="new-race-deadline" placeholder="마감일 (예: 2026.12.31까지 / 투표마감일)">

            <!-- 기타 전용: 두 줄 아래에 자유 입력 3줄 (엔터 줄바꿈 지원, 앞머리 멘트 없음) -->
            <div id="etc-extra-lines-wrap" class="etc-lines-wrap hidden">
                <textarea id="etc-line-1" class="etc-line-textarea" rows="1" placeholder="내용 입력 (엔터로 줄바꿈)"></textarea>
                <textarea id="etc-line-2" class="etc-line-textarea" rows="1" placeholder="내용 입력 (엔터로 줄바꿈)"></textarea>
                <textarea id="etc-line-3" class="etc-line-textarea" rows="1" placeholder="내용 입력 (엔터로 줄바꿈)"></textarea>
            </div>

            <div class="admin-link-box">
                <div style="font-size:0.8rem; font-weight:700; color:#38bdf8;">관련 링크 설정 (선택입력)</div>
                <div class="admin-link-top">
                    <select id="new-race-link-type" onchange="handleLinkTypeChange()">
                        <option value="대회홈페이지">대회홈페이지</option>
                        <option value="행사지 약도">행사지 약도</option>
                        <option value="참고 링크">참고 링크</option>
                        <option value="직접입력">직접입력</option>
                    </select>
                    <input type="text" id="new-race-link-custom" placeholder="직접 입력 (예: 설문 안내)" class="hidden">
                </div>
                <input type="url" id="new-race-homepage" placeholder="URL 주소 (예: https://...)">
            </div>

            <input type="text" id="new-race-memo" placeholder="기타 안내 (예: 투표 기준, 집결시간 등 / 선택입력)">
            
            <div style="display:flex; align-items:center; gap:8px; margin-top:4px;">
                <label style="font-size:0.85rem; font-weight:700; color:#38bdf8;">진행 상태:</label>
                <select id="new-race-status" style="padding:6px 10px; border-radius:6px; background:#0f172a; color:white; font-weight:700;">
                    <option value="자동(날짜기준)">자동 (마감일·'마감'문구 기준 / 기본)</option>
                    <option value="진행중">🟢 접수진행중 (수동 강제 오픈)</option>
                    <option value="추가접수중">🟡 추가접수중 (수동 오픈)</option>
                    <option value="강제마감">🔴 강제 접수마감</option>
                    <option value="종료">완전 종료</option>
                </select>
            </div>
            
            <!-- 마라톤 코스 설정 영역 -->
            <div id="race-course-setting-wrapper">
                <div style="font-size:0.82rem; font-weight:700; color:#38bdf8; margin-top:6px;">마라톤 코스 및 참가비 설정</div>
                <div class="course-setting-grid">
                    <div class="course-row"><label><input type="checkbox" class="race-course-chk" value="5km" checked> 5km</label><input type="text" id="price-5km" value="50,000"></div>
                    <div class="course-row"><label><input type="checkbox" class="race-course-chk" value="10km" checked> 10km</label><input type="text" id="price-10km" value="50,000"></div>
                    <div class="course-row"><label><input type="checkbox" class="race-course-chk" value="하프" checked> 하프</label><input type="text" id="price-half" value="50,000"></div>
                    <div class="course-row"><label><input type="checkbox" class="race-course-chk" value="풀코스" checked> 풀코스</label><input type="text" id="price-full" value="50,000"></div>
                    <div class="course-row"><label><input type="checkbox" class="race-course-chk" value="기타1" id="chk-custom-1"> 기타1:</label><input type="text" id="custom-course-1-name" placeholder="명칭" style="width:70px; text-align:left;" disabled><input type="text" id="price-custom-1" value="50,000" disabled></div>
                    <div class="course-row"><label><input type="checkbox" class="race-course-chk" value="기타2" id="chk-custom-2"> 기타2:</label><input type="text" id="custom-course-2-name" placeholder="명칭" style="width:70px; text-align:left;" disabled><input type="text" id="price-custom-2" value="50,000" disabled></div>
                </div>
            </div>

            <!-- 일반 행사 항목 설정 영역 -->
            <div id="event-option-setting-wrapper" class="hidden">
                <div style="font-size:0.82rem; font-weight:700; color:#38bdf8; margin-top:6px;">행사 선택 항목 및 참가비 설정</div>
                <div class="course-setting-grid">
                    <div class="course-row"><label><input type="checkbox" class="event-opt-chk" value="참석" checked> 기본1</label><input type="text" id="event-opt-1" value="참석" style="width:110px; text-align:left;"><input type="text" id="price-ev-1" value="0"></div>
                    <div class="course-row"><label><input type="checkbox" class="event-opt-chk" value="참석(가족동반)" checked> 기본2</label><input type="text" id="event-opt-2" value="참석(가족동반)" style="width:110px; text-align:left;"><input type="text" id="price-ev-2" value="0"></div>
                    <div class="course-row"><label><input type="checkbox" class="event-opt-chk" value="여분1" id="chk-ev-custom-1"> 기타1:</label><input type="text" id="ev-custom-1-name" placeholder="명칭" style="width:110px; text-align:left;" disabled><input type="text" id="price-ev-custom-1" value="0" disabled></div>
                    <div class="course-row"><label><input type="checkbox" class="event-opt-chk" value="여분2" id="chk-ev-custom-2"> 기타2:</label><input type="text" id="ev-custom-2-name" placeholder="명칭" style="width:110px; text-align:left;" disabled><input type="text" id="price-ev-custom-2" value="0" disabled></div>
                </div>
            </div>

            <!-- 기타(투표/설문/참여여부) 선택 항목 설정 영역 -->
            <div id="etc-option-setting-wrapper" class="hidden">
                <div style="font-size:0.82rem; font-weight:700; color:#5eead4; margin-top:6px;">기타 선택지 설정 (투표·참여여부 등 / 참가비 미표시)</div>
                <div class="course-setting-grid">
                    <div class="course-row"><label><input type="checkbox" class="etc-opt-chk" checked> 항목1</label><input type="text" id="etc-opt-1" value="찬성" placeholder="항목명" style="flex:1; text-align:left;"></div>
                    <div class="course-row"><label><input type="checkbox" class="etc-opt-chk" checked> 항목2</label><input type="text" id="etc-opt-2" value="반대" placeholder="항목명" style="flex:1; text-align:left;"></div>
                    <div class="course-row"><label><input type="checkbox" class="etc-opt-chk" id="chk-etc-custom-1"> 항목3:</label><input type="text" id="etc-opt-3" value="기권" placeholder="항목명" style="flex:1; text-align:left;" disabled></div>
                    <div class="course-row"><label><input type="checkbox" class="etc-opt-chk" id="chk-etc-custom-2"> 항목4:</label><input type="text" id="etc-opt-4" value="" placeholder="직접 입력" style="flex:1; text-align:left;" disabled></div>
                    <div class="course-row"><label><input type="checkbox" class="etc-opt-chk" id="chk-etc-custom-3"> 항목5:</label><input type="text" id="etc-opt-5" value="" placeholder="직접 입력" style="flex:1; text-align:left;" disabled></div>
                    <div class="course-row"><label><input type="checkbox" class="etc-opt-chk" id="chk-etc-custom-4"> 항목6:</label><input type="text" id="etc-opt-6" value="" placeholder="직접 입력" style="flex:1; text-align:left;" disabled></div>
                </div>
            </div>

            <div style="display:flex; gap:6px; margin-top:6px;">
                <button id="race-save-btn" style="flex:1; background:#2563eb; color:white; border:none; padding:10px; border-radius:8px; font-weight:800; cursor:pointer;">항목 추가하기</button>
                <button id="race-cancel-btn" style="background:#475569; color:white; border:none; padding:10px 12px; border-radius:8px; font-weight:800; cursor:pointer; display:none;">취소</button>
            </div>
        </div>

        <h3 style="margin-top:14px;">등록된 대회 및 행사 목록 관리 (최신순 · 스크롤)</h3>
        <div id="admin-race-list"></div>

        <h3 style="margin-top:16px;">신규 회원 직접 추가</h3>
        <div class="admin-input-group">
            <input type="text" id="admin-add-name" placeholder="이름">
            <input type="text" id="admin-add-phone" placeholder="핸드폰번호 (예: 010-0000-0000)">
            <input type="text" id="admin-add-birth" placeholder="생년월일 (예: 68.08.10)">
            <select id="admin-add-gender"><option value="남">남성</option><option value="여">여성</option></select>
            <input type="text" id="admin-add-join" placeholder="가입년월 (예: 07년 5월)">
            <select id="admin-add-size"><option value="90">90호</option><option value="95" selected>95호</option><option value="100">100호</option><option value="105">105호</option><option value="110">110호</option></select>
            <button id="member-add-btn" style="background:#059669; color:white; border:none; padding:10px; border-radius:8px; font-weight:800; cursor:pointer;">회원 등록하기</button>
        </div>

        <h3 style="margin-top:16px;">전체 회원 정보 관리 (수정/삭제)</h3>
        <div id="admin-member-list" style="max-height:250px; overflow-y:auto; margin-top:6px;"></div>

        <h3 style="margin-top:16px;">관리자 비밀번호 변경</h3>
        <div style="display:flex; gap:6px;">
            <input type="password" id="new-admin-password" placeholder="새 비밀번호 입력" style="flex:1; padding:9px; border-radius:8px; border:none;">
            <button id="pwd-change-btn" style="background:#059669; color:white; border:none; padding:9px 12px; border-radius:8px; font-weight:800; cursor:pointer;">변경</button>
        </div>

        <button id="admin-close-btn" style="width:100%; margin-top:16px; background:#475569; color:white; border:none; padding:11px; border-radius:8px; cursor:pointer; font-weight:800;">관리자 설정 닫기</button>
    </div>

    <div class="footer-setting-box">
        <div class="footer-privacy-text">* 등록된 정보는 동호회 외 외부 유출을 금합니다.</div>
        <button class="admin-gear-icon-btn" id="admin-open-btn" title="관리자 설정">⚙️</button>
    </div>
</div>

<script>
    const API_URL = "https://script.google.com/macros/s/AKfycbxk2ZwIvgIc6FtzgrmF63V_YicWzLawgWL5gBshtfHT4yopmdsFHo_t0HsAIY8tKvJN/exec";
    const CACHE_KEY = "boksagol_total_cache_v3";

    let globalMembers = [];
    let globalRaces = [];
    let globalApplications = {};
    let adminPassword = "1234";
    let selectedRaceId = "";
    let activePaneIndex = 0;
    let isOtherRacesHidden = false;
    let hasFetchedInitialServerData = false;

    function escapeHtml(str) {
        if (!str) return "";
        return String(str)
            .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;").replace(/'/g, "&#039;");
    }

    function stripRawMarkers(str) {
        return String(str || "")
            .replace(/\|\|ETCNOTES:[\s\S]*$/i, "")
            .replace(/\|\|MEMO:[\s\S]*$/i, "")
            .replace(/\|\|HPLABEL:[^\|]*/gi, "")
            .replace(/\|\|HP:[^\|]*/gi, "")
            .trim();
    }

    function formatMultilineHtml(str) {
        return escapeHtml(stripRawMarkers(str)).replace(/\r?\n/g, "<br>");
    }

    function normalizeUrl(rawUrl) {
        if (!rawUrl) return "";
        const trimmed = String(rawUrl).trim();
        if (!trimmed) return "";
        return /^https?:\/\//i.test(trimmed) ? trimmed : "https://" + trimmed;
    }

    function getHomepageLabel(race) {
        const trimmed = String(race && race.homepageLabel ? race.homepageLabel : "").trim();
        if (trimmed) return trimmed;
        if (race && race.itemType === 'event') return "행사지 약도";
        if (race && race.itemType === 'etc') return "참고 링크";
        return "대회홈페이지";
    }

    function decodeEtcNotesPayload(raw) {
        if (!raw) return null;
        try {
            const parsed = JSON.parse(decodeURIComponent(raw.trim()));
            if (Array.isArray(parsed)) return [parsed[0] || "", parsed[1] || "", parsed[2] || ""];
        } catch (e) {}
        try {
            const parsed = JSON.parse(raw.trim());
            if (Array.isArray(parsed)) return [parsed[0] || "", parsed[1] || "", parsed[2] || ""];
        } catch (e) {}
        return null;
    }

    function unpackRaceExtra(race) {
        if (!race) return race;
        let loc = String(race.location || "");
        let hp = String(race.homepage || "");
        let hpLabel = String(race.homepageLabel || "");
        let memo = String(race.memo || "");
        let etcNotes = Array.isArray(race.etcNotes) ? [...race.etcNotes] : ["", "", ""];

        const memoMarkerIdx = memo.indexOf("||ETCNOTES:");
        if (memoMarkerIdx !== -1) {
            const decoded = decodeEtcNotesPayload(memo.slice(memoMarkerIdx + 11));
            if (decoded) etcNotes = decoded;
            memo = memo.slice(0, memoMarkerIdx).trim();
        }

        const locMarkerIdx = loc.indexOf("||ETCNOTES:");
        if (locMarkerIdx !== -1) {
            const decoded = decodeEtcNotesPayload(loc.slice(locMarkerIdx + 11));
            if (decoded && !etcNotes.some(Boolean)) etcNotes = decoded;
            loc = loc.slice(0, locMarkerIdx).trim();
        }

        const memoMatch = loc.match(/\|\|MEMO:([\s\S]*)$/);
        if (memoMatch) {
            const rawMemo = memoMatch[1];
            const innerIdx = rawMemo.indexOf("||ETCNOTES:");
            if (innerIdx !== -1) {
                const decoded = decodeEtcNotesPayload(rawMemo.slice(innerIdx + 11));
                if (decoded && !etcNotes.some(Boolean)) etcNotes = decoded;
                if (!memo) memo = rawMemo.slice(0, innerIdx).trim();
            } else if (!memo) {
                memo = rawMemo.trim();
            }
            loc = loc.replace(/\|\|MEMO:[\s\S]*$/, "").trim();
        }

        const labelMatch = loc.match(/\|\|HPLABEL:([^\|]*)/);
        if (labelMatch) { if (!hpLabel) hpLabel = labelMatch[1].trim(); loc = loc.replace(/\|\|HPLABEL:[^\|]*/, "").trim(); }
        const hpMatch = loc.match(/\|\|HP:([^\|]*)/);
        if (hpMatch) { if (!hp) hp = hpMatch[1].trim(); loc = loc.replace(/\|\|HP:[^\|]*/, "").trim(); }

        race.location = stripRawMarkers(loc);
        race.homepage = hp;
        race.homepageLabel = hpLabel;
        race.memo = stripRawMarkers(memo);
        race.etcNotes = [0, 1, 2].map(i => stripRawMarkers(etcNotes[i] || ""));
        return race;
    }

    function getEtcNotesCombined(race) {
        const notes = Array.isArray(race.etcNotes) ? race.etcNotes : ["", "", ""];
        const cleaned = notes.map(n => stripRawMarkers(n)).filter(Boolean);
        if (cleaned.length > 0) return cleaned;
        const fallbackMemo = stripRawMarkers(race.memo || "");
        return fallbackMemo ? [fallbackMemo] : [];
    }

    function packLocationWithExtra(location, homepage, homepageLabel, memo) {
        let packed = stripRawMarkers(location);
        const hp = String(homepage || "").trim();
        const lbl = String(homepageLabel || "").trim();
        const mm = String(memo || "").trim();
        if (hp) packed += `||HP:${hp}`;
        if (lbl) packed += `||HPLABEL:${lbl}`;
        if (mm) packed += `||MEMO:${mm}`;
        return packed;
    }

    function packEtcMemo(memo, etcNotes) {
        const base = stripRawMarkers(memo);
        const cleanNotes = (etcNotes || []).map(v => stripRawMarkers(v));
        if (!cleanNotes.some(Boolean)) return base;
        return `${base}||ETCNOTES:${encodeURIComponent(JSON.stringify(cleanNotes))}`;
    }

    function getCourseStyleClass(course) {
        if (!course) return '';
        if (course.includes('풀코스')) return 'style-full';
        if (course.includes('하프')) return 'style-half';
        if (course.includes('10k')) return 'style-10k';
        if (course.includes('5k') || course.includes('3.5k')) return 'style-5k';
        if (course.includes('참석(가족동반)') || course.includes('가족동반')) return 'style-family';  
        if (course.includes('참석')) return 'style-attend';             
        return 'style-etc';
    }

    function parseCourses(coursesStr) {
        if (!coursesStr) return [];
        let rawList = coursesStr.split(',');
        let result = [], temp = "";
        rawList.forEach(item => {
            item = item.trim();
            if (!item) return;
            temp = temp ? temp + ", " + item : item;
            if ((temp.match(/\(/g) || []).length === (temp.match(/\)/g) || []).length) {
                result.push(temp);
                temp = "";
            }
        });
        if (temp) result.push(temp);
        return result.filter(c => c.trim().length > 0);
    }

    function extractParsedDate(str) {
        if (!str) return null;
        const match = String(str).match(/(\d{4})\s*(?:년|[./-])\s*(\d{1,2})\s*(?:월|[./-])\s*(\d{1,2})/);
        if (!match) return null;
        const parsed = new Date(parseInt(match[1], 10), parseInt(match[2], 10) - 1, parseInt(match[3], 10));
        parsed.setHours(0, 0, 0, 0);
        return parsed;
    }

    function formatKoreanYearMonthDay(dateStr) {
        const parsed = extractParsedDate(dateStr);
        if (parsed) return `${parsed.getFullYear()}년 ${parsed.getMonth() + 1}월 ${parsed.getDate()}일`;
        return String(dateStr || "").trim();
    }

    function calculateDDay(dateStr) {
        const targetDate = extractParsedDate(dateStr);
        if (!targetDate) return "";
        const today = new Date(); today.setHours(0, 0, 0, 0);
        const diffDays = Math.round((targetDate - today) / (1000 * 60 * 60 * 24));
        if (diffDays === 0) return "D-Day";
        return diffDays > 0 ? `D-${diffDays}` : `D+${Math.abs(diffDays)}`;
    }

    function calculateAge(member) {
        let birthStr = member.birth;
        if (!birthStr || birthStr === "-" || birthStr === "undefined" || birthStr === "null") return null;
        let clean = String(birthStr).replace(/[^0-9]/g, "");
        if (clean.length < 6) return null;
        let yy = parseInt(clean.substring(0, 2), 10);
        let mm = parseInt(clean.substring(2, 4), 10) || 1;
        let dd = parseInt(clean.substring(4, 6), 10) || 1;
        let fullYear = yy >= 50 ? 1900 + yy : 2000 + yy;
        const today = new Date();
        let age = today.getFullYear() - fullYear;
        if ((today.getMonth() + 1) < mm || ((today.getMonth() + 1) === mm && today.getDate() < dd)) age--;
        return age;
    }

    function calculateAgeGroup(member) {
        let age = calculateAge(member);
        if (age === null || age < 30) return "기타/미지정";
        if (age < 40) return "30대";
        if (age < 50) return "40대";
        if (age < 60) return "50대";
        if (age < 70) return "60대";
        return "70대 이상";
    }

    function isManualOpenStatus(status) { return status === "진행중" || status === "추가접수중"; }

    function isDeadlinePassed(race) {
        const status = race.status || "";
        if (status === "강제마감") return true;
        if (isManualOpenStatus(status)) return false;
        const deadlineStr = String(race.deadline || "").trim();
        if (deadlineStr.includes("마감") && !deadlineStr.includes("미정") && !deadlineStr.includes("마감시") && !deadlineStr.includes("마감 시")) return true;
        const deadlineDate = extractParsedDate(deadlineStr);
        if (deadlineDate) {
            const today = new Date(); today.setHours(0, 0, 0, 0);
            deadlineDate.setDate(deadlineDate.getDate() + 1);
            if (today >= deadlineDate) return true;
        }
        return false;
    }

    function isDatePassed(race) {
        const status = race.status || "";
        if (status === "종료") return true;
        if (isManualOpenStatus(status)) return false;
        const name = race.name || "";
        if (name.includes("[종료]") || name.includes("종료")) return true;
        if (race.itemType === 'etc') return false;
        const raceDate = extractParsedDate(race.date);
        if (raceDate) {
            const today = new Date(); today.setHours(0, 0, 0, 0);
            raceDate.setDate(raceDate.getDate() + 1);
            if (today >= raceDate) return true;
        }
        return false;
    }

    function isRaceEnded(race) { return isDatePassed(race) || isDeadlinePassed(race); }

    function compareByClosestDate(a, b) {
        const dateA = extractParsedDate(a.date) || extractParsedDate(a.deadline);
        const dateB = extractParsedDate(b.date) || extractParsedDate(b.deadline);
        if (dateA && dateB) { const diff = dateA.getTime() - dateB.getTime(); if (diff !== 0) return diff; }
        else if (dateA && !dateB) return -1;
        else if (!dateA && dateB) return 1;
        return String(a.name || "").localeCompare(String(b.name || ""), 'ko');
    }

    function getRaceSortTimestamp(race) {
        const d = extractParsedDate(race.date) || extractParsedDate(race.deadline);
        if (d) return d.getTime();
        const idNum = parseInt(String(race.id || "").replace(/\D/g, ""), 10);
        return isNaN(idNum) ? 0 : idNum;
    }

    function pickDefaultNearestRaceId(races) {
        if (!races || races.length === 0) return "";
        const activeRaces = races.filter(r => !isRaceEnded(r)).sort(compareByClosestDate);
        if (activeRaces.length > 0) return activeRaces[0].id;
        return [...races].sort((a, b) => getRaceSortTimestamp(b) - getRaceSortTimestamp(a))[0].id;
    }

    function applyDataPayload(data, forceNearestDefault = false) {
        globalMembers = data.members || [];
        globalRaces = (data.races || []).map(r => unpackRaceExtra({ ...r }));
        globalApplications = data.applications || {};
        if (data.adminPassword) adminPassword = data.adminPassword;
        if (globalRaces.length === 0) { selectedRaceId = ""; return; }
        if (forceNearestDefault || !selectedRaceId || !globalRaces.some(r => r.id === selectedRaceId)) {
            selectedRaceId = pickDefaultNearestRaceId(globalRaces);
        }
    }

    function saveCacheData(data) { try { localStorage.setItem(CACHE_KEY, JSON.stringify(data)); } catch (e) {} }
    function loadCacheData() { try { const raw = localStorage.getItem(CACHE_KEY); return raw ? JSON.parse(raw) : null; } catch (e) { return null; } }

    function setSyncIndicator(text) {
        const el = document.getElementById('sync-status');
        if (!el) return;
        el.textContent = text || '';
        el.style.display = text ? 'block' : 'none';
    }

    async function fetchServerData(silent = false, forceNearestDefault = false) {
        try {
            if (!silent) setSyncIndicator("최신 데이터 동기화 중...");
            const response = await fetch(API_URL + "?action=getData");
            const data = await response.json();
            applyDataPayload(data, forceNearestDefault);
            hasFetchedInitialServerData = true;
            saveCacheData({ members: globalMembers, races: globalRaces, applications: globalApplications, adminPassword });
            setSyncIndicator("");
            refreshUI();
        } catch (error) {
            console.error("데이터 동기화 실패:", error);
            hasFetchedInitialServerData = true;
            setSyncIndicator("");
            refreshUI();
        }
    }

    function refreshUI() {
        renderRaceCards();
        renderMemberList();
        renderStatusTab();
        renderAllMembersTab();
        updateSwipeWrapperHeight();
        if (!document.getElementById('admin-panel').classList.contains('hidden')) {
            renderAdminRaceList();
            renderAdminMemberList();
        }
    }

    function updateSwipeWrapperHeight() {
        requestAnimationFrame(() => {
            const wrapper = document.getElementById('swipe-wrapper');
            const panes = [document.getElementById('pane-status'), document.getElementById('pane-apply'), document.getElementById('pane-members')];
            if (wrapper && panes[activePaneIndex] && panes[activePaneIndex].scrollHeight > 0) {
                wrapper.style.height = panes[activePaneIndex].scrollHeight + 'px';
            }
        });
    }

    function switchTab(index) {
        activePaneIndex = Math.max(0, Math.min(2, index));
        const container = document.getElementById('swipe-container');
        ['tab-status-btn', 'tab-apply-btn', 'tab-members-btn'].forEach((id, i) => document.getElementById(id).classList.toggle('active', i === activePaneIndex));
        ['pane-status', 'pane-apply', 'pane-members'].forEach((id, i) => document.getElementById(id).classList.toggle('active-pane', i === activePaneIndex));
        container.style.transform = `translateX(-${activePaneIndex * 33.3333}%)`;
        if (activePaneIndex === 0) renderStatusTab();
        else if (activePaneIndex === 1) renderMemberList();
        else renderAllMembersTab();
        updateSwipeWrapperHeight();
    }

    function initSwipeGesture() {
        const wrapper = document.getElementById('swipe-wrapper');
        const container = document.getElementById('swipe-container');
        if (!wrapper || !container) return;

        let startX = 0, startY = 0, deltaX = 0, isHorizontalSwipe = false, tracking = false;

        wrapper.addEventListener('touchstart', (e) => {
            if (e.touches.length !== 1) return;
            startX = e.touches[0].clientX;
            startY = e.touches[0].clientY;
            deltaX = 0;
            isHorizontalSwipe = false;
            tracking = true;
            container.style.transition = 'none';
        }, { passive: true });

        wrapper.addEventListener('touchmove', (e) => {
            if (!tracking || e.touches.length !== 1) return;
            const dx = e.touches[0].clientX - startX;
            const dy = e.touches[0].clientY - startY;
            if (!isHorizontalSwipe && Math.abs(dx) > 12 && Math.abs(dx) > Math.abs(dy) * 1.3) {
                isHorizontalSwipe = true;
            }
            if (!isHorizontalSwipe) return;
            deltaX = dx;
            const basePercent = -activePaneIndex * 33.3333;
            const dragPercent = (deltaX / wrapper.clientWidth) * 33.3333;
            container.style.transform = `translateX(${basePercent + dragPercent}%)`;
        }, { passive: true });

        const finishSwipe = () => {
            if (!tracking) return;
            tracking = false;
            container.style.transition = 'transform 0.25s cubic-bezier(0.25, 1, 0.5, 1)';
            if (isHorizontalSwipe) {
                const threshold = Math.min(70, wrapper.clientWidth * 0.18);
                if (deltaX < -threshold && activePaneIndex < 2) switchTab(activePaneIndex + 1);
                else if (deltaX > threshold && activePaneIndex > 0) switchTab(activePaneIndex - 1);
                else switchTab(activePaneIndex);
            } else {
                container.style.transform = `translateX(-${activePaneIndex * 33.3333}%)`;
            }
        };

        wrapper.addEventListener('touchend', finishSwipe, { passive: true });
        wrapper.addEventListener('touchcancel', finishSwipe, { passive: true });
    }

    function renderRaceCards() {
        const container = document.getElementById('race-card-container');
        if (!container) return;
        if (globalRaces.length === 0) {
            container.innerHTML = "<div style='font-size:0.85rem; color:#dc2626; font-weight:700; padding:6px;'>⚠️ 등록된 항목이 없습니다. 관리자 설정(⚙️)에서 등록해주세요!</div>";
            return;
        }
        container.innerHTML = '';
        const activeRaces = [], endedRaces = [];
        globalRaces.forEach(race => (isDatePassed(race) ? endedRaces : activeRaces).push(race));

        activeRaces.sort((a, b) => (a.id === selectedRaceId ? -1 : b.id === selectedRaceId ? 1 : compareByClosestDate(a, b)));
        endedRaces.sort((a, b) => getRaceSortTimestamp(b) - getRaceSortTimestamp(a));

        const hiddenClass = isOtherRacesHidden ? ' hidden-animated' : '';
        const selectedRace = globalRaces.find(r => r.id === selectedRaceId);
        if (selectedRace) container.appendChild(createRaceCardElement(selectedRace, isDatePassed(selectedRace), true));

        const remainingActive = activeRaces.filter(r => r.id !== selectedRaceId);
        const remainingEnded = endedRaces.filter(r => r.id !== selectedRaceId);

        if (remainingActive.length > 0) {
            const othersWrapper = document.createElement('div');
            othersWrapper.id = 'other-races-wrapper';
            othersWrapper.className = 'collapsible-section' + hiddenClass;
            remainingActive.forEach(race => othersWrapper.appendChild(createRaceCardElement(race, false, false)));
            container.appendChild(othersWrapper);
        }

        if (remainingEnded.length > 0) {
            const endedSection = document.createElement('div');
            endedSection.id = 'ended-races-wrapper';
            endedSection.className = 'ended-section-container collapsible-section' + hiddenClass;
            endedSection.innerHTML = `<div class="ended-section-header" onclick="this.parentElement.classList.toggle('expanded'); setTimeout(updateSwipeWrapperHeight, 50);"><span>🏁 종료된 목록 (${remainingEnded.length}개)</span><div class="ended-toggle-icon" style="transition: transform 0.2s;">▼</div></div>`;
            const bodyDiv = document.createElement('div');
            bodyDiv.className = 'ended-section-body';
            remainingEnded.forEach(race => bodyDiv.appendChild(createRaceCardElement(race, true, false)));
            endedSection.appendChild(bodyDiv);
            container.appendChild(endedSection);
        }
    }

    function buildEtcBodyHtml(race, deadlineDisplay, homepageHtml) {
        const combinedNotes = getEtcNotesCombined(race);
        const notesHtml = combinedNotes.map(n => `<div>${formatMultilineHtml(n)}</div>`).join('');
        const directMemo = stripRawMarkers(race.memo || "");
        const showExtraMemo = directMemo && !combinedNotes.includes(directMemo) ? `<div>${formatMultilineHtml(directMemo)}</div>` : "";
        const pendingNotice = (!hasFetchedInitialServerData && !notesHtml && !showExtraMemo)
            ? `<div style="color:#64748b; font-size:0.8rem;">• 안내 내용을 불러오는 중입니다...</div>`
            : "";
        return `<div>• 마감일: ${deadlineDisplay}</div>${notesHtml}${showExtraMemo}${homepageHtml}${pendingNotice}`;
    }

    function createRaceCardElement(race, isEnded, isTopMost) {
        const card = document.createElement('div');
        const isSelected = (race.id === selectedRaceId);
        const itemType = race.itemType || 'race';
        const isEvent = itemType === 'event';
        const isEtc = itemType === 'etc';

        let cardClasses = ['race-card-item', isEtc ? 'type-etc-card' : (isEvent ? 'type-event-card' : 'type-race-card')];
        cardClasses.push(isEnded ? 'ended-race' : 'active-race');
        if (isSelected) {
            cardClasses.push('selected-target', 'expanded');
            cardClasses.push(isEtc ? 'selected-etc' : (isEvent ? 'selected-event' : 'selected-race'));
        }
        card.className = cardClasses.join(' ');

        const deadlineClosed = isDeadlinePassed(race);
        let badgeText = "접수진행중", badgeClass = "active-badge";
        if (isEnded) { badgeText = "종료됨"; badgeClass = "ended"; }
        else if (deadlineClosed) { badgeText = "접수마감"; badgeClass = "closed-badge"; }
        else if (race.status === "추가접수중") { badgeText = "추가접수중"; badgeClass = "extra-badge"; }

        const typeBadge = isEtc ? `<span class="badge-type-etc">📝 기타</span>` : (isEvent ? `<span class="badge-type-event">🎉 행사</span>` : `<span class="badge-type-race">🏃‍♂️ 대회</span>`);
        const ddayText = (!isEnded && !isEtc) ? calculateDDay(race.date) : "";
        const ddayBadgeHtml = ddayText ? `<span class="dday-badge ${ddayText === 'D-Day' ? 'd-day' : ''}">${ddayText}</span>` : "";

        const ended = isRaceEnded(race);
        const deadlineDisplay = ended ? `<span style="color: var(--danger); font-weight: 800;">마감됨</span>` : escapeHtml(race.deadline || "마감일 미정");

        const safeHomepage = normalizeUrl(race.homepage);
        const homepageHtml = safeHomepage
            ? `<div style="margin-top: 2px; display: flex; align-items: center; gap: 6px; flex-wrap: wrap;"><span>• ${escapeHtml(getHomepageLabel(race))}:</span><a href="${escapeHtml(safeHomepage)}" target="_blank" rel="noopener noreferrer" class="homepage-link-btn" onclick="event.stopPropagation();">🔗 바로가기</a></div>`
            : "";

        const memoHtml = stripRawMarkers(race.memo) ? `<div>${formatMultilineHtml(race.memo)}</div>` : "";

        const bodyDetailHtml = isEtc
            ? buildEtcBodyHtml(race, deadlineDisplay, homepageHtml)
            : `<div>• 일자: ${escapeHtml(race.date)}</div><div>• 장소: ${escapeHtml(race.location || '장소 미정')}</div><div style="margin-top: 1px;"><div>• 항목 및 참가비</div><div style="padding-left: 12px; margin-top: 1px;">${parseCourses(race.courses).map(c => `<div style="font-size: 0.82rem; font-weight: 700; margin-top: 2px;">- ${escapeHtml(c)}</div>`).join('') || '<div>- 참석</div>'}</div></div><div style="margin-top: 1px;">• 마감일: ${deadlineDisplay}</div>${homepageHtml}${memoHtml}`;

        card.innerHTML = `
            <div class="race-card-header">
                <div class="race-card-title-area"><span class="status-badge ${badgeClass}">${badgeText}</span>${typeBadge}${ddayBadgeHtml}<span>${escapeHtml(race.name)}</span></div>
                <div class="race-toggle-icon" style="transform: ${isSelected ? 'rotate(180deg)' : 'rotate(0deg)'};">▼</div>
            </div>
            <div class="race-card-body"><div style="display: flex; flex-direction: column; gap: 4px; font-size: 0.85rem; font-weight: 700;">${bodyDetailHtml}</div></div>
        `;

        card.onclick = function(e) {
            e.stopPropagation();
            if (isTopMost) {
                isOtherRacesHidden = !isOtherRacesHidden;
                ['other-races-wrapper', 'ended-races-wrapper'].forEach(id => {
                    const el = document.getElementById(id);
                    if (el) el.classList.toggle('hidden-animated', isOtherRacesHidden);
                });
                setTimeout(updateSwipeWrapperHeight, 400);
            } else {
                selectedRaceId = race.id;
                isOtherRacesHidden = false;
                refreshUI();
            }
        };
        return card;
    }

    function renderMemberList() {
        const wrapper = document.getElementById('member-list-wrapper');
        if (!wrapper) return;
        wrapper.innerHTML = '';
        const currentRace = globalRaces.find(r => r.id === selectedRaceId);
        if (!currentRace) { wrapper.innerHTML = "<div style='text-align:center; padding:30px; color:#94a3b8; font-weight:700;'>항목을 먼저 등록해주세요.</div>"; return; }

        const ended = isRaceEnded(currentRace);
        if (ended) wrapper.innerHTML = `<div style='text-align:center; padding:12px; color:#dc2626; font-weight:700; background:#fef2f2; border-radius:6px; margin-bottom:8px; font-size:0.82rem;'>🔒 접수/참여가 마감된 항목입니다.</div>`;

        const raceApps = globalApplications[selectedRaceId] || {};
        const availableCoursesWithPrice = parseCourses(currentRace.courses);
        const availableCourses = availableCoursesWithPrice.map(c => c.replace(/\s*\(.*?\)/g, "").trim()).filter(Boolean);
        const keyword = (document.getElementById('apply-search-input')?.value || "").trim().toLowerCase();

        const courseGroups = {};
        availableCourses.forEach(c => courseGroups[c] = []);
        const unappliedMembers = [];

        globalMembers.forEach(member => {
            const name = String(member.name || "").trim();
            const appliedCourseRaw = raceApps[name];
            const matchesKeyword = !keyword || name.toLowerCase().includes(keyword);
            if (appliedCourseRaw) {
                const cleanCourse = appliedCourseRaw.replace(/\s*\(.*?\)/g, "").trim();
                (courseGroups[cleanCourse] || courseGroups[availableCourses[0]] || []).push({ member, matchesKeyword });
            } else unappliedMembers.push({ member, matchesKeyword });
        });

        let htmlContent = "";
        availableCourses.forEach(courseName => {
            const items = keyword ? (courseGroups[courseName] || []).filter(i => i.matchesKeyword) : (courseGroups[courseName] || []);
            if (items.length === 0 && keyword) return;
            const badgeStyle = getCourseStyleClass(courseName);
            htmlContent += `<div style="margin-bottom: 12px; background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 10px; padding: 8px;"><div style="font-weight: 800; font-size: 0.9rem; color: var(--primary); margin-bottom: 6px; display: flex; justify-content: space-between; border-bottom: 1.5px solid #cbd5e1; padding-bottom: 4px;"><span class="${badgeStyle}">• ${escapeHtml(courseName)}</span><span style="font-size: 0.75rem; background: #e2e8f0; color: #334155; padding: 1px 6px; border-radius: 4px;">${items.length}명</span></div>`;
            if (items.length === 0) htmlContent += `<div style="text-align:center; padding:8px; color:#94a3b8; font-size:0.8rem;">참여자가 없습니다.</div>`;
            else {
                htmlContent += `<div class="apply-group-scroll">`;
                items.sort((a, b) => a.member.name.localeCompare(b.member.name, 'ko')).forEach((item, idx) => {
                    const m = item.member;
                    const statusText = `${raceApps[m.name].replace(/\s*\(.*?원\)/g, "").trim()} 선택`;
                    htmlContent += `<div class="member-card"><div class="member-info"><div class="member-name-area"><span style="color:#64748b;">${idx + 1}.</span> <strong>${escapeHtml(m.name)}</strong></div><span class="applied-badge ${badgeStyle}">${escapeHtml(statusText)}</span></div><div class="btn-group">${!ended ? `<button class="selected-course ${badgeStyle}">${escapeHtml(statusText)}</button><button class="btn-cancel" onclick="confirmAndCancel('${escapeHtml(m.name)}')">취소</button>` : `<button class="selected-course ${badgeStyle}" style="flex:2 !important;">${escapeHtml(statusText)} (마감)</button>`}</div></div>`;
                });
                htmlContent += `</div>`;
            }
            htmlContent += `</div>`;
        });

        const filteredUnapplied = keyword ? unappliedMembers.filter(i => i.matchesKeyword) : unappliedMembers;
        if (filteredUnapplied.length > 0) {
            filteredUnapplied.sort((a, b) => a.member.name.localeCompare(b.member.name, 'ko'));
            htmlContent += `<div style="margin-top: 16px; border: 1.5px solid #cbd5e1; border-radius: 10px; padding: 8px;"><div style="font-weight: 800; font-size: 0.9rem; color: #475569; margin-bottom: 6px; border-bottom: 1.5px solid #cbd5e1; padding-bottom: 4px;">• 미참여 회원 (${filteredUnapplied.length}명)</div><div class="apply-group-scroll">`;
            filteredUnapplied.forEach((item, idx) => {
                const m = item.member;
                const btns = !ended
                    ? availableCoursesWithPrice.map(c => `<button class="course-btn-style" onclick="confirmAndApply('${escapeHtml(m.name)}', '${escapeHtml(c)}')">${escapeHtml(c.replace(/\s*\(.*?원\)/g, "").trim())}</button>`).join('')
                    : `<button style="background:#f1f5f9; color:#dc2626;" disabled>마감됨</button>`;
                htmlContent += `<div class="member-card"><div class="member-info"><div class="member-name-area"><span style="color:#94a3b8;">${idx + 1}.</span> <strong>${escapeHtml(m.name)}</strong></div><span style="font-size:0.68rem; background:#f1f5f9; color:#64748b; padding:1px 4px; border-radius:4px;">미선택</span></div><div class="btn-group">${btns}</div></div>`;
            });
            htmlContent += `</div></div>`;
        }
        wrapper.innerHTML = htmlContent;
        updateSwipeWrapperHeight();
    }

    function confirmAndApply(memberName, courseWithPrice) {
        const currentRace = globalRaces.find(r => r.id === selectedRaceId);
        if (!currentRace || isRaceEnded(currentRace)) return;
        if (confirm(`[${currentRace.name}]\n\n${memberName}님을 [${courseWithPrice.replace(/\s*\(.*?원\)/g, "").trim()}] 항목으로 등록하시겠습니까?`)) handleApply(memberName, courseWithPrice);
    }

    function confirmAndCancel(memberName) {
        const currentRace = globalRaces.find(r => r.id === selectedRaceId);
        if (!currentRace || isRaceEnded(currentRace)) return;
        if (confirm(`[${currentRace.name}]\n\n${memberName}님의 선택을 취소하시겠습니까?`)) handleCancel(memberName);
    }

    async function handleApply(memberName, course) {
        if (!globalApplications[selectedRaceId]) globalApplications[selectedRaceId] = {};
        globalApplications[selectedRaceId][memberName] = course;
        saveCacheData({ members: globalMembers, races: globalRaces, applications: globalApplications, adminPassword });
        refreshUI();
        fetch(`${API_URL}?action=applyRace&raceId=${encodeURIComponent(selectedRaceId)}&memberName=${encodeURIComponent(memberName)}&course=${encodeURIComponent(course)}`).catch(() => {});
    }

    async function handleCancel(memberName) {
        if (globalApplications[selectedRaceId]) delete globalApplications[selectedRaceId][memberName];
        saveCacheData({ members: globalMembers, races: globalRaces, applications: globalApplications, adminPassword });
        refreshUI();
        fetch(`${API_URL}?action=applyRace&raceId=${encodeURIComponent(selectedRaceId)}&memberName=${encodeURIComponent(memberName)}&course=`).catch(() => {});
    }

    function renderStatusTab() {
        const summaryBox = document.getElementById('status-summary-box');
        const detailList = document.getElementById('status-detail-list');
        if (!summaryBox || !detailList) return;
        summaryBox.innerHTML = ''; detailList.innerHTML = '';

        const currentRace = globalRaces.find(r => r.id === selectedRaceId);
        if (!currentRace) { summaryBox.innerHTML = "<div style='text-align:center; padding:30px; color:#94a3b8; font-weight:700;'>등록된 항목이 없습니다.</div>"; return; }

        const raceApps = globalApplications[selectedRaceId] || {};
        const totalCount = Object.keys(raceApps).length;
        const availableCourses = parseCourses(currentRace.courses).map(c => c.replace(/\s*\(.*?\)/g, "").trim()).filter(Boolean);
        const keyword = (document.getElementById('status-search-input')?.value || "").trim().toLowerCase();

        const courseGroups = {};
        availableCourses.forEach(c => courseGroups[c] = []);
        Object.keys(raceApps).forEach(memberName => {
            if (keyword && !memberName.toLowerCase().includes(keyword)) return;
            const course = (raceApps[memberName] || "").replace(/\s*\(.*?\)/g, "").trim();
            if (!courseGroups[course]) courseGroups[course] = [];
            courseGroups[course].push(memberName);
        });

        let activeCourses = availableCourses.filter(cName => (courseGroups[cName] || []).length > 0);
        if (activeCourses.length === 0) activeCourses = availableCourses;

        const courseSummaryStr = `(${activeCourses.map(c => `${c} ${(courseGroups[c] || []).length}명`).join(' / ')})`;
        const isEtc = currentRace.itemType === 'etc';
        const formattedDate = !isEtc ? formatKoreanYearMonthDay(currentRace.date) : "";
        const dateSubtitleHtml = formattedDate ? `<div style="font-size: 0.82rem; font-weight: 700; color: #475569; margin-bottom: 4px;">📅 ${escapeHtml(formattedDate)}</div>` : "";

        summaryBox.innerHTML = `<div style="padding: 2px 8px; text-align: center;"><div style="font-weight: 800; font-size: 1.0rem; color: var(--primary); margin-bottom: 2px;">[${escapeHtml(currentRace.name)}]</div>${dateSubtitleHtml}<div style="font-size: 0.92rem; font-weight: 700; color: #1e293b; margin-bottom: 3px;">총신청인원 <strong style="color: var(--accent); font-size: 1.1rem;">${totalCount}</strong>명</div><div style="font-size: 0.8rem; font-weight: 700; color: #334155;">${escapeHtml(courseSummaryStr)}</div></div>`;

        const isSingleCourse = activeCourses.length === 1;
        const outerGridStyle = isSingleCourse ? "grid-template-columns: 1fr;" : "grid-template-columns: repeat(auto-fit, minmax(105px, 1fr));";

        let detailHtml = `<div style="font-weight:800; font-size:0.9rem; margin-top:4px; margin-bottom:4px; color:var(--primary);">항목별 신청 현황</div><div style="display:grid; ${outerGridStyle} gap:6px;">`;

        activeCourses.forEach(courseName => {
            const membersInCourse = (courseGroups[courseName] || []).sort((a, b) => a.localeCompare(b, 'ko'));
            if (membersInCourse.length === 0 && keyword) return;
            const badgeStyle = getCourseStyleClass(courseName);

            const membersTagsHtml = membersInCourse.map((mName, idx) => `<div style="display:flex; align-items:center; background:#ffffff; border:1px solid #cbd5e1; padding:4px 6px; border-radius:4px; font-size:0.78rem; font-weight:800; color:var(--text-main); min-width:0;"><span style="color:#64748b; min-width:20px; flex-shrink:0;">${idx + 1}.</span><span style="overflow:hidden; text-overflow:ellipsis; white-space:nowrap;">${escapeHtml(mName)}</span></div>`).join('');
            const memberContainerStyle = isSingleCourse ? "display:grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap:4px;" : "display:flex; flex-direction:column; gap:2px;";

            detailHtml += `<div style="background:#ffffff; border:1.5px solid #cbd5e1; border-radius:8px; padding:6px; display:flex; flex-direction:column; gap:4px;"><div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1.5px solid #e2e8f0; padding-bottom:3px;"><span style="font-weight:800; font-size:0.82rem;" class="${badgeStyle}">• ${escapeHtml(courseName)}</span><span style="font-size:0.7rem; font-weight:800; background:#e2e8f0; color:#334155; padding:1px 5px; border-radius:3px;">${membersInCourse.length}명</span></div><div class="status-members-scroll" style="${memberContainerStyle}">${membersTagsHtml || '<div style="grid-column:1 / -1; font-size:0.75rem; color:#94a3b8; text-align:center; padding:8px;">내역 없음</div>'}</div></div>`;
        });

        detailHtml += `</div>`;
        detailList.innerHTML = detailHtml;
        updateSwipeWrapperHeight();
    }

    function renderAllMembersTab() {
        const summaryBox = document.getElementById('member-stats-summary');
        const listWrapper = document.getElementById('all-member-list-wrapper');
        if (!summaryBox || !listWrapper) return;
        let maleCount = 0, femaleCount = 0, totalAgeSum = 0, validAgeCount = 0;
        const ageGroupCounts = { "30대": 0, "40대": 0, "50대": 0, "60대": 0, "70대 이상": 0, "기타/미지정": 0 };
        globalMembers.forEach(m => {
            if (m.gender === "남") maleCount++; else if (m.gender === "여") femaleCount++;
            const age = calculateAge(m);
            if (age !== null) { totalAgeSum += age; validAgeCount++; }
            const group = calculateAgeGroup(m);
            ageGroupCounts[group] = (ageGroupCounts[group] || 0) + 1;
        });
        const avgAge = validAgeCount > 0 ? (totalAgeSum / validAgeCount).toFixed(1) : "0.0";
        const now = new Date();
        const ageGridHtml = ["30대", "40대", "50대", "60대", "70대 이상", "기타/미지정"].map(ag => `<div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:6px; padding:5px 4px; text-align:center;"><div style="font-size:0.71rem; font-weight:700; color:var(--text-sub);">${ag}</div><div style="font-size:0.9rem; font-weight:800; color:${ag === '기타/미지정' && ageGroupCounts[ag] > 0 ? 'var(--danger)' : 'var(--primary)'};">${ageGroupCounts[ag]}명</div></div>`).join('');
        summaryBox.innerHTML = `<div style="display:flex; flex-direction:column; gap:6px;"><div style="display:grid; grid-template-columns: 1fr 1fr; gap:6px;"><div style="background:#ffffff; border:1.5px solid var(--border); padding:8px; text-align:center; border-radius:8px;"><div style="font-size:0.78rem; color:var(--text-sub); font-weight:800;">총 회원수</div><div style="font-size:1.15rem; color:var(--accent); font-weight:800;">${globalMembers.length}명</div></div><div style="background:#ffffff; border:1.5px solid var(--border); padding:8px; text-align:center; border-radius:8px;"><div style="font-size:0.78rem; color:var(--text-sub); font-weight:800;">성별 분포</div><div style="font-size:0.98rem; color:var(--primary); font-weight:800;">남 ${maleCount} / 여 ${femaleCount}</div></div></div><div style="background:#ffffff; border:1.5px solid var(--border); border-radius:8px; padding:8px; text-align:center;"><div style="font-size:0.8rem; font-weight:800; color:var(--primary);">연대별 인원 분포</div><div style="font-size:0.7rem; font-weight:700; color:var(--accent); margin-bottom:4px;">(${now.getFullYear()}년 ${now.getMonth() + 1}월 기준 만 나이)</div><div style="display:grid; grid-template-columns: repeat(3, 1fr); gap:4px;">${ageGridHtml}</div><div style="border-top:1.5px solid #e2e8f0; padding-top:4px; margin-top:4px; font-size:0.82rem; font-weight:800;">전체 평균: <span style="color:var(--accent);">만 ${avgAge}세</span></div></div></div>`;

        const keyword = (document.getElementById('members-search-input')?.value || "").trim().toLowerCase();
        const filtered = globalMembers.filter(m => String(m.name || "").toLowerCase().includes(keyword));
        listWrapper.innerHTML = `<div style="font-weight:800; font-size:0.9rem; margin-bottom:4px;">회원 명부 (${filtered.length}명)</div><div class="apply-group-scroll">` + filtered.map((m, idx) => {
            const age = calculateAge(m);
            const joinText = (m.join && m.join !== "-") ? ` 가입: ${escapeHtml(m.join)}` : "";
            return `
                <div style="background:#ffffff; padding:10px 12px; border-radius:10px; margin-bottom:8px; border:1.5px solid #cbd5e1; box-shadow:0 1px 3px rgba(15,23,42,0.03);">
                    <div style="display:flex; justify-content:space-between; align-items:center; gap:6px;">
                        <div style="display:flex; align-items:center; gap:6px; font-size:0.98rem;">
                            <span style="color:#64748b; font-weight:800;">${idx + 1}.</span>
                            <strong style="color:#0f172a;">${escapeHtml(m.name)}</strong>
                            ${age !== null ? `<span style="font-size:0.74rem; font-weight:800; color:#1d4ed8; background:#eff6ff; border:1px solid #bfdbfe; padding:1px 6px; border-radius:5px;">만 ${age}세</span>` : ''}
                        </div>
                        <span style="font-weight:800; color:#0284c7; font-size:0.86rem; white-space:nowrap;">👕 ${escapeHtml(m.size || '-')}호</span>
                    </div>
                    <div style="font-size:0.82rem; color:#475569; padding-left:22px; margin-top:4px; line-height:1.45;">
                        <div>생일: ${escapeHtml(m.birth || '-')} 성별: ${escapeHtml(m.gender || '-')}</div>
                        <div>연락처: ${escapeHtml(m.phone || '-')}${joinText}</div>
                    </div>
                </div>
            `;
        }).join('') + `</div>`;
        updateSwipeWrapperHeight();
    }

    function downloadExcel() {
        const currentRace = globalRaces.find(r => r.id === selectedRaceId);
        if (!currentRace) return alert("항목을 선택해주세요.");
        const raceApps = globalApplications[selectedRaceId] || {};
        const list = globalMembers.filter(m => raceApps[m.name]);
        if (list.length === 0) return alert("데이터가 없습니다.");
        let csv = "\uFEFF번호,선택항목,이름,핸드폰번호,성별,옷사이즈,명칭\n";
        list.forEach((m, idx) => csv += `${idx + 1},${raceApps[m.name].replace(/\s*\(.*?원\)/g, "").trim()},${m.name},${m.phone},${m.gender},${m.size},${currentRace.name}\n`);
        const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
        const link = document.createElement("a");
        link.href = URL.createObjectURL(blob);
        link.download = `복사골통합접수_${currentRace.name}.csv`;
        document.body.appendChild(link); link.click(); document.body.removeChild(link);
    }

    function toggleAdminMode() {
        const panel = document.getElementById('admin-panel');
        if (!panel) return;
        if (panel.classList.contains('hidden')) {
            const pwd = prompt("관리자 비밀번호를 입력하세요:");
            if (pwd === adminPassword) { panel.classList.remove('hidden'); renderAdminRaceList(); renderAdminMemberList(); panel.scrollIntoView({ behavior: 'smooth' }); }
            else if (pwd !== null) alert("비밀번호가 틀렸습니다!");
        } else panel.classList.add('hidden');
        updateSwipeWrapperHeight();
    }

    function toggleItemTypeFields(autoSetLinkDefault = false) {
        const itemType = document.getElementById('new-item-type').value;
        document.getElementById('race-course-setting-wrapper').classList.toggle('hidden', itemType !== 'race');
        document.getElementById('event-option-setting-wrapper').classList.toggle('hidden', itemType !== 'event');
        document.getElementById('etc-option-setting-wrapper').classList.toggle('hidden', itemType !== 'etc');
        document.getElementById('etc-extra-lines-wrap').classList.toggle('hidden', itemType !== 'etc');
        document.getElementById('new-race-location').classList.toggle('hidden', itemType === 'etc');
        document.getElementById('new-race-date').classList.toggle('hidden', itemType === 'etc');
        if (autoSetLinkDefault) {
            const linkTypeSelect = document.getElementById('new-race-link-type');
            if (linkTypeSelect) { linkTypeSelect.value = itemType === 'event' ? '행사지 약도' : (itemType === 'etc' ? '참고 링크' : '대회홈페이지'); handleLinkTypeChange(); }
        }
    }

    function handleLinkTypeChange() {
        const linkTypeSelect = document.getElementById('new-race-link-type');
        document.getElementById('new-race-link-custom').classList.toggle('hidden', linkTypeSelect.value !== '직접입력');
    }

    function getSelectedLinkLabel(itemType) {
        const sel = document.getElementById('new-race-link-type').value;
        return sel === '직접입력' ? (document.getElementById('new-race-link-custom').value.trim() || '참고 링크') : sel;
    }

    function renderAdminRaceList() {
        const listDiv = document.getElementById('admin-race-list');
        if (!listDiv) return;
        listDiv.innerHTML = '';
        if (globalRaces.length === 0) { listDiv.innerHTML = "<div style='font-size:0.82rem; color:#94a3b8;'>등록된 항목이 없습니다.</div>"; return; }
        const sortedRaces = [...globalRaces].sort((a, b) => getRaceSortTimestamp(b) - getRaceSortTimestamp(a));
        sortedRaces.forEach(race => {
            const itemType = race.itemType || 'race';
            const typeLabel = itemType === 'etc' ? '[기타]' : (itemType === 'event' ? '[행사]' : '[대회]');
            const isForceClosed = race.status === "강제마감";
            const metaLine = itemType === 'etc' ? `마감: ${escapeHtml(race.deadline || '미정')} / 항목: ${escapeHtml(race.courses)}` : `${escapeHtml(race.date)} / 마감: ${escapeHtml(race.deadline)} / ${escapeHtml(race.courses)}`;
            const row = document.createElement('div');
            row.className = 'race-admin-row';
            row.innerHTML = `<div style="font-size:0.83rem; padding-right:8px;"><strong>${typeLabel} ${escapeHtml(race.name)}</strong> <span style="font-size:0.7rem; color:#38bdf8;">[${escapeHtml(race.status || '자동')}]</span><br><span style="font-size:0.71rem; color:#cbd5e1;">${metaLine}</span></div><div style="display:flex; gap:4px; flex-direction:column; align-items:flex-end; flex-shrink:0;"><div style="display:flex; gap:4px;"><button class="race-edit-btn" data-id="${race.id}" style="background:#2563eb; color:white; border:none; padding:4px 7px; border-radius:4px; cursor:pointer; font-size:0.72rem; font-weight:700;">수정</button><button class="race-del-btn" data-id="${race.id}" style="background:#475569; color:white; border:none; padding:4px 7px; border-radius:4px; cursor:pointer; font-size:0.72rem; font-weight:700;">삭제</button></div><button class="race-force-close-btn" data-id="${race.id}" style="background:${isForceClosed ? '#059669' : '#dc2626'}; color:white; border:none; padding:4px 7px; border-radius:4px; cursor:pointer; font-size:0.72rem; font-weight:700;">${isForceClosed ? '🟢 재개' : '🔴 마감'}</button></div>`;
            listDiv.appendChild(row);
        });
        listDiv.querySelectorAll('.race-edit-btn').forEach(btn => btn.onclick = () => editRace(btn.getAttribute('data-id')));
        listDiv.querySelectorAll('.race-del-btn').forEach(btn => btn.onclick = () => removeRace(btn.getAttribute('data-id')));
        listDiv.querySelectorAll('.race-force-close-btn').forEach(btn => btn.onclick = () => toggleForceCloseRace(btn.getAttribute('data-id')));
    }

    async function toggleForceCloseRace(raceId) {
        const race = globalRaces.find(r => r.id === raceId);
        if (!race) return;
        race.status = race.status === "강제마감" ? "진행중" : "강제마감";
        saveCacheData({ members: globalMembers, races: globalRaces, applications: globalApplications, adminPassword });
        refreshUI();
        const packedLocation = packLocationWithExtra(race.location, race.homepage, race.homepageLabel, packEtcMemo(race.memo, race.etcNotes));
        fetch(`${API_URL}?action=saveRace&raceId=${encodeURIComponent(race.id)}&itemType=${encodeURIComponent(race.itemType || 'race')}&raceName=${encodeURIComponent(race.name)}&location=${encodeURIComponent(packedLocation)}&date=${encodeURIComponent(race.date || '')}&deadline=${encodeURIComponent(race.deadline || '')}&courses=${encodeURIComponent(race.courses || '')}&status=${encodeURIComponent(race.status)}`).catch(() => {});
    }

    function editRace(raceId) {
        const race = globalRaces.find(r => r.id === raceId);
        if (!race) return;
        const itemType = race.itemType || 'race';
        document.getElementById('edit-race-id').value = race.id;
        document.getElementById('new-item-type').value = itemType;
        toggleItemTypeFields(false);
        document.getElementById('new-race-name').value = race.name || '';
        document.getElementById('new-race-location').value = race.location || '';
        document.getElementById('new-race-date').value = race.date || '';
        document.getElementById('new-race-deadline').value = race.deadline || '';
        document.getElementById('new-race-homepage').value = race.homepage || '';
        document.getElementById('new-race-memo').value = race.memo || '';
        document.getElementById('new-race-status').value = race.status || '자동(날짜기준)';

        const notes = race.etcNotes || ['', '', ''];
        ['etc-line-1', 'etc-line-2', 'etc-line-3'].forEach((id, i) => { document.getElementById(id).value = notes[i] || ''; });

        if (itemType === 'etc') {
            const parts = parseCourses(race.courses || '');
            const chks = document.querySelectorAll('.etc-opt-chk');
            const inputs = ['etc-opt-1', 'etc-opt-2', 'etc-opt-3', 'etc-opt-4', 'etc-opt-5', 'etc-opt-6'];
            chks.forEach((chk, i) => {
                chk.checked = i < parts.length;
                const inp = document.getElementById(inputs[i]);
                if (!inp) return;
                inp.disabled = !chk.checked;
                inp.value = parts[i] || '';
            });
        }
        document.getElementById('race-form-title').textContent = "항목 정보 수정";
        document.getElementById('race-save-btn').textContent = "수정 완료하기";
        document.getElementById('race-cancel-btn').style.display = 'block';
        document.getElementById('admin-panel').scrollIntoView({ behavior: 'smooth' });
    }

    function resetRaceForm() {
        document.getElementById('edit-race-id').value = "";
        document.getElementById('new-item-type').value = "race";
        toggleItemTypeFields(true);
        ['new-race-name', 'new-race-location', 'new-race-date', 'new-race-deadline', 'new-race-homepage', 'new-race-memo', 'new-race-link-custom', 'etc-line-1', 'etc-line-2', 'etc-line-3'].forEach(id => {
            document.getElementById(id).value = "";
        });
        ['etc-opt-4', 'etc-opt-5', 'etc-opt-6'].forEach(id => { const el = document.getElementById(id); if (el) { el.value = ''; el.disabled = true; } });
        ['chk-etc-custom-2', 'chk-etc-custom-3', 'chk-etc-custom-4'].forEach(id => { const chk = document.getElementById(id); if (chk) chk.checked = false; });
        document.getElementById('new-race-status').value = "자동(날짜기준)";
        document.getElementById('race-form-title').textContent = "새 항목 등록 (마라톤 대회 / 행사 / 기타)";
        document.getElementById('race-save-btn').textContent = "항목 추가하기";
        document.getElementById('race-cancel-btn').style.display = 'none';
    }

    async function saveRaceAction() {
        const raceId = document.getElementById('edit-race-id').value.trim();
        const itemType = document.getElementById('new-item-type').value;
        const name = document.getElementById('new-race-name').value.trim();
        const location = itemType === 'etc' ? '' : document.getElementById('new-race-location').value.trim();
        const date = itemType === 'etc' ? '' : document.getElementById('new-race-date').value.trim();
        const deadline = document.getElementById('new-race-deadline').value.trim() || "마감일 미정";
        const homepage = document.getElementById('new-race-homepage').value.trim();
        const homepageLabel = homepage ? getSelectedLinkLabel(itemType) : "";
        const memo = document.getElementById('new-race-memo').value.trim();
        const status = document.getElementById('new-race-status').value;
        const etcNotes = itemType === 'etc'
            ? ['etc-line-1', 'etc-line-2', 'etc-line-3'].map(id => document.getElementById(id).value)
            : ['', '', ''];

        if (!name) return alert("명칭은 필수 입력입니다.");
        if (itemType !== 'etc' && !date) return alert("대회/행사의 일자는 필수 입력입니다.");

        let selectedCourses = [];
        if (itemType === 'etc') {
            const chks = document.querySelectorAll('.etc-opt-chk');
            const ids = ['etc-opt-1', 'etc-opt-2', 'etc-opt-3', 'etc-opt-4', 'etc-opt-5', 'etc-opt-6'];
            chks.forEach((chk, i) => {
                if (chk.checked) { const v = document.getElementById(ids[i]).value.trim(); if (v) selectedCourses.push(v); }
            });
            if (selectedCourses.length === 0) selectedCourses = ['찬성', '반대'];
        } else if (itemType === 'event') {
            const chks = document.querySelectorAll('.event-opt-chk');
            chks.forEach((chk, idx) => {
                if (!chk.checked) return;
                const optName = idx === 0 ? document.getElementById('event-opt-1').value.trim() : idx === 1 ? document.getElementById('event-opt-2').value.trim() : idx === 2 ? document.getElementById('ev-custom-1-name').value.trim() : document.getElementById('ev-custom-2-name').value.trim();
                const optPrice = idx === 0 ? document.getElementById('price-ev-1').value.trim() : idx === 1 ? document.getElementById('price-ev-2').value.trim() : idx === 2 ? document.getElementById('price-ev-custom-1').value.trim() : document.getElementById('price-ev-custom-2').value.trim();
                if (optName) selectedCourses.push(`${optName}(${optPrice || '0'}원)`);
            });
        } else {
            const chks = document.querySelectorAll('.race-course-chk');
            chks.forEach((chk, idx) => {
                if (!chk.checked) return;
                const cName = idx === 0 ? '5km' : idx === 1 ? '10km' : idx === 2 ? '하프' : idx === 3 ? '풀코스' : idx === 4 ? document.getElementById('custom-course-1-name').value.trim() : document.getElementById('custom-course-2-name').value.trim();
                const cPrice = idx === 0 ? document.getElementById('price-5km').value.trim() : idx === 1 ? document.getElementById('price-10km').value.trim() : idx === 2 ? document.getElementById('price-half').value.trim() : idx === 3 ? document.getElementById('price-full').value.trim() : idx === 4 ? document.getElementById('price-custom-1').value.trim() : document.getElementById('price-custom-2').value.trim();
                if (cName) selectedCourses.push(`${cName}(${cPrice || '50,000'}원)`);
            });
        }

        if (selectedCourses.length === 0) return alert("최소 하나 이상의 항목을 선택해주세요.");
        const coursesStr = selectedCourses.join(', ');

        if (!raceId) {
            const tempId = "race_" + Date.now();
            globalRaces.push({ id: tempId, itemType, name, location, date, deadline, homepage, homepageLabel, memo, etcNotes, courses: coursesStr, status });
            selectedRaceId = tempId;
        } else {
            const target = globalRaces.find(r => r.id === raceId);
            if (target) Object.assign(target, { itemType, name, location, date, deadline, homepage, homepageLabel, memo, etcNotes, courses: coursesStr, status });
        }

        saveCacheData({ members: globalMembers, races: globalRaces, applications: globalApplications, adminPassword });
        refreshUI();
        resetRaceForm();
        alert(raceId ? "수정되었습니다." : `[${name}] 항목이 등록되었습니다.`);

        const packedMemo = packEtcMemo(memo, etcNotes);
        const packedLocation = packLocationWithExtra(location, homepage, homepageLabel, packedMemo);
        fetch(`${API_URL}?action=saveRace&raceId=${encodeURIComponent(raceId || '')}&itemType=${encodeURIComponent(itemType)}&raceName=${encodeURIComponent(name)}&location=${encodeURIComponent(packedLocation)}&date=${encodeURIComponent(date)}&deadline=${encodeURIComponent(deadline)}&courses=${encodeURIComponent(coursesStr)}&status=${encodeURIComponent(status)}`).catch(() => {});
    }

    async function removeRace(raceId) {
        if (!confirm("정말 삭제하시겠습니까?")) return;
        globalRaces = globalRaces.filter(r => r.id !== raceId);
        selectedRaceId = pickDefaultNearestRaceId(globalRaces);
        saveCacheData({ members: globalMembers, races: globalRaces, applications: globalApplications, adminPassword });
        refreshUI();
        fetch(`${API_URL}?action=deleteRace&raceId=${encodeURIComponent(raceId)}`).catch(() => {});
    }

    async function addNewMemberByAdmin() {
        const name = document.getElementById('admin-add-name').value.trim();
        if (!name) return alert("이름은 필수입니다.");
        const phone = document.getElementById('admin-add-phone').value.trim() || "-";
        const birth = document.getElementById('admin-add-birth').value.trim() || "-";
        const gender = document.getElementById('admin-add-gender').value;
        const join = document.getElementById('admin-add-join').value.trim() || "-";
        const size = document.getElementById('admin-add-size').value;
        globalMembers.push({ name, phone, birth, gender, join, size });
        saveCacheData({ members: globalMembers, races: globalRaces, applications: globalApplications, adminPassword });
        refreshUI();
        ['admin-add-name', 'admin-add-phone', 'admin-add-birth', 'admin-add-join'].forEach(id => document.getElementById(id).value = '');
        fetch(`${API_URL}?action=saveMember&oldName=${encodeURIComponent(name)}&name=${encodeURIComponent(name)}&phone=${encodeURIComponent(phone)}&birth=${encodeURIComponent(birth)}&gender=${encodeURIComponent(gender)}&join=${encodeURIComponent(join)}&size=${encodeURIComponent(size)}`).catch(() => {});
    }

    function renderAdminMemberList() {
        const listDiv = document.getElementById('admin-member-list');
        if (!listDiv) return;
        listDiv.innerHTML = globalMembers.map(m => `<div class="member-admin-row"><div style="font-size:0.82rem;"><strong>${escapeHtml(m.name)}</strong> (${escapeHtml(m.gender)}, ${escapeHtml(m.birth)}, 👕${escapeHtml(m.size)})</div><div style="display:flex; gap:4px;"><button class="member-edit-btn" data-name="${escapeHtml(m.name)}" style="background:#2563eb; color:white; border:none; padding:4px 8px; border-radius:4px; font-size:0.72rem;">수정</button><button class="member-del-btn" data-name="${escapeHtml(m.name)}" style="background:#dc2626; color:white; border:none; padding:4px 8px; border-radius:4px; font-size:0.72rem;">삭제</button></div></div>`).join('');
        listDiv.querySelectorAll('.member-edit-btn').forEach(btn => btn.onclick = () => editMember(btn.getAttribute('data-name')));
        listDiv.querySelectorAll('.member-del-btn').forEach(btn => btn.onclick = () => removeMember(btn.getAttribute('data-name')));
    }

    async function editMember(oldName) {
        const m = globalMembers.find(item => item.name === oldName);
        if (!m) return;
        const newName = prompt("이름 수정:", m.name); if (newName === null) return;
        const newBirth = prompt("생년월일 수정:", m.birth); if (newBirth === null) return;
        const newPhone = prompt("핸드폰 번호 수정:", m.phone); if (newPhone === null) return;
        const newGender = prompt("성별 수정 (남/여):", m.gender); if (newGender === null) return;
        const newSize = prompt("옷 사이즈 수정:", m.size); if (newSize === null) return;
        Object.assign(m, { name: newName.trim() || m.name, birth: newBirth.trim() || m.birth, phone: newPhone.trim() || m.phone, gender: newGender.trim() || m.gender, size: newSize.trim() || m.size });
        saveCacheData({ members: globalMembers, races: globalRaces, applications: globalApplications, adminPassword });
        refreshUI();
    }

    async function removeMember(name) {
        if (!confirm(`[${name}] 회원을 삭제하시겠습니까?`)) return;
        globalMembers = globalMembers.filter(m => m.name !== name);
        saveCacheData({ members: globalMembers, races: globalRaces, applications: globalApplications, adminPassword });
        refreshUI();
    }

    async function changePassword() {
        const input = document.getElementById('new-admin-password');
        const newPwd = (input?.value || "").trim();
        if (!newPwd) return alert("새 비밀번호를 입력해주세요.");
        adminPassword = newPwd;
        saveCacheData({ members: globalMembers, races: globalRaces, applications: globalApplications, adminPassword });
        input.value = '';
        alert("비밀번호가 변경되었습니다.");
    }

    function initEventBindings() {
        document.getElementById('tab-status-btn').onclick = () => switchTab(0);
        document.getElementById('tab-apply-btn').onclick = () => switchTab(1);
        document.getElementById('tab-members-btn').onclick = () => switchTab(2);
        document.getElementById('excel-down-action-btn').onclick = downloadExcel;
        document.getElementById('race-save-btn').onclick = saveRaceAction;
        document.getElementById('race-cancel-btn').onclick = resetRaceForm;
        document.getElementById('member-add-btn').onclick = addNewMemberByAdmin;
        document.getElementById('pwd-change-btn').onclick = changePassword;
        document.getElementById('admin-open-btn').onclick = toggleAdminMode;
        document.getElementById('admin-close-btn').onclick = toggleAdminMode;

        document.getElementById('chk-custom-1').onchange = () => { const c = document.getElementById('chk-custom-1').checked; document.getElementById('custom-course-1-name').disabled = !c; document.getElementById('price-custom-1').disabled = !c; };
        document.getElementById('chk-custom-2').onchange = () => { const c = document.getElementById('chk-custom-2').checked; document.getElementById('custom-course-2-name').disabled = !c; document.getElementById('price-custom-2').disabled = !c; };
        document.getElementById('chk-ev-custom-1').onchange = () => { const c = document.getElementById('chk-ev-custom-1').checked; document.getElementById('ev-custom-1-name').disabled = !c; document.getElementById('price-ev-custom-1').disabled = !c; };
        document.getElementById('chk-ev-custom-2').onchange = () => { const c = document.getElementById('chk-ev-custom-2').checked; document.getElementById('ev-custom-2-name').disabled = !c; document.getElementById('price-ev-custom-2').disabled = !c; };
        [['chk-etc-custom-1', 'etc-opt-3'], ['chk-etc-custom-2', 'etc-opt-4'], ['chk-etc-custom-3', 'etc-opt-5'], ['chk-etc-custom-4', 'etc-opt-6']].forEach(([chkId, inputId]) => {
            const chk = document.getElementById(chkId);
            const inp = document.getElementById(inputId);
            if (chk && inp) chk.onchange = () => { inp.disabled = !chk.checked; if (chk.checked) inp.focus(); };
        });

        initSwipeGesture();
    }

    function initApp() {
        initEventBindings();
        const cached = loadCacheData();
        if (cached) { applyDataPayload(cached, true); refreshUI(); fetchServerData(true, true); }
        else fetchServerData(false, true);
    }

    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initApp);
    else initApp();
</script>

</body>
</html>
