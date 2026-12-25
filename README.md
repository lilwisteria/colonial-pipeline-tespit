# Geri Dön ve Durdur: Colonial Pipeline

SSH `auth.log` kayıtlarında ele geçirilmiş hesap kullanımını arayan tespit aracı. Yalnızca izole lab içindir.

## Demo

<div align="center">

https://github.com/user-attachments/assets/https://github.com/user-attachments/assets/1a230449-41df-4737-b2b4-043f0234ffae

</div>

## Demo Akışı

<!DOCTYPE html>
<html lang="tr" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>SSH Anomali Tespiti — İnteraktif Mimari & Demo</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            sans: ['Inter', 'sans-serif'],
            mono: ['JetBrains Mono', 'monospace'],
          },
          colors: {
            soc: {
              bg: '#0b0f19',
              card: '#111827',
              border: '#1f2937',
              cyan: '#06b6d4',
              amber: '#f59e0b',
              crimson: '#ef4444',
              emerald: '#10b981',
            }
          }
        }
      }
    }
  </script>
  <style>
    body {
      background-color: #0b0f19;
      background-image: 
        radial-gradient(circle at 15% 15%, rgba(6, 182, 212, 0.08), transparent 35%),
        radial-gradient(circle at 85% 20%, rgba(239, 68, 68, 0.06), transparent 35%),
        linear-gradient(rgba(255, 255, 255, 0.02) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 255, 255, 0.02) 1px, transparent 1px);
      background-size: 100% 100%, 100% 100%, 32px 32px, 32px 32px;
    }

    /* Animated dashed connection paths */
    .flow-line {
      stroke-dasharray: 8 8;
      animation: dashFlow 1.4s linear infinite;
      transition: stroke 0.3s ease, opacity 0.3s ease;
    }
    .flow-line-fast {
      stroke-dasharray: 6 6;
      animation: dashFlow 0.6s linear infinite;
    }
    @keyframes dashFlow {
      from { stroke-dashoffset: 32; }
      to { stroke-dashoffset: 0; }
    }

    /* Active node glow effects */
    .node-card {
      transition: all 0.35s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .node-active-amber {
      border-color: #f59e0b !important;
      box-shadow: 0 0 24px rgba(245, 158, 11, 0.35), inset 0 0 12px rgba(245, 158, 11, 0.12);
    }
    .node-active-red {
      border-color: #ef4444 !important;
      box-shadow: 0 0 28px rgba(239, 68, 68, 0.45), inset 0 0 14px rgba(239, 68, 68, 0.15);
    }
    .node-active-cyan {
      border-color: #06b6d4 !important;
      box-shadow: 0 0 24px rgba(6, 182, 212, 0.35), inset 0 0 12px rgba(6, 182, 212, 0.12);
    }
    .node-active-emerald {
      border-color: #10b981 !important;
      box-shadow: 0 0 24px rgba(16, 185, 129, 0.35), inset 0 0 12px rgba(16, 185, 129, 0.12);
    }

    /* Subtle log append animation */
    @keyframes slideInLog {
      from { opacity: 0; transform: translateX(-8px); }
      to { opacity: 1; transform: translateX(0); }
    }
    .log-entry {
      animation: slideInLog 0.28s ease-out forwards;
    }

    /* Custom scrollbar for terminal & JSON panels */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #0b0f19; }
    ::-webkit-scrollbar-thumb { background: #374151; border-radius: 999px; }
    ::-webkit-scrollbar-thumb:hover { background: #4b5563; }

    /* Pulsing alert badges */
    @keyframes pulseGlowAmber {
      0%, 100% { box-shadow: 0 0 0 0 rgba(245, 158, 11, 0.5); }
      50% { box-shadow: 0 0 16px 4px rgba(245, 158, 11, 0.25); }
    }
    @keyframes pulseGlowRed {
      0%, 100% { box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.6); }
      50% { box-shadow: 0 0 18px 5px rgba(239, 68, 68, 0.3); }
    }
    .badge-amber-pulse { animation: pulseGlowAmber 1.6s infinite; }
    .badge-red-pulse { animation: pulseGlowRed 1.2s infinite; }
  </style>
</head>
<body class="text-slate-100 font-sans min-h-screen flex flex-col selection:bg-cyan-500/30 selection:text-cyan-200">

  <!-- Üst Kontrol Paneli (Header) -->
  <header class="border-b border-slate-800/80 bg-slate-950/70 backdrop-blur-md sticky top-0 z-30">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 py-4 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
      <div class="flex items-center gap-3">
        <div class="w-10 h-10 rounded-xl bg-cyan-500/10 border border-cyan-500/30 flex items-center justify-center shrink-0">
          <svg class="w-5 h-5 text-cyan-400" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M9 12.75L11.25 15 15 9.75m-3-7.036A11.959 11.959 0 013.598 6 11.99 11.99 0 003 9.749c0 5.592 3.824 10.29 9 11.623 5.176-1.332 9-6.03 9-11.622 0-1.31-.21-2.571-.598-3.751h-.152c-3.196 0-6.1-1.248-8.25-3.285z" />
          </svg>
        </div>
        <div>
          <h1 class="text-lg sm:text-xl font-bold tracking-tight text-white flex items-center gap-2">
            SSH Anomali Tespiti — İnteraktif Mimari &amp; Demo
            <span class="hidden sm:inline-flex items-center px-2 py-0.5 rounded-full text-[11px] font-mono bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
              <span class="w-1.5 h-1.5 rounded-full bg-emerald-400 mr-1.5 animate-pulse"></span>SOC CANLI
            </span>
          </h1>
          <p class="text-xs text-slate-400 mt-0.5">Gerçek zamanlı SSH kaba kuvvet saldırısı simülasyonu, <code class="text-cyan-300 font-mono">auth.log</code> analizi ve JSON alarm üretimi</p>
        </div>
      </div>

      <!-- Kontroller -->
      <div class="flex flex-wrap items-center gap-2">
        <button id="btnPlay" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-semibold bg-emerald-500 hover:bg-emerald-400 text-slate-950 transition shadow-lg shadow-emerald-500/20 cursor-pointer">
          <svg class="w-3.5 h-3.5" fill="currentColor" viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
          Demoyu Başlat
        </button>
        <button id="btnPause" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" fill="currentColor" viewBox="0 0 24 24"><path d="M6 19h4V5H6v14zm8-14v14h4V5h-4z"/></svg>
          Duraklat
        </button>
        <button id="btnReset" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-semibold bg-slate-900 hover:bg-slate-800 text-slate-300 border border-slate-700/80 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/></svg>
          Sıfırla
        </button>
      </div>
    </div>

    <!-- Adım Seçici (Pills) -->
    <div class="max-w-7xl mx-auto px-4 sm:px-6 pb-3 flex flex-wrap items-center justify-between gap-3">
      <div class="flex flex-wrap items-center gap-2" id="stepPills">
        <button data-step="1" class="step-pill px-3 py-1.5 rounded-full text-xs font-medium border border-slate-700 bg-slate-900/80 text-slate-300 hover:border-amber-500/50 transition cursor-pointer">
          <span class="font-mono text-amber-400 mr-1">Adım 1</span> 5 Yanlış Parola
        </button>
        <button data-step="2" class="step-pill px-3 py-1.5 rounded-full text-xs font-medium border border-slate-700 bg-slate-900/80 text-slate-300 hover:border-red-500/50 transition cursor-pointer">
          <span class="font-mono text-red-400 mr-1">Adım 2</span> Doğru Parolayla Giriş
        </button>
        <button data-step="3" class="step-pill px-3 py-1.5 rounded-full text-xs font-medium border border-slate-700 bg-slate-900/80 text-slate-300 hover:border-cyan-500/50 transition cursor-pointer">
          <span class="font-mono text-cyan-400 mr-1">Adım 3</span> detector.py Analizi
        </button>
        <button data-step="4" class="step-pill px-3 py-1.5 rounded-full text-xs font-medium border border-slate-700 bg-slate-900/80 text-slate-300 hover:border-emerald-500/50 transition cursor-pointer">
          <span class="font-mono text-emerald-400 mr-1">Adım 4</span> Testler (5/5)
        </button>
      </div>

      <!-- Canlı Durum Rozeti -->
      <div id="activeAlertBanner" class="flex items-center gap-2 text-xs font-mono">
        <span class="px-2.5 py-1 rounded-full bg-slate-800/80 border border-slate-700 text-slate-400">
          Durum: <span class="text-slate-200">Bekleniyor</span>
        </span>
      </div>
    </div>
  </header>

  <!-- Ana İçerik -->
  <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 py-6 flex flex-col gap-6">

    <!-- İnteraktif Mimari Şeması (Animated SVG Flow) -->
    <section class="bg-slate-900/60 border border-slate-800/90 rounded-2xl p-4 sm:p-6 shadow-2xl relative overflow-hidden">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-4">
        <h2 class="text-sm font-semibold text-slate-200 flex items-center gap-2">
          <span class="w-2 h-2 rounded-full bg-cyan-400"></span>
          Canlı Veri Akışı &amp; Tespit Mimarisi
        </h2>
        <p id="scenarioCaption" class="text-xs font-mono text-slate-400">
          Demoyu başlatmak için "Demoyu Başlat" butonuna veya bir adıma tıklayın.
        </p>
      </div>

      <!-- Responsive SVG Container -->
      <div class="w-full overflow-x-auto pb-2">
        <div class="min-w-[820px] relative">
          <svg id="archSvg" viewBox="0 0 920 260" class="w-full h-auto block">
            <defs>
              <!-- Glow Filters -->
              <filter id="glowAmber" x="-50%" y="-50%" width="200%" height="200%">
                <feGaussianBlur stdDeviation="3.5" result="blur"/>
                <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
              </filter>
              <filter id="glowRed" x="-50%" y="-50%" width="200%" height="200%">
                <feGaussianBlur stdDeviation="4" result="blur"/>
                <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
              </filter>
              <filter id="glowCyan" x="-50%" y="-50%" width="200%" height="200%">
                <feGaussianBlur stdDeviation="3.5" result="blur"/>
                <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
              </filter>
              <filter id="glowEmerald" x="-50%" y="-50%" width="200%" height="200%">
                <feGaussianBlur stdDeviation="3.5" result="blur"/>
                <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
              </filter>

              <!-- Arrow markers -->
              <marker id="arrowSlate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
              </marker>
              <marker id="arrowAmber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                <path d="M 0 1 L 10 5 L 0 9 z" fill="#f59e0b"/>
              </marker>
              <marker id="arrowRed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                <path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/>
              </marker>
              <marker id="arrowCyan" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                <path d="M 0 1 L 10 5 L 0 9 z" fill="#06b6d4"/>
              </marker>
              <marker id="arrowEmerald" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                <path d="M 0 1 L 10 5 L 0 9 z" fill="#10b981"/>
              </marker>
            </defs>

            <!-- Connection Paths -->
            <!-- 1. attacker -> target -->
            <path id="pathAttackerTarget" d="M 160 85 L 235 85" fill="none" stroke="#334155" stroke-width="2.5" class="flow-line" marker-end="url(#arrowSlate)"/>
            <text x="197" y="73" text-anchor="middle" fill="#64748b" font-family="JetBrains Mono, monospace" font-size="10" font-weight="600">SSH</text>

            <!-- 2. target -> auth.log -->
            <path id="pathTargetLog" d="M 375 85 L 445 85" fill="none" stroke="#334155" stroke-width="2.5" class="flow-line" marker-end="url(#arrowSlate)"/>
            <text x="410" y="73" text-anchor="middle" fill="#64748b" font-family="JetBrains Mono, monospace" font-size="10" font-weight="600">rsyslog</text>

            <!-- 3a. auth.log -> detector.py -->
            <path id="pathLogDetector" d="M 580 85 C 615 85, 615 110, 640 110" fill="none" stroke="#334155" stroke-width="2.5" class="flow-line" marker-end="url(#arrowSlate)"/>

            <!-- 3b. baseline.json -> detector.py -->
            <path id="pathBaselineDetector" d="M 580 200 C 615 200, 615 140, 640 140" fill="none" stroke="#334155" stroke-width="2.5" class="flow-line" marker-end="url(#arrowSlate)"/>

            <!-- 4. detector.py -> JSON Alarm -->
            <path id="pathDetectorAlarm" d="M 760 125 L 800 125" fill="none" stroke="#334155" stroke-width="2.5" class="flow-line" marker-end="url(#arrowSlate)"/>

            <!-- Dynamic Packet Layer (populated by JS) -->
            <g id="packetLayer"></g>

            <!-- Node: attacker -->
            <g transform="translate(20, 45)">
              <foreignObject width="140" height="80">
                <div xmlns="http://www.w3.org/1999/xhtml" id="node-attacker" class="node-card h-full rounded-xl bg-slate-950/90 border border-slate-700/80 p-3 flex flex-col justify-center items-center text-center">
                  <div class="text-[11px] font-mono text-rose-400 font-semibold uppercase tracking-wider mb-1">attacker</div>
                  <div class="text-xs font-mono text-slate-200 bg-slate-800/80 px-2 py-0.5 rounded border border-slate-700">172.30.0.50</div>
                  <div class="text-[10px] text-slate-400 mt-1">SSH İstemci</div>
                </div>
              </foreignObject>
            </g>

            <!-- Node: target -->
            <g transform="translate(235, 45)">
              <foreignObject width="140" height="80">
                <div xmlns="http://www.w3.org/1999/xhtml" id="node-target" class="node-card h-full rounded-xl bg-slate-950/90 border border-slate-700/80 p-3 flex flex-col justify-center items-center text-center">
                  <div class="text-[11px] font-mono text-cyan-400 font-semibold uppercase tracking-wider mb-1">target</div>
                  <div class="text-xs font-mono text-slate-200 bg-slate-800/80 px-2 py-0.5 rounded border border-slate-700">172.30.0.10</div>
                  <div class="text-[10px] text-slate-400 mt-1">SSH Sunucu</div>
                </div>
              </foreignObject>
            </g>

            <!-- Node: auth.log -->
            <g transform="translate(445, 45)">
              <foreignObject width="135" height="80">
                <div xmlns="http://www.w3.org/1999/xhtml" id="node-authlog" class="node-card h-full rounded-xl bg-slate-950/90 border border-slate-700/80 p-3 flex flex-col justify-center items-center text-center">
                  <div class="text-xs font-mono text-amber-300 font-semibold">auth.log</div>
                  <div class="text-[10px] text-slate-400 mt-1">Ham Kimlik Doğrulama</div>
                  <div class="text-[10px] font-mono text-slate-500 mt-0.5">/var/log/auth.log</div>
                </div>
              </foreignObject>
            </g>

            <!-- Node: baseline.json -->
            <g transform="translate(445, 160)">
              <foreignObject width="135" height="80">
                <div xmlns="http://www.w3.org/1999/xhtml" id="node-baseline" class="node-card h-full rounded-xl bg-slate-950/90 border border-slate-700/80 p-3 flex flex-col justify-center items-center text-center">
                  <div class="text-xs font-mono text-indigo-300 font-semibold">baseline.json</div>
                  <div class="text-[10px] text-slate-400 mt-1">Olağan Erişim Profili</div>
                  <div class="text-[10px] font-mono text-slate-500 mt-0.5">eski.vpn kuralı</div>
                </div>
              </foreignObject>
            </g>

            <!-- Node: detector.py -->
            <g transform="translate(640, 85)">
              <foreignObject width="120" height="80">
                <div xmlns="http://www.w3.org/1999/xhtml" id="node-detector" class="node-card h-full rounded-xl bg-slate-950/90 border border-slate-700/80 p-3 flex flex-col justify-center items-center text-center">
                  <div class="text-xs font-mono text-cyan-300 font-semibold">detector.py</div>
                  <div class="text-[10px] text-slate-400 mt-1">Anomali Motoru</div>
                  <div class="text-[10px] font-mono text-emerald-400 mt-0.5">Python 3</div>
                </div>
              </foreignObject>
            </g>

            <!-- Node: JSON Alarm -->
            <g transform="translate(800, 85)">
              <foreignObject width="105" height="80">
                <div xmlns="http://www.w3.org/1999/xhtml" id="node-alarm" class="node-card h-full rounded-xl bg-slate-950/90 border border-slate-700/80 p-2.5 flex flex-col justify-center items-center text-center">
                  <div class="text-xs font-mono text-emerald-300 font-semibold">JSON Alarm</div>
                  <div id="alarmNodeStatus" class="text-[10px] text-slate-400 mt-1">Bekleniyor</div>
                </div>
              </foreignObject>
            </g>
          </svg>
        </div>
      </div>

      <!-- Adım İlerleme Çubuğu -->
      <div class="mt-4 pt-3 border-t border-slate-800/70 flex flex-wrap items-center justify-between gap-2 text-xs text-slate-400">
        <div class="flex items-center gap-4 font-mono">
          <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-amber-500"></span>brute_force_attempt</span>
          <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-red-500"></span>success_after_failures</span>
          <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-cyan-400"></span>analiz akışı</span>
          <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-emerald-400"></span>test geçti</span>
        </div>
        <div class="font-mono text-[11px] text-slate-500">
          Otomatik akış süresi: ~3.5 sn / adım
        </div>
      </div>
    </section>

    <!-- Alt 3'lü Split Panel -->
    <section class="grid grid-cols-1 lg:grid-cols-3 gap-5 flex-1">

      <!-- Sol Panel: Canlı Terminal / auth.log -->
      <div class="bg-slate-900/70 border border-slate-800/90 rounded-2xl flex flex-col overflow-hidden shadow-xl">
        <div class="px-4 py-3 bg-slate-950/60 border-b border-slate-800 flex items-center justify-between">
          <div class="flex items-center gap-2">
            <span class="w-2.5 h-2.5 rounded-full bg-red-500/80"></span>
            <span class="w-2.5 h-2.5 rounded-full bg-amber-500/80"></span>
            <span class="w-2.5 h-2.5 rounded-full bg-emerald-500/80"></span>
            <h3 class="text-xs font-mono font-semibold text-slate-200 ml-1">Canlı Terminal / auth.log</h3>
          </div>
          <span id="logCounter" class="text-[11px] font-mono text-slate-400">0 satır</span>
        </div>
        <div id="authLogBody" class="p-4 font-mono text-[11px] leading-relaxed text-slate-300 space-y-1.5 h-72 overflow-y-auto bg-[#070a12]">
          <div class="text-slate-500 italic"># rsyslog akışı dinleniyor (/var/log/auth.log)...</div>
        </div>
      </div>

      <!-- Orta Panel: detector.py & JSON Alarm Çıktısı -->
      <div class="bg-slate-900/70 border border-slate-800/90 rounded-2xl flex flex-col overflow-hidden shadow-xl">
        <div class="px-4 py-3 bg-slate-950/60 border-b border-slate-800 flex items-center justify-between">
          <div class="flex items-center gap-2">
            <svg class="w-4 h-4 text-cyan-400" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M17.25 6.75L22.5 12l-5.25 5.25m-10.5 0L1.5 12l5.25-5.25m7.5-3l-4.5 16.5" />
            </svg>
            <h3 class="text-xs font-mono font-semibold text-slate-200">detector.py &amp; JSON Alarm</h3>
          </div>
          <span id="jsonStatus" class="text-[11px] font-mono text-slate-400">Hazır</span>
        </div>
        <div class="p-4 font-mono text-[11px] leading-relaxed h-72 overflow-y-auto bg-[#070a12]">
          <pre id="jsonOutput" class="whitespace-pre-wrap text-slate-500">{
  "status": "idle",
  "message": "detector.py analizi bekleniyor..."
}</pre>
        </div>
      </div>

      <!-- Sağ Panel: Test Sonuçları (5/5) -->
      <div class="bg-slate-900/70 border border-slate-800/90 rounded-2xl flex flex-col overflow-hidden shadow-xl">
        <div class="px-4 py-3 bg-slate-950/60 border-b border-slate-800 flex items-center justify-between">
          <div class="flex items-center gap-2">
            <svg class="w-4 h-4 text-emerald-400" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M9 12.75L11.25 15 15 9.75M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            <h3 class="text-xs font-mono font-semibold text-slate-200">Test Sonuçları</h3>
          </div>
          <span id="testScore" class="px-2 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-400 border border-slate-700">0/5</span>
        </div>
        <div id="testList" class="p-4 space-y-2.5 h-72 overflow-y-auto bg-[#070a12]">
          <!-- Test öğeleri JS ile doldurulacak -->
        </div>
      </div>

    </section>
  </main>

  <script>
    // --- Durum & Sabitler ---
    let currentStep = 0;
    let isPlaying = false;
    let autoPlayTimer = null;
    let stepTimers = [];

    const testsData = [
      { id: 1, name: 'test_brute_force_threshold', desc: '5 yanlış parola sonrası brute_force_attempt tetiklenir' },
      { id: 2, name: 'test_success_after_failures', desc: 'Başarısız deneme sonrası girişte yüksek alarm üretilir' },
      { id: 3, name: 'test_baseline_profile_mismatch', desc: '172.30.0.50 eski.vpn profili dışında işaretlenir' },
      { id: 4, name: 'test_json_alarm_schema', desc: 'Çıktı JSON şeması ve zorunlu alanlar doğrulanır' },
      { id: 5, name: 'test_sliding_window_dedup', desc: 'Tekrarlayan IP olayları zaman penceresinde tekilleştirilir' }
    ];

    const authLogsStep1 = [
      'Dec 25 10:04:11 target sshd[2411]: Failed password for eski.vpn from 172.30.0.50 port 51204 ssh2',
      'Dec 25 10:04:13 target sshd[2411]: Failed password for eski.vpn from 172.30.0.50 port 51206 ssh2',
      'Dec 25 10:04:15 target sshd[2411]: Failed password for eski.vpn from 172.30.0.50 port 51209 ssh2',
      'Dec 25 10:04:17 target sshd[2411]: Failed password for eski.vpn from 172.30.0.50 port 51212 ssh2',
      'Dec 25 10:04:19 target sshd[2411]: Failed password for eski.vpn from 172.30.0.50 port 51215 ssh2'
    ];
    const authLogStep2 = 'Dec 25 10:04:24 target sshd[2418]: Accepted password for eski.vpn from 172.30.0.50 port 51221 ssh2';

    // DOM Elemanları
    const btnPlay = document.getElementById('btnPlay');
    const btnPause = document.getElementById('btnPause');
    const btnReset = document.getElementById('btnReset');
    const stepPills = document.querySelectorAll('.step-pill');
    const scenarioCaption = document.getElementById('scenarioCaption');
    const activeAlertBanner = document.getElementById('activeAlertBanner');
    const authLogBody = document.getElementById('authLogBody');
    const logCounter = document.getElementById('logCounter');
    const jsonOutput = document.getElementById('jsonOutput');
    const jsonStatus = document.getElementById('jsonStatus');
    const testList = document.getElementById('testList');
    const testScore = document.getElementById('testScore');
    const packetLayer = document.getElementById('packetLayer');
    const alarmNodeStatus = document.getElementById('alarmNodeStatus');

    // Yardımcı: Zamanlayıcıları temizle
    function clearAllTimers() {
      clearTimeout(autoPlayTimer);
      stepTimers.forEach(t => clearTimeout(t));
      stepTimers = [];
    }

    // Yardımcı: Test listesini ilk haline getir
    function renderInitialTests() {
      testList.innerHTML = testsData.map(t => `
        <div id="test-row-${t.id}" class="p-2.5 rounded-xl border border-slate-800 bg-slate-900/50 flex items-start gap-2.5 transition-all duration-300">
          <div id="test-icon-${t.id}" class="w-5 h-5 rounded-full bg-slate-800 border border-slate-700 flex items-center justify-center shrink-0 mt-0.5 text-[10px] text-slate-500">
            ○
          </div>
          <div class="min-w-0">
            <div class="text-[11px] font-mono font-semibold text-slate-300 truncate">${t.name}</div>
            <div class="text-[10px] text-slate-500 mt-0.5">${t.desc}</div>
          </div>
        </div>
      `).join('');
      testScore.textContent = '0/5';
      testScore.className = 'px-2 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-400 border border-slate-700';
    }

    // Yardımcı: Node glow sıfırla
    function resetNodesAndPaths() {
      ['attacker', 'target', 'authlog', 'baseline', 'detector', 'alarm'].forEach(id => {
        const el = document.getElementById(`node-${id}`);
        el.classList.remove('node-active-amber', 'node-active-red', 'node-active-cyan', 'node-active-emerald');
      });
      ['pathAttackerTarget', 'pathTargetLog', 'pathLogDetector', 'pathBaselineDetector', 'pathDetectorAlarm'].forEach(id => {
        const p = document.getElementById(id);
        p.setAttribute('stroke', '#334155');
        p.setAttribute('marker-end', 'url(#arrowSlate)');
        p.classList.remove('flow-line-fast');
      });
      packetLayer.innerHTML = '';
    }

    // Yardımcı: SVG üzerinde hareketli paket oluştur
    function spawnPacket(pathId, colorHex, filterId, durationMs, delayMs = 0) {
      const pathEl = document.getElementById(pathId);
      if (!pathEl) return;
      const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
      circle.setAttribute('r', '5');
      circle.setAttribute('fill', colorHex);
      circle.setAttribute('filter', `url(#${filterId})`);

      const anim = document.createElementNS('http://www.w3.org/2000/svg', 'animateMotion');
      anim.setAttribute('dur', `${durationMs}ms`);
      anim.setAttribute('begin', `${delayMs}ms`);
      anim.setAttribute('repeatCount', 'indefinite');

      const mpath = document.createElementNS('http://www.w3.org/2000/svg', 'mpath');
      mpath.setAttributeNS('http://www.w3.org/1999/xlink', 'href', `#${pathId}`);
      anim.appendChild(mpath);
      circle.appendChild(anim);
      packetLayer.appendChild(circle);
    }

    // Yardımcı: auth.log satırı ekle
    function appendLog(text, type = 'normal') {
      const div = document.createElement('div');
      let colorClass = 'text-slate-300';
      if (type === 'amber') colorClass = 'text-amber-300 bg-amber-500/10 border-l-2 border-amber-500 pl-2 py-0.5 rounded-r';
      if (type === 'red') colorClass = 'text-red-300 bg-red-500/15 border-l-2 border-red-500 pl-2 py-0.5 rounded-r font-semibold';
      div.className = `log-entry ${colorClass}`;
      div.textContent = text;
      authLogBody.appendChild(div);
      authLogBody.scrollTop = authLogBody.scrollHeight;
      const count = authLogBody.querySelectorAll('.log-entry').length;
      logCounter.textContent = `${count} satır`;
    }

    // Yardımcı: Aktif pill vurgula
    function highlightPill(step) {
      stepPills.forEach(pill => {
        const s = Number(pill.dataset.step);
        pill.className = 'step-pill px-3 py-1.5 rounded-full text-xs font-medium border transition cursor-pointer ';
        if (s === step) {
          if (s === 1) pill.className += 'border-amber-500 bg-amber-500/15 text-amber-200 shadow-md shadow-amber-500/20';
          if (s === 2) pill.className += 'border-red-500 bg-red-500/15 text-red-200 shadow-md shadow-red-500/20';
          if (s === 3) pill.className += 'border-cyan-500 bg-cyan-500/15 text-cyan-200 shadow-md shadow-cyan-500/20';
          if (s === 4) pill.className += 'border-emerald-500 bg-emerald-500/15 text-emerald-200 shadow-md shadow-emerald-500/20';
        } else {
          pill.className += 'border-slate-700 bg-slate-900/80 text-slate-300 hover:border-slate-500';
        }
      });
    }

    // Yardımcı: Syntax-highlighted JSON
    function renderAlarmJSON() {
      jsonOutput.innerHTML = `<span class="text-slate-400">{</span>
  <span class="text-cyan-400">"timestamp"</span>: <span class="text-emerald-300">"2026-12-25T10:04:24Z"</span>,
  <span class="text-cyan-400">"account"</span>: <span class="text-emerald-300">"eski.vpn"</span>,
  <span class="text-cyan-400">"source_ip"</span>: <span class="text-amber-300">"172.30.0.50"</span>,
  <span class="text-cyan-400">"target_ip"</span>: <span class="text-emerald-300">"172.30.0.10"</span>,
  <span class="text-cyan-400">"signals"</span>: [
    <span class="text-amber-300">"brute_force_attempt"</span>,
    <span class="text-red-400 font-semibold">"success_after_failures"</span>
  ],
  <span class="text-cyan-400">"failed_count"</span>: <span class="text-purple-300">5</span>,
  <span class="text-cyan-400">"baseline_match"</span>: <span class="text-rose-300">"outside_profile"</span>,
  <span class="text-cyan-400">"severity"</span>: <span class="text-red-400 font-bold">"high"</span>
<span class="text-slate-400">}</span>`;
      jsonStatus.textContent = 'Alarm Üretildi';
      jsonStatus.className = 'text-[11px] font-mono text-emerald-400';
    }

    // --- Adım Çalıştırıcı ---
    function runStep(step) {
      clearAllTimers();
      currentStep = step;
      highlightPill(step);
      resetNodesAndPaths();

      // Eğer kullanıcı ileri bir adıma atladıysa önceki adımların loglarını doldur
      authLogBody.innerHTML = '<div class="text-slate-500 italic"># rsyslog akışı dinleniyor (/var/log/auth.log)...</div>';
      logCounter.textContent = '0 satır';

      if (step === 1) {
        scenarioCaption.textContent = 'Adım 1: eski.vpn hesabı için 172.30.0.50 IP adresinden 5 yanlış parola denemesi yapılıyor.';
        activeAlertBanner.innerHTML = `<span class="badge-amber-pulse px-3 py-1 rounded-full bg-amber-500/15 border border-amber-500 text-amber-300 font-semibold">brute_force_attempt 🟡</span>`;
        alarmNodeStatus.textContent = 'İzleniyor...';
        alarmNodeStatus.className = 'text-[10px] text-amber-300 mt-1';

        document.getElementById('node-attacker').classList.add('node-active-amber');
        document.getElementById('node-target').classList.add('node-active-amber');
        document.getElementById('node-authlog').classList.add('node-active-amber');

        const p1 = document.getElementById('pathAttackerTarget');
        p1.setAttribute('stroke', '#f59e0b');
        p1.setAttribute('marker-end', 'url(#arrowAmber)');
        p1.classList.add('flow-line-fast');

        const p2 = document.getElementById('pathTargetLog');
        p2.setAttribute('stroke', '#f59e0b');
        p2.setAttribute('marker-end', 'url(#arrowAmber)');

        // Paket fırtınası
        spawnPacket('pathAttackerTarget', '#f59e0b', 'glowAmber', 900, 0);
        spawnPacket('pathAttackerTarget', '#f59e0b', 'glowAmber', 900, 300);
        spawnPacket('pathAttackerTarget', '#f59e0b', 'glowAmber', 900, 600);
        spawnPacket('pathTargetLog', '#f59e0b', 'glowAmber', 1100, 150);

        // 5 log satırını sırayla ekle
        authLogsStep1.forEach((line, idx) => {
          const t = setTimeout(() => appendLog(line, 'amber'), idx * 450);
          stepTimers.push(t);
        });
      }

      if (step === 2) {
        authLogsStep1.forEach(line => appendLog(line, 'amber'));
        scenarioCaption.textContent = 'Adım 2: Ardışık başarısız denemelerin ardından doğru parolayla başarılı giriş tespit edildi!';
        activeAlertBanner.innerHTML = `<span class="badge-red-pulse px-3 py-1 rounded-full bg-red-500/20 border border-red-500 text-red-300 font-semibold">success_after_failures 🔴</span>`;
        alarmNodeStatus.textContent = 'Kritik Olay!';
        alarmNodeStatus.className = 'text-[10px] text-red-400 font-semibold mt-1';

        document.getElementById('node-attacker').classList.add('node-active-red');
        document.getElementById('node-target').classList.add('node-active-red');
        document.getElementById('node-authlog').classList.add('node-active-red');

        const p1 = document.getElementById('pathAttackerTarget');
        p1.setAttribute('stroke', '#ef4444');
        p1.setAttribute('marker-end', 'url(#arrowRed)');
        p1.classList.add('flow-line-fast');

        const p2 = document.getElementById('pathTargetLog');
        p2.setAttribute('stroke', '#ef4444');
        p2.setAttribute('marker-end', 'url(#arrowRed)');

        spawnPacket('pathAttackerTarget', '#ef4444', 'glowRed', 1000, 0);
        spawnPacket('pathTargetLog', '#ef4444', 'glowRed', 1000, 350);

        const t = setTimeout(() => appendLog(authLogStep2, 'red'), 500);
        stepTimers.push(t);
      }

      if (step === 3) {
        authLogsStep1.forEach(line => appendLog(line, 'amber'));
        appendLog(authLogStep2, 'red');
        scenarioCaption.textContent = 'Adım 3: detector.py, auth.log ve baseline.json verilerini karşılaştırıp JSON alarm çıktısını üretiyor.';
        activeAlertBanner.innerHTML = `<span class="px-3 py-1 rounded-full bg-cyan-500/15 border border-cyan-400 text-cyan-300 font-semibold">Analiz Ediliyor → JSON</span>`;
        alarmNodeStatus.textContent = 'Yazıldı ✓';
        alarmNodeStatus.className = 'text-[10px] text-cyan-300 font-semibold mt-1';

        document.getElementById('node-authlog').classList.add('node-active-cyan');
        document.getElementById('node-baseline').classList.add('node-active-cyan');
        document.getElementById('node-detector').classList.add('node-active-cyan');
        document.getElementById('node-alarm').classList.add('node-active-cyan');

        ['pathLogDetector', 'pathBaselineDetector', 'pathDetectorAlarm'].forEach(id => {
          const p = document.getElementById(id);
          p.setAttribute('stroke', '#06b6d4');
          p.setAttribute('marker-end', 'url(#arrowCyan)');
          p.classList.add('flow-line-fast');
        });

        spawnPacket('pathLogDetector', '#06b6d4', 'glowCyan', 1000, 0);
        spawnPacket('pathBaselineDetector', '#06b6d4', 'glowCyan', 1100, 200);
        spawnPacket('pathDetectorAlarm', '#06b6d4', 'glowCyan', 900, 400);

        jsonStatus.textContent = 'İşleniyor...';
        jsonStatus.className = 'text-[11px] font-mono text-cyan-400 animate-pulse';
        const t = setTimeout(renderAlarmJSON, 600);
        stepTimers.push(t);
      }

      if (step === 4) {
        authLogsStep1.forEach(line => appendLog(line, 'amber'));
        appendLog(authLogStep2, 'red');
        renderAlarmJSON();
        renderInitialTests();

        scenarioCaption.textContent = 'Adım 4: Otomatik birim ve entegrasyon testleri çalıştırılıyor...';
        activeAlertBanner.innerHTML = `<span class="px-3 py-1 rounded-full bg-emerald-500/15 border border-emerald-500 text-emerald-300 font-semibold">Testler: 5/5 ✅</span>`;
        alarmNodeStatus.textContent = 'Doğrulandı ✅';
        alarmNodeStatus.className = 'text-[10px] text-emerald-400 font-semibold mt-1';

        document.getElementById('node-detector').classList.add('node-active-emerald');
        document.getElementById('node-alarm').classList.add('node-active-emerald');

        const p = document.getElementById('pathDetectorAlarm');
        p.setAttribute('stroke', '#10b981');
        p.setAttribute('marker-end', 'url(#arrowEmerald)');
        spawnPacket('pathDetectorAlarm', '#10b981', 'glowEmerald', 1100, 0);

        let passed = 0;
        testsData.forEach((test, idx) => {
          const t = setTimeout(() => {
            passed++;
            const row = document.getElementById(`test-row-${test.id}`);
            const icon = document.getElementById(`test-icon-${test.id}`);
            row.className = 'p-2.5 rounded-xl border border-emerald-500/40 bg-emerald-500/10 flex items-start gap-2.5 transition-all duration-300';
            icon.className = 'w-5 h-5 rounded-full bg-emerald-500 text-slate-950 font-bold flex items-center justify-center shrink-0 mt-0.5 text-[11px]';
            icon.textContent = '✓';
            testScore.textContent = `${passed}/5`;
            if (passed === 5) {
              testScore.textContent = '5/5 ✅';
              testScore.className = 'px-2 py-0.5 rounded-full text-[11px] font-mono bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 font-semibold';
              scenarioCaption.textContent = 'Tüm adımlar ve doğrulama testleri (5/5 ✅) başarıyla tamamlandı.';
            }
          }, (idx + 1) * 420);
          stepTimers.push(t);
        });
      }

      if (isPlaying && step < 4) {
        autoPlayTimer = setTimeout(() => runStep(step + 1), 3600);
      } else if (isPlaying && step === 4) {
        isPlaying = false;
      }
    }

    // --- Sıfırlama ---
    function resetDemo() {
      isPlaying = false;
      clearAllTimers();
      currentStep = 0;
      highlightPill(0);
      resetNodesAndPaths();
      renderInitialTests();
      authLogBody.innerHTML = '<div class="text-slate-500 italic"># rsyslog akışı dinleniyor (/var/log/auth.log)...</div>';
      logCounter.textContent = '0 satır';
      jsonOutput.className = 'whitespace-pre-wrap text-slate-500';
      jsonOutput.textContent = '{\n  "status": "idle",\n  "message": "detector.py analizi bekleniyor..."\n}';
      jsonStatus.textContent = 'Hazır';
      jsonStatus.className = 'text-[11px] font-mono text-slate-400';
      alarmNodeStatus.textContent = 'Bekleniyor';
      alarmNodeStatus.className = 'text-[10px] text-slate-400 mt-1';
      scenarioCaption.textContent = 'Demoyu başlatmak için "Demoyu Başlat" butonuna veya bir adıma tıklayın.';
      activeAlertBanner.innerHTML = '<span class="px-2.5 py-1 rounded-full bg-slate-800/80 border border-slate-700 text-slate-400">Durum: <span class="text-slate-200">Bekleniyor</span></span>';
    }

    // --- Event Listeners ---
    btnPlay.addEventListener('click', () => {
      isPlaying = true;
      const nextStep = currentStep >= 4 ? 1 : (currentStep === 0 ? 1 : currentStep);
      runStep(nextStep);
    });

    btnPause.addEventListener('click', () => {
      isPlaying = false;
      clearTimeout(autoPlayTimer);
    });

    btnReset.addEventListener('click', resetDemo);

    stepPills.forEach(pill => {
      pill.addEventListener('click', () => {
        isPlaying = false;
        runStep(Number(pill.dataset.step));
      });
    });

    // Başlangıç
    renderInitialTests();
  </script>
</body>
</html>

## Kurulum
Python 3.10+ ve Docker gerekir.

    docker compose up -d --build

## Kullanım

    python detector.py --input logs/auth.log
    python -m unittest -v
    python yanlis_pozitif.py
    python yanlis_negatif.py

Her alarm tek satır JSON olarak yazılır.

## Saldırı adımları (lab)

    # PowerShell: 5 hatali deneme
    1..5 | ForEach-Object { docker compose exec attacker sshpass -p yanlis ssh -o StrictHostKeyChecking=no eski.vpn@172.30.0.10 whoami }
    # sonra dogru parola
    docker compose exec attacker sshpass -p Lab-Eski-2021 ssh -o StrictHostKeyChecking=no eski.vpn@172.30.0.10 whoami

## Kurallar

| Kural | Tür | ATT&CK | Gerekçe |
|---|---|---|---|
| dormant_account_login | davranış | T1078 | Gerçek olayda eski bir VPN profili kullanıldı |
| unknown_source_ip | davranış | T1133 | Hesap daha önce görülmeyen bir adresten giriyor |
| off_hours_login | davranış | T1078 | 08:00-19:00 dışında giriş |
| success_after_failures | eşik | T1110 | 10 dk'da 5 veya 24 saatte 10 hatadan sonra başarı (hesaba veya IP'ye göre) |
| failures_then_unknown_ip | davranış (v2) | T1110 | Eşik altı deneme + bilinmeyen IP |
| brute_force_attempt | eşik (v3) | T1110 | Başarı olmasa da 10 dk'da 5 veya 24 saatte 10 hata |
| signature_common_username | imza | T1110 | Sık denenen kullanıcı adları |

## Bilinen sınırlamalar
- `baseline.json` elle hazırlanmış senaryo verisidir.
- 24 saatte 3'ten az hata yapan veya bilinen IP'den 10'un altında deneyen saldırgan hata sayımına takılmaz.
- Sayımlar yalnızca verilen log dosyasıyla sınırlıdır; araç canlı akışı izlemez.
- Bilinen IP'den, mesai içinde, aktif hesapla yapılan giriş alarm üretmez.
