/* Cyber Core 3D HUD Card v3 — Liquid Glass, Radial Expansion, 3D Flip & Shatter-to-Core Particles */
class CyberCoreCard extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: "open" });
    this._hass = null;
    this._angle = -Math.PI / 6;
    this._vel = 0;
    this._dragging = false;
    this._dragMoved = false;
    this._dragTotal = 0;
    this._lastPtrAngle = 0;
    this._downNodeId = null;
    this._downCore = false;
    this._activeId = null;
    this._activeDir = null; // 'left' | 'right' | 'top' | 'bottom'
    this._raf = null;
    this._rendered = false;
    this._clockTimer = null;
  }

  disconnectedCallback() {
    if (this._clockTimer) clearInterval(this._clockTimer);
    if (this._raf) cancelAnimationFrame(this._raf);
  }

  setConfig(config) {
    this._config = config || {};
  }

  getCardSize() {
    return 10;
  }

  set hass(hass) {
    this._hass = hass;
    if (!this._rendered) {
      this._renderShell();
      this._rendered = true;
      this._updateOrbitPositions();
      this._updateClock();
      this._clockTimer = setInterval(() => this._updateClock(), 15000);
    }
    this._updateData();
  }

  _s(id, fallback = "—") {
    const st = this._hass?.states?.[id];
    if (!st || st.state === "unavailable" || st.state === "unknown") return fallback;
    return st.state;
  }

  _a(id, attr, fallback = null) {
    return this._hass?.states?.[id]?.attributes?.[attr] ?? fallback;
  }

  _num(id, digits = 1) {
    const v = parseFloat(this._s(id, "NaN"));
    return Number.isNaN(v) ? "—" : v.toFixed(digits);
  }

  _nodes() {
    const dockerProb = this._s("binary_sensor.homepc_minipc_homepc_docker_problema") === "on";
    const camProb = this._s("binary_sensor.homepc_minipc_gate_ai_kamery_problema") === "on";
    const nasOffline = this._s("binary_sensor.asustor_nas_myhomenas_nas_onlain") === "off";
    const nasRaidProb = this._s("binary_sensor.asustor_nas_myhomenas_problema_raid_diskov") === "on";
    const wanOff = this._s("binary_sensor.expertwifi_ebg15_internet") === "off";
    const immichOff =
      this._s("binary_sensor.immich_photo_server_konteinery_immich_i_backrest") === "off" ||
      this._s("binary_sensor.immich_photo_server_bekap_backblaze_b2") === "off";

    const cpu = this._num("sensor.homepc_minipc_homepc_cpu", 0);
    const ram = this._num("sensor.homepc_minipc_homepc_ram", 0);
    const disk = this._num("sensor.homepc_minipc_homepc_disk", 0);
    const dockerRun = this._s("sensor.homepc_minipc_homepc_docker_konteinery", "—");
    const nasVol = this._num("sensor.asustor_nas_myhomenas_volume1_zaniato", 0);
    const dl = this._num("sensor.homepc_minipc_internet_download", 0);
    const wifiPing = this._num("sensor.homepc_minipc_wi_fi_zaderzhka", 0);
    const camsOnline = this._s("sensor.homepc_minipc_gate_ai_kamery_onlain", "—");
    const immichFiles = this._s("sensor.immich_photo_server_failov_v_immich", "—");

    return [
      {
        id: "homepc",
        short: "PC",
        title: "HOME PC",
        sub: `CPU ${cpu}% · RAM ${ram}%`,
        badge: `${disk}% HDD`,
        status: parseFloat(cpu) > 85 || parseFloat(ram) > 90 ? "warn" : "ok",
        icon: "M4 6h16v10H4V6zm2 2v6h12V8H6zm-3 10h18v2H3v-2z",
      },
      {
        id: "docker",
        short: "DOC",
        title: "DOCKER",
        sub: `Контейнеры`,
        badge: dockerRun,
        status: dockerProb ? "alert" : "ok",
        icon: "M3 13h3v-3H3v3zm4 0h3v-3H7v3zm4 0h3v-3h-3v3zm-4-4h3V6H7v3zm4 0h3V6h-3v3zm4 4h3v-3h-3v3zm5-1c-.8-.6-2-.7-3-.4-.2-1-.9-1.9-1.8-2.4l-.4-.2-.2.4c-.4.9-.5 2.1-.1 3.1-.5.3-1.5.7-2.8.7H2c-.2 2.4.7 5.2 2.5 6.8 1.5 1.3 3.7 1.9 6.2 1.9 5.3 0 9.4-2.5 11.3-7.4.7 0 2.3 0 3.1-1.6l.1-.3-.2-.6z",
      },
      {
        id: "nas",
        short: "NAS",
        title: "NAS",
        sub: `RAID ${this._s("sensor.asustor_nas_myhomenas_status_raid_volume1", "—")}`,
        badge: `${nasVol}%`,
        status: nasOffline || nasRaidProb ? "alert" : "ok",
        icon: "M4 4h16v6H4V4zm0 10h16v6H4v-6zm2-8v2h2V6H6zm0 10v2h2v-2H6zm10-9h2v1h-2V7zm0 10h2v1h-2v-1z",
      },
      {
        id: "network",
        short: "NET",
        title: "СЕТЬ",
        sub: `↓${dl} Мбит · Wi-Fi ${wifiPing}ms`,
        badge: wanOff ? "OFF" : "WAN OK",
        status: wanOff ? "alert" : parseFloat(wifiPing) > 60 ? "warn" : "ok",
        icon: "M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10 10-4.5 10-10S17.5 2 12 2zm0 3c2.5 0 4.8 1 6.4 2.6l-1.4 1.4A7 7 0 0 0 7 9L5.6 7.6A9 9 0 0 1 12 5zm0 4c1.6 0 3.1.6 4.2 1.8l-1.4 1.4a4 4 0 0 0-5.6 0L7.8 10.8A6 6 0 0 1 12 9zm0 4a2 2 0 1 1 0 4 2 2 0 0 1 0-4z",
      },
      {
        id: "immich",
        short: "IMG",
        title: "IMMICH",
        sub: `${immichFiles} фото`,
        badge: immichOff ? "СБОЙ" : "B2+G OK",
        status: immichOff ? "alert" : "ok",
        icon: "M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-1 14H6l3.5-4.5 2.5 3 3.5-4.5L18 17z",
      },
      {
        id: "cameras",
        short: "CAM",
        title: "КАМЕРЫ",
        sub: `Gate AI RTSP`,
        badge: camsOnline,
        status: camProb ? "alert" : "ok",
        icon: "M17 10.5V7c0-.55-.45-1-1-1H4c-.55 0-1 .45-1 1v10c0 .55.45 1 1 1h12c.55 0 1-.45 1-1v-3.5l4 4v-11l-4 4z",
      },
    ];
  }

  _bar(label, pct, valText, color = "#00f0ff") {
    const p = Math.max(0, Math.min(100, parseFloat(pct) || 0));
    const col = p > 88 ? "#ff4757" : p > 75 ? "#ffbe2e" : color;
    return `
      <div class="m-bar-wrap">
        <div class="m-bar-hdr"><span>${label}</span><span style="color:${col}">${valText}</span></div>
        <div class="m-bar-track"><div class="m-bar-fill" style="width:${p}%;background:linear-gradient(90deg,${col}88,${col});box-shadow:0 0 10px ${col}aa;"></div></div>
      </div>`;
  }

  _kv(k, v, col = "#dffaff") {
    return `<div class="kv"><span class="kv-k">${k}</span><span class="kv-v" style="color:${col}">${v}</span></div>`;
  }

  _detailHtml(id) {
    if (id === "homepc") {
      const cpu = this._num("sensor.homepc_minipc_homepc_cpu", 1);
      const ram = this._num("sensor.homepc_minipc_homepc_ram", 1);
      const ramUsed = this._a("sensor.homepc_minipc_homepc_ram", "used_gb", "—");
      const ramTot = this._a("sensor.homepc_minipc_homepc_ram", "total_gb", "—");
      const disk = this._num("sensor.homepc_minipc_homepc_disk", 1);
      const diskUsed = this._a("sensor.homepc_minipc_homepc_disk", "used_gb", "—");
      const diskFree = this._a("sensor.homepc_minipc_homepc_disk", "free_gb", "—");
      const diskTot = this._a("sensor.homepc_minipc_homepc_disk", "total_gb", "—");
      const l1 = this._a("sensor.homepc_minipc_homepc_load_1m", "l1", "—");
      const l5 = this._a("sensor.homepc_minipc_homepc_load_1m", "l5", "—");
      const l15 = this._a("sensor.homepc_minipc_homepc_load_1m", "l15", "—");
      const up = this._s("sensor.homepc_minipc_homepc_aptaim", "—");
      return `
        <div class="d-title">HOME PC // MINIPC HOST <span class="ro-tag">READ-ONLY</span></div>
        ${this._bar("ЗАГРУЗКА CPU", cpu, `${cpu}%`)}
        ${this._bar("ОПЕРАТИВНАЯ ПАМЯТЬ", ram, `${ramUsed} / ${ramTot} ГБ (${ram}%)`)}
        ${this._bar("СИСТЕМНЫЙ ДИСК /", disk, `${diskUsed} / ${diskTot} ГБ (своб. ${diskFree} ГБ)`)}
        <div class="kv-grid">
          ${this._kv("LOAD AVERAGE", `${l1} / ${l5} / ${l15}`)}
          ${this._kv("АПТАЙМ", up, "#69f0ae")}
          ${this._kv("IP ХОСТА", "192.168.0.231")}
          ${this._kv("WEBMIN", ":10000 ONLINE", "#69f0ae")}
        </div>`;
    }

    if (id === "docker") {
      const run = this._s("sensor.homepc_minipc_homepc_docker_konteinery", "—");
      const down = this._a("sensor.homepc_minipc_homepc_docker_konteinery", "down_list", []) || [];
      const unh = this._a("sensor.homepc_minipc_homepc_docker_konteinery", "unhealthy_list", []) || [];
      const conts = this._a("sensor.homepc_minipc_homepc_docker_konteinery", "containers", []) || [];
      const rows = conts.slice(0, 12).map((c) => {
        const ok = c.state === "running" && !c.unhealthy;
        const col = ok ? "#69f0ae" : "#ff4757";
        return `<div class="c-row"><span class="dot" style="background:${col};box-shadow:0 0 6px ${col};"></span><span class="c-name">${c.name}</span><span class="c-meta">${c.mem || "—"}</span><span class="c-st" style="color:${col}">${c.unhealthy ? "UNHEALTHY" : c.state.toUpperCase()}</span></div>`;
      }).join("");
      return `
        <div class="d-title">DOCKER ENGINE // ${run} <span class="ro-tag">READ-ONLY</span></div>
        ${down.length ? `<div class="alert-box">🚨 Остановлены: ${down.join(", ")}</div>` : ""}
        ${unh.length ? `<div class="alert-box">⚠️ Unhealthy: ${unh.join(", ")}</div>` : ""}
        <div class="c-list">${rows || "<div class='kv-k'>Нет данных</div>"}</div>
        <div class="d-foot">Топ-12 по памяти (всего ${conts.length}). Диагностика без рестарта.</div>`;
    }

    if (id === "nas") {
      const on = this._s("binary_sensor.asustor_nas_myhomenas_nas_onlain") === "on";
      const raid = this._s("sensor.asustor_nas_myhomenas_status_raid_volume1", "—");
      const volPct = this._num("sensor.asustor_nas_myhomenas_volume1_zaniato", 1);
      const volFree = this._num("sensor.asustor_nas_myhomenas_volume1_svobodno", 0);
      const d0 = this._num("sensor.asustor_nas_myhomenas_disk0_temperatura_hgst", 0);
      const d1 = this._num("sensor.asustor_nas_myhomenas_disk1_temperatura_wd_purple", 0);
      const cpuT = this._num("sensor.asustor_nas_myhomenas_cpu_temperatura", 0);
      const cpuU = this._num("sensor.asustor_nas_myhomenas_cpu_zagruzka", 0);
      const ramU = this._num("sensor.asustor_nas_myhomenas_ozu_zaniato", 0);
      const fan = this._s("sensor.asustor_nas_myhomenas_ventiliator", "—");
      const up = this._s("sensor.asustor_nas_myhomenas_aptaim_nas", "—");
      const adm = this._s("sensor.asustor_nas_myhomenas_versiia_adm", "—");
      return `
        <div class="d-title">ASUSTOR NAS // MYHOMENAS <span class="ro-tag">${on ? "ONLINE" : "OFFLINE"}</span></div>
        ${this._bar("VOLUME 1 (RAID)", volPct, `${volPct}% занято · своб. ${volFree} ГБ`)}
        <div class="kv-grid">
          ${this._kv("СТАТУС RAID", raid.toUpperCase(), raid === "healthy" ? "#69f0ae" : "#ff4757")}
          ${this._kv("CPU / RAM", `${cpuU}% · ${ramU}% (${cpuT}°C)`)}
          ${this._kv("DISK0 (HGST)", `${d0} °C`, parseFloat(d0) > 50 ? "#ff4757" : "#00f0ff")}
          ${this._kv("DISK1 (WD PURPLE)", `${d1} °C`, parseFloat(d1) > 50 ? "#ff4757" : "#00f0ff")}
          ${this._kv("ВЕНТИЛЯТОР / ADM", `${fan} RPM · ${adm}`)}
          ${this._kv("АПТАЙМ", up, "#69f0ae")}
        </div>`;
    }

    if (id === "network") {
      const wanOk = this._s("binary_sensor.expertwifi_ebg15_internet") === "on";
      const dl = this._num("sensor.homepc_minipc_internet_download", 1);
      const ul = this._num("sensor.homepc_minipc_internet_upload", 1);
      const spPing = this._num("sensor.homepc_minipc_internet_speedtest_ping", 0);
      const spTime = this._a("sensor.homepc_minipc_internet_download", "measured_at", "—");
      const wanDown = this._num("sensor.expertwifi_ebg15_wan_download_speed", 2);
      const wanUp = this._num("sensor.expertwifi_ebg15_wan_upload_speed", 2);
      const wanPing = this._num("sensor.homepc_minipc_internet_ping_1_1_1_1", 1);
      const wanLoss = this._a("sensor.homepc_minipc_internet_ping_1_1_1_1", "loss_pct", 0);
      const wifiPing = this._num("sensor.homepc_minipc_wi_fi_zaderzhka", 1);
      const wifiProbes = this._a("sensor.homepc_minipc_wi_fi_zaderzhka", "probes", []) || [];
      const devs = this._s("sensor.expertwifi_ebg15_connected_devices", "—");
      const n1 = this._s("binary_sensor.gostinaia_zenwifi_xd5_connected") === "on";
      const n2 = this._s("binary_sensor.pristroika_zenwifi_xd5_connected") === "on";
      const n3 = this._s("binary_sensor.zenwifi_xd5_connected") === "on";
      const probeHtml = wifiProbes.length
        ? `<div class="probes">${wifiProbes.map((p) => {
            const ok = p.avg_ms !== null && p.avg_ms !== undefined;
            const c = !ok ? "#ff4757" : p.avg_ms > 45 ? "#ffbe2e" : "#69f0ae";
            return `<div class="pr-chip"><span>${p.name}</span><b style="color:${c}">${ok ? p.avg_ms + " мс" : "OFF"}</b></div>`;
          }).join("")}</div>`
        : "";
      return `
        <div class="d-title">СЕТЬ // EXPERTWIFI EBG15 <span class="ro-tag">${wanOk ? "WAN ONLINE" : "WAN DOWN"}</span></div>
        <div class="speed-strip">
          <div class="sp-box"><div class="sp-lbl">SPEEDTEST DOWNLOAD</div><div class="sp-val">↓ ${dl} <span>Мбит/с</span></div></div>
          <div class="sp-box"><div class="sp-lbl">SPEEDTEST UPLOAD</div><div class="sp-val">↑ ${ul} <span>Мбит/с</span></div></div>
        </div>
        ${probeHtml}
        <div class="kv-grid">
          ${this._kv("ТРАФИК WAN СЕЙЧАС", `↓ ${wanDown} / ↑ ${wanUp} МБ/с`)}
          ${this._kv("ПИНГ 1.1.1.1 / WI-FI", `${wanPing} мс (loss ${wanLoss}%) · Wi-Fi ${wifiPing} мс`, "#69f0ae")}
          ${this._kv("КЛИЕНТЫ / AIMESH", `${devs} устр. · ${[n1, n2, n3].filter(Boolean).length}/3 узлов`)}
          ${this._kv("ЗАМЕР SPEEDTEST", `${spTime} · ping ${spPing} мс`)}
        </div>`;
    }

    if (id === "immich") {
      const contOk = this._s("binary_sensor.immich_photo_server_konteinery_immich_i_backrest") === "on";
      const b2Ok = this._s("binary_sensor.immich_photo_server_bekap_backblaze_b2") === "on";
      const gpOk = this._s("binary_sensor.immich_photo_server_zerkalo_google_foto") === "on";
      const dumpAge = this._num("sensor.immich_photo_server_vozrast_dampa_bd_immich", 1);
      const files = this._s("sensor.immich_photo_server_failov_v_immich", "—");
      const gSynced = this._s("sensor.immich_photo_server_sinkhronizirovano_v_google_foto", "—");
      const review = this._s("sensor.immich_photo_server_foto_na_razbor_v_immich", "—");
      const qPs = this._s("sensor.immich_photo_server_ochered_photosync", "—");
      return `
        <div class="d-title">IMMICH // ФОТОАРХИВ И БЭКАПЫ <span class="ro-tag">READ-ONLY</span></div>
        <div class="kv-grid">
          ${this._kv("IMMICH + BACKREST", contOk ? "ONLINE" : "СБОЙ", contOk ? "#69f0ae" : "#ff4757")}
          ${this._kv("BACKBLAZE B2 БЭКАП", b2Ok ? "OK" : "СБОЙ", b2Ok ? "#69f0ae" : "#ff4757")}
          ${this._kv("ЗЕРКАЛО GOOGLE ФОТО", gpOk ? "OK" : "СБОЙ", gpOk ? "#69f0ae" : "#ff4757")}
          ${this._kv("ВОЗРАСТ ДАМПА БД", `${dumpAge} ч`, parseFloat(dumpAge) > 30 ? "#ffbe2e" : "#00f0ff")}
          ${this._kv("ФАЙЛОВ В IMMICH", files)}
          ${this._kv("В GOOGLE ФОТО", gSynced)}
          ${this._kv("НА РАЗБОР / PHOTOSYNC", `${review} / ${qPs}`)}
        </div>`;
    }

    if (id === "cameras") {
      const cams = this._a("sensor.homepc_minipc_gate_ai_kamery_onlain", "cameras", []) || [];
      const online = this._s("sensor.homepc_minipc_gate_ai_kamery_onlain", "—");
      const rows = cams.map((c) => {
        const col = c.online ? "#69f0ae" : "#ff4757";
        return `<div class="c-row"><span class="dot" style="background:${col};box-shadow:0 0 8px ${col};"></span><span class="c-name">${c.name}</span><span class="c-meta">${c.ip}</span><span class="c-st" style="color:${col}">${c.online ? `${c.ms} мс` : "OFFLINE"}</span></div>`;
      }).join("");
      return `
        <div class="d-title">GATE AI // КАМЕРЫ RTSP (${online}) <span class="ro-tag">LIVE PROBE</span></div>
        <div class="c-list">${rows || "<div class='kv-k'>Ожидание опроса go2rtc...</div>"}</div>
        <div class="d-foot">Опрос всех 5 потоков через go2rtc каждые 2 минуты.</div>`;
    }
    return "";
  }

  _renderShell() {
    this.shadowRoot.innerHTML = `
      <style>
        :host { display: block; width: 100%; height: calc(100vh - 56px); min-height: 620px; overflow: hidden; user-select: none; -webkit-user-select: none; touch-action: none; font-family: 'Segoe UI', 'Roboto', 'Consolas', monospace; }
        .stage {
          position: relative; width: 100%; height: 100%;
          perspective: 1200px;
          background:
            radial-gradient(circle at 22% 28%, rgba(0,225,255,0.22) 0%, transparent 38%),
            radial-gradient(circle at 78% 72%, rgba(0,170,255,0.20) 0%, transparent 40%),
            radial-gradient(circle at 76% 24%, rgba(105,240,174,0.12) 0%, transparent 34%),
            radial-gradient(circle at 24% 76%, rgba(80,140,255,0.16) 0%, transparent 36%),
            radial-gradient(circle at 50% 50%, rgba(0,240,255,0.16) 0%, rgba(3,16,32,0.92) 58%, #01060d 100%),
            repeating-linear-gradient(0deg, rgba(0,240,255,0.04) 0 1px, transparent 1px 44px),
            repeating-linear-gradient(90deg, rgba(0,240,255,0.04) 0 1px, transparent 1px 44px);
          background-color: #020812;
          overflow: hidden;
        }
        .hud-frame {
          position: absolute; inset: 10px; pointer-events: none;
          border: 1px solid rgba(0,240,255,0.18);
          clip-path: polygon(0 18px, 18px 0, calc(100% - 18px) 0, 100% 18px, 100% calc(100% - 18px), calc(100% - 18px) 100%, 18px 100%, 0 calc(100% - 18px));
        }
        .top-bar {
          position: absolute; top: 16px; left: 26px; right: 26px; display: flex; justify-content: space-between; align-items: center;
          pointer-events: none; z-index: 5; color: #00f0ff; font-size: 11px; letter-spacing: 1.6px; text-transform: uppercase;
        }
        .top-bar .hint { color: rgba(128,235,255,0.68); font-size: 10.5px; letter-spacing: 0.8px; }

        /* Ambient Corner HUD Widgets — Liquid Glass */
        .corner-hud {
          position: absolute; z-index: 2; pointer-events: none;
          background: linear-gradient(135deg, rgba(170,245,255,0.13) 0%, rgba(12,48,80,0.28) 50%, rgba(0,210,255,0.08) 100%);
          backdrop-filter: blur(24px) saturate(200%) brightness(1.08);
          -webkit-backdrop-filter: blur(24px) saturate(200%) brightness(1.08);
          border: 1px solid rgba(160,248,255,0.34);
          box-shadow:
            inset 0 1.5px 1px rgba(235,254,255,0.58),
            inset 1px 0 1px rgba(200,250,255,0.25),
            inset 0 -1px 2px rgba(0,220,255,0.22),
            0 10px 28px rgba(0,0,0,0.38);
          clip-path: polygon(10px 0, 100% 0, 100% calc(100% - 10px), calc(100% - 10px) 100%, 0 100%, 0 10px);
          padding: 10px 12px; color: #dffaff;
          transition: opacity 0.45s ease, transform 0.45s ease;
        }
        .stage.expanded .corner-hud { opacity: 0.16; transform: scale(0.96); }
        .ch-tl { top: 52px; left: 26px; width: 215px; }
        .ch-tr { top: 52px; right: 26px; width: 215px; text-align: right; }
        .ch-bl { bottom: 24px; left: 26px; width: 215px; }
        .ch-br { bottom: 24px; right: 26px; width: 215px; }
        .ch-hdr { font-size: 9.5px; font-weight: 800; letter-spacing: 1.4px; color: #00f0ff; margin-bottom: 6px; text-transform: uppercase; opacity: 0.85; }
        .ch-clock { font-size: 30px; font-weight: 800; color: #e8fcff; letter-spacing: 2px; line-height: 1; text-shadow: 0 0 16px rgba(0,240,255,0.55); }
        .ch-date { font-size: 10.5px; color: #8ecad8; margin-top: 4px; text-transform: uppercase; letter-spacing: 0.8px; }
        .ch-wan { font-size: 10.5px; color: #69f0ae; font-weight: 700; margin-top: 6px; }
        .ch-mini-bar { display: flex; align-items: center; gap: 6px; font-size: 10px; margin-bottom: 4px; }
        .ch-mini-bar span:first-child { width: 34px; color: #8ecad8; font-weight: 700; }
        .ch-mini-track { flex: 1; height: 5px; background: rgba(0,240,255,0.12); overflow: hidden; }
        .ch-mini-fill { height: 100%; background: linear-gradient(90deg,#00b8d4,#00f0ff); }
        .ch-mini-bar span:last-child { width: 32px; text-align: right; font-weight: 700; color: #e8fcff; }
        .led-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; }
        .led-item { display: flex; align-items: center; gap: 5px; font-size: 10px; font-weight: 700; padding: 3px 5px; background: rgba(0,240,255,0.06); border: 1px solid rgba(0,240,255,0.16); }
        .led-dot { width: 6px; height: 6px; border-radius: 50%; }
        .eq-bars { display: flex; align-items: flex-end; gap: 4px; height: 34px; margin: 4px 0 6px; }
        .eq-b { flex: 1; background: linear-gradient(180deg,#00f0ff,#006b8f); border-radius: 1px; opacity: 0.85; transition: height 0.6s ease; }

        .link-svg { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 3; }
        .fx-layer { position: absolute; inset: 0; pointer-events: none; z-index: 15; overflow: hidden; }

        .orbit-wrap {
          position: absolute; left: 50%; top: 52%; width: 560px; height: 560px;
          transform: translate(-50%, -50%);
          transition: left 0.95s cubic-bezier(.16,1,.3,1), top 0.95s cubic-bezier(.16,1,.3,1), transform 0.95s cubic-bezier(.16,1,.3,1);
          z-index: 4;
        }
        .stage.dir-right .orbit-wrap { left: 29%; top: 52%; transform: translate(-50%, -50%) scale(0.88); }
        .stage.dir-left  .orbit-wrap { left: 71%; top: 52%; transform: translate(-50%, -50%) scale(0.88); }
        .stage.dir-top    .orbit-wrap { left: 50%; top: 73%; transform: translate(-50%, -50%) scale(0.78); }
        .stage.dir-bottom .orbit-wrap { left: 50%; top: 29%; transform: translate(-50%, -50%) scale(0.78); }

        .compass-svg {
          position: absolute; left: 50%; top: 50%; width: 510px; height: 510px;
          transform: translate(-50%, -50%); pointer-events: none; opacity: 0.24;
        }

        .core-btn {
          position: absolute; left: 50%; top: 50%; width: 210px; height: 210px;
          transform: translate(-50%, -50%); cursor: grab; z-index: 6;
          display: flex; align-items: center; justify-content: center;
        }
        .core-btn:active { cursor: grabbing; }
        .core-svg { width: 210px; height: 210px; overflow: visible; filter: drop-shadow(0 0 16px rgba(0,240,255,0.48)); }
        .core-center { position: absolute; text-align: center; pointer-events: none; }
        .core-title { font-size: 11px; letter-spacing: 2px; color: #80e5ff; font-weight: 700; }
        .core-status { font-size: 16px; font-weight: 800; color: #00f0ff; text-shadow: 0 0 12px rgba(0,240,255,0.85); margin: 2px 0; }
        .core-sub { font-size: 10px; color: #9ed4e0; letter-spacing: 0.7px; }

        /* Liquid Glass Orbital Nodes */
        .node {
          position: absolute; left: 50%; top: 50%; width: 154px;
          padding: 8px 10px; cursor: pointer;
          background: linear-gradient(135deg, rgba(185, 250, 255, 0.20) 0%, rgba(14, 58, 94, 0.34) 48%, rgba(0, 225, 255, 0.12) 100%);
          backdrop-filter: blur(24px) saturate(210%) brightness(1.12);
          -webkit-backdrop-filter: blur(24px) saturate(210%) brightness(1.12);
          border: 1px solid rgba(175, 250, 255, 0.58);
          clip-path: polygon(10px 0, 100% 0, 100% calc(100% - 10px), calc(100% - 10px) 100%, 0 100%, 0 10px);
          box-shadow:
            inset 0 1.5px 1px rgba(240, 255, 255, 0.78),
            inset 1.5px 0 1px rgba(200, 250, 255, 0.36),
            inset 0 -1.5px 2px rgba(0, 230, 255, 0.34),
            0 10px 26px rgba(0, 0, 0, 0.45),
            0 0 18px rgba(0, 240, 255, 0.24);
          transition: border-color 0.25s, box-shadow 0.25s, background 0.25s, opacity 0.35s;
          will-change: transform;
        }
        .node:hover { border-color: #ffffff; box-shadow: inset 0 2px 1px rgba(255,255,255,0.9), 0 0 28px rgba(0,240,255,0.65); }
        .node.active { border-color: #69f0ae; background: linear-gradient(135deg, rgba(140,255,230,0.28), rgba(6,54,76,0.48)); box-shadow: inset 0 2px 1px rgba(220,255,240,0.85), 0 0 30px rgba(0,240,255,0.8); }
        .node.alert { border-color: #ff4757; box-shadow: inset 0 1.5px 1px rgba(255,200,210,0.72), 0 0 24px rgba(255,71,87,0.75); }
        .node.warn { border-color: #ffbe2e; box-shadow: inset 0 1.5px 1px rgba(255,235,180,0.72), 0 0 20px rgba(255,190,46,0.55); }
        .n-hdr { display: flex; align-items: center; justify-content: space-between; gap: 6px; margin-bottom: 3px; }
        .n-ico { width: 16px; height: 16px; fill: #00f0ff; flex-shrink: 0; }
        .node.alert .n-ico { fill: #ff4757; }
        .n-name { font-size: 11px; font-weight: 800; letter-spacing: 1px; color: #eefcff; flex: 1; }
        .n-badge { font-size: 10px; font-weight: 800; color: #00f0ff; background: rgba(0,240,255,0.16); padding: 1px 5px; border-radius: 3px; }
        .node.alert .n-badge { color: #ff6b81; background: rgba(255,71,87,0.22); }
        .n-sub { font-size: 10px; color: #a4dbe8; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

        /* Liquid Glass Expanded Panel with 3D Flip-In & Flip-Out */
        .detail-panel {
          position: absolute; z-index: 9; color: #eefcff;
          width: 42%; max-width: 520px; min-width: 340px;
          padding: 16px 18px;
          background: linear-gradient(135deg, rgba(190, 250, 255, 0.19) 0%, rgba(10, 44, 74, 0.42) 42%, rgba(4, 22, 42, 0.58) 100%);
          backdrop-filter: blur(30px) saturate(220%) brightness(1.12);
          -webkit-backdrop-filter: blur(30px) saturate(220%) brightness(1.12);
          border: 1.5px solid rgba(190, 252, 255, 0.72);
          clip-path: polygon(18px 0, 100% 0, 100% calc(100% - 18px), calc(100% - 18px) 100%, 0 100%, 0 18px);
          box-shadow:
            inset 0 2px 1.5px rgba(245, 255, 255, 0.85),
            inset 2px 0 1.5px rgba(200, 250, 255, 0.42),
            inset 0 -2px 3px rgba(0, 225, 255, 0.35),
            0 22px 54px rgba(0, 0, 0, 0.58),
            0 0 42px rgba(0, 240, 255, 0.32);
          opacity: 0; pointer-events: none;
          transform-style: preserve-3d;
          overflow: hidden;
        }
        .detail-panel::before {
          content: ""; position: absolute; left: 0; right: 0; top: 0; height: 42%; pointer-events: none;
          background: linear-gradient(180deg, rgba(220,253,255,0.16) 0%, rgba(220,253,255,0) 100%);
        }
        .detail-panel::after {
          content: ""; position: absolute; inset: -40% -80%; pointer-events: none;
          background: linear-gradient(115deg, transparent 42%, rgba(210,252,255,0.22) 50%, transparent 58%);
          transform: translateX(-100%);
        }
        .detail-panel.sheen::after { animation: glassSheen 1.35s ease-out forwards; }
        @keyframes glassSheen { from { transform: translateX(-100%); } to { transform: translateX(100%); } }

        .detail-panel.pos-right  { right: 28px; top: 52%; left: auto; bottom: auto; transform: translateY(-50%); }
        .detail-panel.pos-left   { left: 28px; top: 52%; right: auto; bottom: auto; transform: translateY(-50%); }
        .detail-panel.pos-top    { left: 50%; top: 52px; right: auto; bottom: auto; width: 64%; max-width: 720px; transform: translateX(-50%); }
        .detail-panel.pos-bottom { left: 50%; bottom: 20px; top: auto; right: auto; width: 64%; max-width: 720px; transform: translateX(-50%); }

        .detail-panel.visible { opacity: 1; pointer-events: auto; }

        @keyframes flipInR {
          0%   { opacity: 0; transform: translate(-180px, -50%) scale(0.32) rotateY(-540deg); }
          70%  { opacity: 1; transform: translate(6px, -50%) scale(1.03) rotateY(14deg); }
          100% { opacity: 1; transform: translate(0, -50%) scale(1) rotateY(0deg); }
        }
        @keyframes flipInL {
          0%   { opacity: 0; transform: translate(180px, -50%) scale(0.32) rotateY(540deg); }
          70%  { opacity: 1; transform: translate(-6px, -50%) scale(1.03) rotateY(-14deg); }
          100% { opacity: 1; transform: translate(0, -50%) scale(1) rotateY(0deg); }
        }
        @keyframes flipInT {
          0%   { opacity: 0; transform: translate(-50%, 140px) scale(0.35) rotateX(540deg); }
          70%  { opacity: 1; transform: translate(-50%, -4px) scale(1.02) rotateX(-10deg); }
          100% { opacity: 1; transform: translate(-50%, 0) scale(1) rotateX(0deg); }
        }
        @keyframes flipInB {
          0%   { opacity: 0; transform: translate(-50%, -140px) scale(0.35) rotateX(-540deg); }
          70%  { opacity: 1; transform: translate(-50%, 4px) scale(1.02) rotateX(10deg); }
          100% { opacity: 1; transform: translate(-50%, 0) scale(1) rotateX(0deg); }
        }

        @keyframes flipOutR { 0% { opacity: 1; transform: translate(0, -50%) scale(1) rotateY(0); } 100% { opacity: 0; transform: translate(-150px, -50%) scale(0.2) rotateY(360deg); } }
        @keyframes flipOutL { 0% { opacity: 1; transform: translate(0, -50%) scale(1) rotateY(0); } 100% { opacity: 0; transform: translate(150px, -50%) scale(0.2) rotateY(-360deg); } }
        @keyframes flipOutT { 0% { opacity: 1; transform: translate(-50%, 0) scale(1) rotateX(0); } 100% { opacity: 0; transform: translate(-50%, 120px) scale(0.2) rotateX(-360deg); } }
        @keyframes flipOutB { 0% { opacity: 1; transform: translate(-50%, 0) scale(1) rotateX(0); } 100% { opacity: 0; transform: translate(-50%, -120px) scale(0.2) rotateX(360deg); } }

        .anim-in-right  { animation: flipInR 1.15s cubic-bezier(.16,1,.3,1) forwards; }
        .anim-in-left   { animation: flipInL 1.15s cubic-bezier(.16,1,.3,1) forwards; }
        .anim-in-top    { animation: flipInT 1.15s cubic-bezier(.16,1,.3,1) forwards; }
        .anim-in-bottom { animation: flipInB 1.15s cubic-bezier(.16,1,.3,1) forwards; }

        .anim-out-right  { animation: flipOutR 0.68s cubic-bezier(.4,0,.2,1) forwards; }
        .anim-out-left   { animation: flipOutL 0.68s cubic-bezier(.4,0,.2,1) forwards; }
        .anim-out-top    { animation: flipOutT 0.68s cubic-bezier(.4,0,.2,1) forwards; }
        .anim-out-bottom { animation: flipOutB 0.68s cubic-bezier(.4,0,.2,1) forwards; }

        .shard {
          position: absolute;
          background: linear-gradient(135deg, #ffffff 0%, #80f4ff 45%, #00e5ff 100%);
          box-shadow: 0 0 12px #00f0ff, 0 0 22px rgba(105,240,174,0.85);
          will-change: transform, opacity;
        }
        @keyframes coreAbsorb {
          0%   { filter: drop-shadow(0 0 16px rgba(0,240,255,0.48)); transform: scale(1); }
          45%  { filter: drop-shadow(0 0 38px rgba(140,255,235,1)); transform: scale(1.12); }
          100% { filter: drop-shadow(0 0 16px rgba(0,240,255,0.48)); transform: scale(1); }
        }
        .core-svg.absorb { animation: coreAbsorb 0.75s ease-out; }

        .close-x {
          position: absolute; top: 10px; right: 12px; width: 26px; height: 26px; cursor: pointer;
          border: 1px solid rgba(0,240,255,0.45); background: rgba(0,240,255,0.10); color: #00f0ff;
          display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: 700; z-index: 2;
        }
        .close-x:hover { background: rgba(255,71,87,0.28); border-color: #ff4757; color: #fff; }
        .d-title { font-size: 13px; font-weight: 800; letter-spacing: 1.2px; color: #00f0ff; margin-bottom: 11px; padding-right: 32px; display: flex; align-items: center; gap: 8px; }
        .ro-tag { font-size: 9px; padding: 2px 6px; border: 1px solid rgba(105,240,174,0.6); color: #69f0ae; letter-spacing: 0.8px; }
        .m-bar-wrap { margin-bottom: 9px; }
        .m-bar-hdr { display: flex; justify-content: space-between; font-size: 11px; font-weight: 700; color: #b5e7f2; margin-bottom: 3px; }
        .m-bar-track { height: 7px; background: rgba(0,240,255,0.12); border: 1px solid rgba(0,240,255,0.25); overflow: hidden; }
        .m-bar-fill { height: 100%; transition: width 0.6s ease; }
        .kv-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; margin-top: 8px; }
        .kv { background: rgba(0,240,255,0.06); border-left: 2px solid rgba(0,240,255,0.6); padding: 6px 8px; }
        .kv-k { display: block; font-size: 9.5px; color: #84c5d6; letter-spacing: 0.7px; margin-bottom: 2px; }
        .kv-v { font-size: 12px; font-weight: 800; }
        .speed-strip { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 8px; }
        .sp-box { background: rgba(0,240,255,0.09); border: 1px solid rgba(0,240,255,0.34); padding: 7px 10px; }
        .sp-lbl { font-size: 9.5px; color: #84c5d6; letter-spacing: 0.8px; }
        .sp-val { font-size: 19px; font-weight: 800; color: #00f0ff; margin-top: 2px; }
        .sp-val span { font-size: 11px; color: #a4dbe8; font-weight: 600; }
        .probes { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; margin-bottom: 8px; }
        .pr-chip { display: flex; flex-direction: column; padding: 5px 7px; background: rgba(0,240,255,0.06); border: 1px solid rgba(0,240,255,0.22); font-size: 10px; color: #a4dbe8; }
        .pr-chip b { font-size: 12px; margin-top: 2px; }
        .c-list { display: flex; flex-direction: column; gap: 4px; max-height: 250px; overflow-y: auto; padding-right: 4px; }
        .c-row { display: grid; grid-template-columns: 10px 1fr auto auto; align-items: center; gap: 8px; font-size: 11px; padding: 4px 7px; background: rgba(0,240,255,0.05); border: 1px solid rgba(0,240,255,0.14); }
        .dot { width: 7px; height: 7px; border-radius: 50%; }
        .c-name { font-weight: 700; color: #eefcff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
        .c-meta { font-size: 10px; color: #96d2e0; }
        .c-st { font-size: 10px; font-weight: 800; letter-spacing: 0.5px; }
        .alert-box { background: rgba(255,71,87,0.18); border: 1px solid #ff4757; color: #ff8a80; padding: 6px 8px; font-size: 11px; font-weight: 700; margin-bottom: 8px; }
        .d-foot { margin-top: 6px; font-size: 10px; color: rgba(150,210,224,0.75); }
        @keyframes dataFlow { from { stroke-dashoffset: 48; } to { stroke-dashoffset: 0; } }
        .beam-pulse { stroke-dasharray: 12 12; animation: dataFlow 1.0s linear infinite; }
      </style>
      <div class="stage" id="stage">
        <div class="hud-frame"></div>
        <div class="top-bar">
          <span>◈ MYHOME INFRASTRUCTURE CORE // TELEMETRY HUD v4</span>
          <span class="hint">КРУТИ ЯДРО ПАЛЬЦЕМ · НАЖМИ НА УЗЕЛ ДЛЯ ДИАГНОСТИКИ</span>
        </div>

        <!-- 4 Ambient HUD Corner Panels -->
        <div class="corner-hud ch-tl">
          <div class="ch-hdr">◈ SYSTEM PULSE</div>
          <div id="hudPulse"></div>
        </div>
        <div class="corner-hud ch-tr">
          <div class="ch-hdr">CHRONO // LINK</div>
          <div class="ch-clock" id="hudClock">--:--</div>
          <div class="ch-date" id="hudDate">—</div>
          <div class="ch-wan" id="hudWan">WAN —</div>
        </div>
        <div class="corner-hud ch-bl">
          <div class="ch-hdr">◈ SUBSYSTEM MATRIX</div>
          <div class="led-grid" id="hudMatrix"></div>
        </div>
        <div class="corner-hud ch-br">
          <div class="ch-hdr">◈ MESH & LOAD</div>
          <div class="eq-bars" id="hudEq"></div>
          <div style="font-size:10.5px;color:#9ed4e0;display:flex;justify-content:space-between;" id="hudMesh"></div>
        </div>

        <svg class="link-svg" id="linkSvg"></svg>
        <div class="fx-layer" id="fxLayer"></div>

        <div class="orbit-wrap" id="orbitWrap">
          <svg class="compass-svg" viewBox="0 0 500 500" id="compassSvg">
            <circle cx="250" cy="250" r="236" fill="none" stroke="#00f0ff" stroke-width="1" stroke-dasharray="2 10"/>
            <circle cx="250" cy="250" r="224" fill="none" stroke="#00f0ff" stroke-width="1.5" stroke-dasharray="26 52"/>
          </svg>
          <div class="core-btn" id="coreBtn">
            <svg class="core-svg" viewBox="0 0 220 220" id="coreSvg">
              <defs>
                <radialGradient id="cg"><stop offset="0%" stop-color="#00f0ff" stop-opacity="0.34"/><stop offset="60%" stop-color="#00f0ff" stop-opacity="0.06"/><stop offset="100%" stop-color="#00f0ff" stop-opacity="0"/></radialGradient>
              </defs>
              <circle cx="110" cy="110" r="102" fill="url(#cg)"/>
              <g id="ringOuter" transform="rotate(0 110 110)">
                <circle cx="110" cy="110" r="96" fill="none" stroke="#00f0ff" stroke-width="2" stroke-dasharray="36 14 10 14" opacity="0.85"/>
                <circle cx="110" cy="110" r="88" fill="none" stroke="#00f0ff" stroke-width="5" stroke-dasharray="6 9" opacity="0.55"/>
              </g>
              <g id="ringInner" transform="rotate(0 110 110)">
                <circle cx="110" cy="110" r="72" fill="none" stroke="#00f0ff" stroke-width="2.5" stroke-dasharray="55 20" opacity="0.9"/>
                <circle cx="110" cy="110" r="62" fill="none" stroke="rgba(0,240,255,0.42)" stroke-width="1.2"/>
              </g>
            </svg>
            <div class="core-center">
              <div class="core-title">SYS CORE</div>
              <div class="core-status" id="coreStatus">NOMINAL</div>
              <div class="core-sub" id="coreSub">6 УЗЛОВ</div>
            </div>
          </div>
          <div id="nodesLayer"></div>
        </div>

        <div class="detail-panel pos-right" id="detailPanel">
          <div class="close-x" id="closeX">✕</div>
          <div id="detailBody"></div>
        </div>
      </div>`;

    const orbitWrap = this.shadowRoot.getElementById("orbitWrap");
    const closeX = this.shadowRoot.getElementById("closeX");

    closeX.addEventListener("click", (e) => {
      e.stopPropagation();
      this._selectNode(null);
    });

    const getCenter = () => {
      const r = orbitWrap.getBoundingClientRect();
      return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
    };

    const onDown = (e) => {
      if (e.target.closest(".detail-panel")) return;
      this._dragging = true;
      this._dragMoved = false;
      this._dragTotal = 0;
      this._downNodeId = e.target.closest(".node")?.dataset?.id || null;
      this._downCore = Boolean(e.target.closest("#coreBtn"));
      this._vel = 0;
      const c = getCenter();
      this._lastPtrAngle = Math.atan2(e.clientY - c.y, e.clientX - c.x);
    };

    const onMove = (e) => {
      if (!this._dragging) return;
      const c = getCenter();
      const a = Math.atan2(e.clientY - c.y, e.clientX - c.x);
      let d = a - this._lastPtrAngle;
      if (d > Math.PI) d -= Math.PI * 2;
      if (d < -Math.PI) d += Math.PI * 2;
      this._dragTotal += Math.abs(d);
      if (this._dragTotal > 0.045) {
        this._dragMoved = true;
        this._angle += d;
        this._vel = d;
        this._updateOrbitPositions();
      }
      this._lastPtrAngle = a;
    };

    const onUp = () => {
      if (!this._dragging) return;
      this._dragging = false;
      if (!this._dragMoved) {
        if (this._downNodeId) {
          this._selectNode(this._downNodeId);
        } else if (this._downCore && this._activeId) {
          this._selectNode(null);
        }
      } else if (Math.abs(this._vel) > 0.003) {
        this._startInertia();
      }
      this._downNodeId = null;
      this._downCore = false;
    };

    orbitWrap.addEventListener("pointerdown", onDown);
    window.addEventListener("pointermove", onMove);
    window.addEventListener("pointerup", onUp);
    window.addEventListener("pointercancel", onUp);
    window.addEventListener("resize", () => this._drawLinks());
  }

  _updateClock() {
    const cEl = this.shadowRoot?.getElementById("hudClock");
    const dEl = this.shadowRoot?.getElementById("hudDate");
    if (!cEl || !dEl) return;
    const now = new Date();
    cEl.textContent = now.toLocaleTimeString("ru-RU", { hour: "2-digit", minute: "2-digit" });
    dEl.textContent = now.toLocaleDateString("ru-RU", { weekday: "short", day: "numeric", month: "short" });
  }

  _nodeDirection(id) {
    const nodes = this._nodes();
    const idx = nodes.findIndex((n) => n.id === id);
    if (idx < 0) return "right";
    const a = this._angle + (idx * Math.PI * 2) / nodes.length;
    const cx = Math.cos(a);
    const cy = Math.sin(a);
    if (cx > 0.32) return "right";
    if (cx < -0.32) return "left";
    return cy < 0 ? "top" : "bottom";
  }

  _spawnShatterToCore() {
    const fx = this.shadowRoot.getElementById("fxLayer");
    const stage = this.shadowRoot.getElementById("stage");
    const panel = this.shadowRoot.getElementById("detailPanel");
    const core = this.shadowRoot.getElementById("coreBtn");
    const coreSvg = this.shadowRoot.getElementById("coreSvg");
    if (!fx || !stage || !panel || !core) return;

    const sr = stage.getBoundingClientRect();
    const pr = panel.getBoundingClientRect();
    const cr = core.getBoundingClientRect();
    if (pr.width < 10) return;

    const coreX = cr.left - sr.left + cr.width / 2;
    const coreY = cr.top - sr.top + cr.height / 2;
    const pCx = pr.left - sr.left + pr.width / 2;
    const pCy = pr.top - sr.top + pr.height / 2;

    const shapes = [
      "polygon(50% 0, 100% 50%, 50% 100%, 0 50%)",
      "polygon(15% 0, 100% 25%, 75% 100%, 0 70%)",
      "polygon(50% 0, 100% 100%, 0 85%)",
    ];

    const count = 54;
    for (let i = 0; i < count; i++) {
      const sh = document.createElement("div");
      sh.className = "shard";
      const sz = 7 + Math.random() * 12;
      sh.style.width = `${sz.toFixed(0)}px`;
      sh.style.height = `${sz.toFixed(0)}px`;
      sh.style.clipPath = shapes[i % shapes.length];

      const sx = pr.left - sr.left + Math.random() * pr.width;
      const sy = pr.top - sr.top + Math.random() * pr.height;
      sh.style.left = `${sx.toFixed(1)}px`;
      sh.style.top = `${sy.toFixed(1)}px`;
      fx.appendChild(sh);

      // Phase 1: explode outward from panel center; Phase 2: get sucked into core
      const outAng = Math.atan2(sy - pCy, sx - pCx) + (Math.random() - 0.5) * 0.8;
      const outDist = 28 + Math.random() * 62;
      const bx = Math.cos(outAng) * outDist;
      const by = Math.sin(outAng) * outDist;
      const dx = coreX - sx + (Math.random() - 0.5) * 26;
      const dy = coreY - sy + (Math.random() - 0.5) * 26;
      const rot1 = Math.round((Math.random() - 0.5) * 260);
      const rot2 = rot1 + Math.round((Math.random() - 0.5) * 520);
      const dur = 1150 + Math.round(Math.random() * 400);

      const anim = sh.animate(
        [
          { transform: "translate3d(0,0,0) rotate(0deg) scale(1)", opacity: 1 },
          { transform: `translate3d(${bx.toFixed(1)}px,${by.toFixed(1)}px,0) rotate(${rot1}deg) scale(1.22)`, opacity: 0.96, offset: 0.38 },
          { transform: `translate3d(${dx.toFixed(1)}px,${dy.toFixed(1)}px,0) rotate(${rot2}deg) scale(0.08)`, opacity: 0 },
        ],
        { duration: dur, easing: "cubic-bezier(.22,.08,.25,1)", fill: "forwards" }
      );
      anim.onfinish = () => sh.remove();
    }

    if (coreSvg) {
      setTimeout(() => {
        coreSvg.classList.remove("absorb");
        void coreSvg.offsetWidth;
        coreSvg.classList.add("absorb");
      }, 720);
    }
  }

  _startInertia() {
    if (this._raf) cancelAnimationFrame(this._raf);
    const step = () => {
      this._angle += this._vel;
      this._vel *= 0.92;
      this._updateOrbitPositions();
      if (Math.abs(this._vel) > 0.0008 && !this._dragging) {
        this._raf = requestAnimationFrame(step);
      } else {
        this._raf = null;
      }
    };
    this._raf = requestAnimationFrame(step);
  }

  _selectNode(id) {
    const stage = this.shadowRoot.getElementById("stage");
    const panel = this.shadowRoot.getElementById("detailPanel");
    const body = this.shadowRoot.getElementById("detailBody");
    const prevId = this._activeId;
    const prevDir = this._activeDir;

    const openNew = (targetId) => {
      const dir = this._nodeDirection(targetId);
      this._activeId = targetId;
      this._activeDir = dir;
      stage.className = `stage expanded dir-${dir}`;
      body.innerHTML = this._detailHtml(targetId);
      panel.className = `detail-panel pos-${dir} visible anim-in-${dir} sheen`;
      this._updateData();
      this._updateOrbitPositions();
      setTimeout(() => this._drawLinks(), 260);
      setTimeout(() => this._drawLinks(), 980);
    };

    if (prevId) {
      // Shatter + flip back toward core
      this._spawnShatterToCore();
      panel.className = `detail-panel pos-${prevDir} anim-out-${prevDir}`;
      if (prevId === id || !id) {
        this._activeId = null;
        this._activeDir = null;
        stage.className = "stage";
        this._updateData();
        setTimeout(() => {
          if (!this._activeId) panel.className = "detail-panel pos-right";
          this._drawLinks();
        }, 700);
        setTimeout(() => this._drawLinks(), 1020);
        return;
      }
      setTimeout(() => openNew(id), 520);
    } else if (id) {
      openNew(id);
    }
  }

  _updateOrbitPositions() {
    const nodesLayer = this.shadowRoot.getElementById("nodesLayer");
    if (!nodesLayer) return;
    const deg = (this._angle * 180) / Math.PI;
    const rOut = this.shadowRoot.getElementById("ringOuter");
    const rIn = this.shadowRoot.getElementById("ringInner");
    const comp = this.shadowRoot.getElementById("compassSvg");
    if (rOut) rOut.setAttribute("transform", `rotate(${deg.toFixed(1)} 110 110)`);
    if (rIn) rIn.setAttribute("transform", `rotate(${(-deg * 1.4).toFixed(1)} 110 110)`);
    if (comp) comp.style.transform = `translate(-50%, -50%) rotate(${(deg * 0.35).toFixed(1)}deg)`;

    const rx = 216;
    const ry = 190;
    const els = nodesLayer.querySelectorAll(".node");
    const n = els.length || 6;
    els.forEach((el, i) => {
      const a = this._angle + (i * Math.PI * 2) / n;
      const x = Math.cos(a) * rx;
      const y = Math.sin(a) * ry;
      const depth = 0.88 + 0.16 * ((Math.sin(a) + 1) / 2);
      const isAct = el.dataset.id === this._activeId;
      const sc = isAct ? 1.08 : depth;
      el.style.transform = `translate(-50%, -50%) translate3d(${x.toFixed(1)}px, ${y.toFixed(1)}px, 0) scale(${sc.toFixed(3)})`;
      el.style.zIndex = isAct ? "12" : String(Math.round(depth * 10));
    });
    this._drawLinks();
  }

  _drawLinks() {
    const svg = this.shadowRoot.getElementById("linkSvg");
    const stage = this.shadowRoot.getElementById("stage");
    const core = this.shadowRoot.getElementById("coreBtn");
    const panel = this.shadowRoot.getElementById("detailPanel");
    if (!svg || !stage || !core) return;

    const sr = stage.getBoundingClientRect();
    const cr = core.getBoundingClientRect();
    const cx = cr.left - sr.left + cr.width / 2;
    const cy = cr.top - sr.top + cr.height / 2;

    let lines = "";
    const els = this.shadowRoot.querySelectorAll(".node");
    els.forEach((el) => {
      const nr = el.getBoundingClientRect();
      const nx = nr.left - sr.left + nr.width / 2;
      const ny = nr.top - sr.top + nr.height / 2;
      const isAlert = el.classList.contains("alert");
      const col = isAlert ? "rgba(255,71,87,0.55)" : "rgba(0,240,255,0.26)";
      lines += `<line x1="${cx.toFixed(0)}" y1="${cy.toFixed(0)}" x2="${nx.toFixed(0)}" y2="${ny.toFixed(0)}" stroke="${col}" stroke-width="1.2" stroke-dasharray="4 4"/>`;
    });

    if (this._activeId && panel && this._activeDir) {
      const pr = panel.getBoundingClientRect();
      let px = pr.left - sr.left;
      let py = pr.top - sr.top + pr.height * 0.45;
      let pathD = "";
      if (this._activeDir === "right") {
        px = pr.left - sr.left;
        const midX = cx + (px - cx) * 0.52;
        pathD = `M ${cx.toFixed(0)} ${cy.toFixed(0)} L ${(midX - 20).toFixed(0)} ${cy.toFixed(0)} L ${(midX + 12).toFixed(0)} ${py.toFixed(0)} L ${px.toFixed(0)} ${py.toFixed(0)}`;
      } else if (this._activeDir === "left") {
        px = pr.right - sr.left;
        const midX = cx + (px - cx) * 0.52;
        pathD = `M ${cx.toFixed(0)} ${cy.toFixed(0)} L ${(midX + 20).toFixed(0)} ${cy.toFixed(0)} L ${(midX - 12).toFixed(0)} ${py.toFixed(0)} L ${px.toFixed(0)} ${py.toFixed(0)}`;
      } else if (this._activeDir === "top") {
        px = pr.left - sr.left + pr.width * 0.5;
        py = pr.bottom - sr.top;
        const midY = cy + (py - cy) * 0.5;
        pathD = `M ${cx.toFixed(0)} ${cy.toFixed(0)} L ${cx.toFixed(0)} ${(midY + 12).toFixed(0)} L ${px.toFixed(0)} ${(midY - 12).toFixed(0)} L ${px.toFixed(0)} ${py.toFixed(0)}`;
      } else {
        px = pr.left - sr.left + pr.width * 0.5;
        py = pr.top - sr.top;
        const midY = cy + (py - cy) * 0.5;
        pathD = `M ${cx.toFixed(0)} ${cy.toFixed(0)} L ${cx.toFixed(0)} ${(midY - 12).toFixed(0)} L ${px.toFixed(0)} ${(midY + 12).toFixed(0)} L ${px.toFixed(0)} ${py.toFixed(0)}`;
      }
      lines += `
        <path d="${pathD}" fill="none" stroke="rgba(0,240,255,0.34)" stroke-width="4.2"/>
        <path class="beam-pulse" d="${pathD}" fill="none" stroke="#00f0ff" stroke-width="2.2" filter="drop-shadow(0 0 7px #00f0ff)"/>
        <circle cx="${px.toFixed(0)}" cy="${py.toFixed(0)}" r="5" fill="#69f0ae" filter="drop-shadow(0 0 8px #69f0ae)"/>`;
    }

    svg.innerHTML = lines;
  }

  _updateAmbientHud(nodes) {
    const cpu = parseFloat(this._s("sensor.homepc_minipc_homepc_cpu", "0")) || 0;
    const ram = parseFloat(this._s("sensor.homepc_minipc_homepc_ram", "0")) || 0;
    const disk = parseFloat(this._s("sensor.homepc_minipc_homepc_disk", "0")) || 0;
    const nasV = parseFloat(this._s("sensor.asustor_nas_myhomenas_volume1_zaniato", "0")) || 0;
    const up = this._s("sensor.homepc_minipc_homepc_aptaim", "—");
    const dl = this._num("sensor.homepc_minipc_internet_download", 0);
    const ul = this._num("sensor.homepc_minipc_internet_upload", 0);
    const wPing = this._num("sensor.homepc_minipc_internet_ping_1_1_1_1", 0);
    const wfPing = this._num("sensor.homepc_minipc_wi_fi_zaderzhka", 0);
    const devs = this._s("sensor.expertwifi_ebg15_connected_devices", "—");

    const pulse = this.shadowRoot.getElementById("hudPulse");
    if (pulse) {
      const mk = (l, v) => `<div class="ch-mini-bar"><span>${l}</span><div class="ch-mini-track"><div class="ch-mini-fill" style="width:${Math.min(100, v)}%"></div></div><span>${Math.round(v)}%</span></div>`;
      pulse.innerHTML = mk("CPU", cpu) + mk("RAM", ram) + mk("HDD", disk) + mk("NAS", nasV) + `<div style="font-size:9.5px;color:#69f0ae;margin-top:4px;">UPTIME: ${up}</div>`;
    }

    const wan = this.shadowRoot.getElementById("hudWan");
    if (wan) wan.textContent = `↓${dl} / ↑${ul} Мбит · ${wPing}ms`;

    const mat = this.shadowRoot.getElementById("hudMatrix");
    if (mat) {
      mat.innerHTML = nodes.map((n) => {
        const c = n.status === "alert" ? "#ff4757" : n.status === "warn" ? "#ffbe2e" : "#69f0ae";
        return `<div class="led-item"><span class="led-dot" style="background:${c};box-shadow:0 0 6px ${c};"></span><span>${n.short}</span></div>`;
      }).join("");
    }

    const eq = this.shadowRoot.getElementById("hudEq");
    if (eq) {
      const vals = [Math.max(15, cpu), Math.max(18, ram), Math.max(15, disk), Math.max(20, nasV), Math.min(100, (parseFloat(wfPing) || 10) * 2), Math.min(100, (parseFloat(wPing) || 20) * 1.4), 75, 62];
      eq.innerHTML = vals.map((h) => `<div class="eq-b" style="height:${Math.max(14, Math.min(100, Math.round(h)))}%"></div>`).join("");
    }

    const mesh = this.shadowRoot.getElementById("hudMesh");
    if (mesh) mesh.innerHTML = `<span>${devs} устр. · AiMesh</span><span style="color:#00f0ff">Wi-Fi ${wfPing}ms</span>`;
  }

  _updateData() {
    if (!this._hass) return;
    const nodes = this._nodes();
    const layer = this.shadowRoot.getElementById("nodesLayer");
    if (!layer) return;

    const alerts = nodes.filter((n) => n.status === "alert").length;
    const cSt = this.shadowRoot.getElementById("coreStatus");
    const cSub = this.shadowRoot.getElementById("coreSub");
    if (cSt) {
      cSt.textContent = alerts > 0 ? `ALERT (${alerts})` : "NOMINAL";
      cSt.style.color = alerts > 0 ? "#ff4757" : "#00f0ff";
    }
    if (cSub) {
      cSub.textContent = `${this._s("sensor.homepc_minipc_homepc_docker_konteinery", "—")} DOC · ${this._s("sensor.homepc_minipc_gate_ai_kamery_onlain", "—")} CAM`;
    }

    if (layer.children.length !== nodes.length) {
      layer.innerHTML = "";
      nodes.forEach((n) => {
        const el = document.createElement("div");
        el.className = "node";
        el.dataset.id = n.id;
        layer.appendChild(el);
      });
    }

    nodes.forEach((n, i) => {
      const el = layer.children[i];
      const cls = `node ${n.status} ${this._activeId === n.id ? "active" : ""}`;
      if (el.className !== cls) el.className = cls;
      const sig = `${n.title}|${n.badge}|${n.sub}`;
      if (el.dataset.sig !== sig) {
        el.dataset.sig = sig;
        el.innerHTML = `
          <div class="n-hdr">
            <svg class="n-ico" viewBox="0 0 24 24"><path d="${n.icon}"/></svg>
            <span class="n-name">${n.title}</span>
            <span class="n-badge">${n.badge}</span>
          </div>
          <div class="n-sub">${n.sub}</div>`;
      }
    });

    this._updateAmbientHud(nodes);

    if (this._activeId) {
      const body = this.shadowRoot.getElementById("detailBody");
      if (body) body.innerHTML = this._detailHtml(this._activeId);
    }
    this._updateOrbitPositions();
  }
}

if (!customElements.get("cyber-core-card")) {
  customElements.define("cyber-core-card", CyberCoreCard);
}
window.customCards = window.customCards || [];
window.customCards.push({
  type: "cyber-core-card",
  name: "Cyber Core 3D HUD",
  description: "Interactive rotatable 3D cyber HUD core for read-only infrastructure monitoring",
});
