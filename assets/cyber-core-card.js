/* Cyber Core 3D HUD Card for Home Assistant (Read-Only Infrastructure Monitor) */
class CyberCoreCard extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: "open" });
    this._hass = null;
    this._angle = -Math.PI / 6;
    this._vel = 0;
    this._dragging = false;
    this._dragMoved = false;
    this._lastPtrAngle = 0;
    this._activeId = null;
    this._raf = null;
    this._rendered = false;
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
        title: "HOME PC",
        sub: `CPU ${cpu}% · RAM ${ram}%`,
        badge: `${disk}% HDD`,
        status: parseFloat(cpu) > 85 || parseFloat(ram) > 90 ? "warn" : "ok",
        icon: "M4 6h16v10H4V6zm2 2v6h12V8H6zm-3 10h18v2H3v-2z",
      },
      {
        id: "docker",
        title: "DOCKER",
        sub: `Контейнеры`,
        badge: dockerRun,
        status: dockerProb ? "alert" : "ok",
        icon: "M3 13h3v-3H3v3zm4 0h3v-3H7v3zm4 0h3v-3h-3v3zm-4-4h3V6H7v3zm4 0h3V6h-3v3zm4 4h3v-3h-3v3zm5-1c-.8-.6-2-.7-3-.4-.2-1-.9-1.9-1.8-2.4l-.4-.2-.2.4c-.4.9-.5 2.1-.1 3.1-.5.3-1.5.7-2.8.7H2c-.2 2.4.7 5.2 2.5 6.8 1.5 1.3 3.7 1.9 6.2 1.9 5.3 0 9.4-2.5 11.3-7.4.7 0 2.3 0 3.1-1.6l.1-.3-.2-.6z",
      },
      {
        id: "nas",
        title: "NAS",
        sub: `RAID ${this._s("sensor.asustor_nas_myhomenas_status_raid_volume1", "—")}`,
        badge: `${nasVol}%`,
        status: nasOffline || nasRaidProb ? "alert" : "ok",
        icon: "M4 4h16v6H4V4zm0 10h16v6H4v-6zm2-8v2h2V6H6zm0 10v2h2v-2H6zm10-9h2v1h-2V7zm0 10h2v1h-2v-1z",
      },
      {
        id: "network",
        title: "СЕТЬ",
        sub: `↓${dl} Мбит · Wi-Fi ${wifiPing}ms`,
        badge: wanOff ? "OFF" : "WAN OK",
        status: wanOff ? "alert" : parseFloat(wifiPing) > 60 ? "warn" : "ok",
        icon: "M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10 10-4.5 10-10S17.5 2 12 2zm0 3c2.5 0 4.8 1 6.4 2.6l-1.4 1.4A7 7 0 0 0 7 9L5.6 7.6A9 9 0 0 1 12 5zm0 4c1.6 0 3.1.6 4.2 1.8l-1.4 1.4a4 4 0 0 0-5.6 0L7.8 10.8A6 6 0 0 1 12 9zm0 4a2 2 0 1 1 0 4 2 2 0 0 1 0-4z",
      },
      {
        id: "immich",
        title: "IMMICH",
        sub: `${immichFiles} фото`,
        badge: immichOff ? "СБОЙ" : "B2+G OK",
        status: immichOff ? "alert" : "ok",
        icon: "M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-1 14H6l3.5-4.5 2.5 3 3.5-4.5L18 17z",
      },
      {
        id: "cameras",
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
        <div class="m-bar-track"><div class="m-bar-fill" style="width:${p}%;background:linear-gradient(90deg,${col}88,${col});box-shadow:0 0 8px ${col}99;"></div></div>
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
      const temp = this._s("sensor.homepc_minipc_homepc_cpu_temperatura", "");
      return `
        <div class="d-title">HOME PC // MINIPC HOST <span class="ro-tag">READ-ONLY</span></div>
        ${this._bar("ЗАГРУЗКА CPU", cpu, `${cpu}%`)}
        ${this._bar("ОПЕРАТИВНАЯ ПАМЯТЬ", ram, `${ramUsed} / ${ramTot} ГБ (${ram}%)`)}
        ${this._bar("СИСТЕМНЫЙ ДИСК /", disk, `${diskUsed} / ${diskTot} ГБ (своб. ${diskFree} ГБ)`)}
        <div class="kv-grid">
          ${this._kv("LOAD AVERAGE", `${l1} / ${l5} / ${l15}`)}
          ${this._kv("АПТАЙМ", up, "#69f0ae")}
          ${temp && temp !== "—" ? this._kv("ТЕМПЕРАТУРА CPU", `${temp} °C`, parseFloat(temp) > 75 ? "#ff4757" : "#00f0ff") : ""}
          ${this._kv("IP ХОСТА", "192.168.0.231")}
        </div>`;
    }

    if (id === "docker") {
      const run = this._s("sensor.homepc_minipc_homepc_docker_konteinery", "—");
      const down = this._a("sensor.homepc_minipc_homepc_docker_konteinery", "down_list", []) || [];
      const unh = this._a("sensor.homepc_minipc_homepc_docker_konteinery", "unhealthy_list", []) || [];
      const conts = this._a("sensor.homepc_minipc_homepc_docker_konteinery", "containers", []) || [];
      const rows = conts.slice(0, 14).map((c) => {
        const ok = c.state === "running" && !c.unhealthy;
        const col = ok ? "#69f0ae" : "#ff4757";
        return `<div class="c-row"><span class="dot" style="background:${col};box-shadow:0 0 6px ${col};"></span><span class="c-name">${c.name}</span><span class="c-meta">${c.mem || "—"}</span><span class="c-st" style="color:${col}">${c.unhealthy ? "UNHEALTHY" : c.state.toUpperCase()}</span></div>`;
      }).join("");
      return `
        <div class="d-title">DOCKER ENGINE // ${run} <span class="ro-tag">READ-ONLY</span></div>
        ${down.length ? `<div class="alert-box">🚨 Остановлены: ${down.join(", ")}</div>` : ""}
        ${unh.length ? `<div class="alert-box">⚠️ Unhealthy: ${unh.join(", ")}</div>` : ""}
        <div class="c-list">${rows || "<div class='kv-k'>Нет данных</div>"}</div>
        <div class="d-foot">Показаны топ-14 по памяти (всего ${conts.length}). Управление отключено.</div>`;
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
        ${this._bar("NAS CPU / RAM", ramU, `CPU ${cpuU}% · RAM ${ramU}%`)}
        <div class="kv-grid">
          ${this._kv("СТАТУС RAID", raid.toUpperCase(), raid === "healthy" ? "#69f0ae" : "#ff4757")}
          ${this._kv("DISK0 (HGST)", `${d0} °C`, parseFloat(d0) > 50 ? "#ff4757" : "#00f0ff")}
          ${this._kv("DISK1 (WD PURPLE)", `${d1} °C`, parseFloat(d1) > 50 ? "#ff4757" : "#00f0ff")}
          ${this._kv("CPU TEMP / FAN", `${cpuT} °C · ${fan} RPM`, parseFloat(cpuT) > 72 ? "#ffbe2e" : "#00f0ff")}
          ${this._kv("АПТАЙМ", up, "#69f0ae")}
          ${this._kv("ADM", adm)}
        </div>`;
    }

    if (id === "network") {
      const wanOk = this._s("binary_sensor.expertwifi_ebg15_internet") === "on";
      const dl = this._num("sensor.homepc_minipc_internet_download", 1);
      const ul = this._num("sensor.homepc_minipc_internet_upload", 1);
      const spTime = this._a("sensor.homepc_minipc_internet_download", "measured_at", "—");
      const wanDown = this._num("sensor.expertwifi_ebg15_wan_download_speed", 2);
      const wanUp = this._num("sensor.expertwifi_ebg15_wan_upload_speed", 2);
      const wanPing = this._num("sensor.homepc_minipc_internet_ping_1_1_1_1", 1);
      const wanLoss = this._a("sensor.homepc_minipc_internet_ping_1_1_1_1", "loss_pct", 0);
      const wifiPing = this._num("sensor.homepc_minipc_wi_fi_zaderzhka", 1);
      const wifiJit = this._a("sensor.homepc_minipc_wi_fi_zaderzhka", "jitter_ms", 0);
      const wifiTgt = this._a("sensor.homepc_minipc_wi_fi_zaderzhka", "target", "Wi-Fi");
      const devs = this._s("sensor.expertwifi_ebg15_connected_devices", "—");
      const n1 = this._s("binary_sensor.gostinaia_zenwifi_xd5_connected") === "on";
      const n2 = this._s("binary_sensor.pristroika_zenwifi_xd5_connected") === "on";
      const n3 = this._s("binary_sensor.zenwifi_xd5_connected") === "on";
      const qb = this._s("sensor.kladovka_qbittorrent_192_168_0_231_status", "—");
      return `
        <div class="d-title">СЕТЬ // EXPERTWIFI EBG15 <span class="ro-tag">${wanOk ? "WAN ONLINE" : "WAN DOWN"}</span></div>
        <div class="speed-strip">
          <div class="sp-box"><div class="sp-lbl">DOWNLOAD (КАНАЛ)</div><div class="sp-val">↓ ${dl} <span>Мбит/с</span></div></div>
          <div class="sp-box"><div class="sp-lbl">UPLOAD (КАНАЛ)</div><div class="sp-val">↑ ${ul} <span>Мбит/с</span></div></div>
        </div>
        <div class="kv-grid">
          ${this._kv("ТЕКУЩИЙ ТРАФИК WAN", `↓ ${wanDown} / ↑ ${wanUp} МБ/с`)}
          ${this._kv("ПИНГ ИНТЕРНЕТ (1.1.1.1)", `${wanPing} мс (loss ${wanLoss}%)`, parseFloat(wanPing) > 80 ? "#ffbe2e" : "#69f0ae")}
          ${this._kv(`ЗАДЕРЖКА WI-FI (${wifiTgt})`, `${wifiPing} мс · jitter ${wifiJit}`, parseFloat(wifiPing) > 45 ? "#ffbe2e" : "#00f0ff")}
          ${this._kv("ЗАМЕР SPEEDTEST", spTime)}
          ${this._kv("КЛИЕНТЫ / AIMESH", `${devs} устр. · ${[n1, n2, n3].filter(Boolean).length}/3 узлов`, n1 && n2 && n3 ? "#69f0ae" : "#ffbe2e")}
          ${this._kv("QBITTORRENT", qb.toUpperCase())}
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
          background:
            radial-gradient(circle at 50% 50%, rgba(0,240,255,0.11) 0%, rgba(2,12,24,0.96) 58%, #01050b 100%),
            repeating-linear-gradient(0deg, rgba(0,240,255,0.035) 0 1px, transparent 1px 44px),
            repeating-linear-gradient(90deg, rgba(0,240,255,0.035) 0 1px, transparent 1px 44px);
          background-color: #020812;
          overflow: hidden;
        }
        .hud-frame {
          position: absolute; inset: 12px; pointer-events: none;
          border: 1px solid rgba(0,240,255,0.18);
          clip-path: polygon(0 18px, 18px 0, calc(100% - 18px) 0, 100% 18px, 100% calc(100% - 18px), calc(100% - 18px) 100%, 18px 100%, 0 calc(100% - 18px));
        }
        .top-bar {
          position: absolute; top: 18px; left: 28px; right: 28px; display: flex; justify-content: space-between; align-items: center;
          pointer-events: none; z-index: 5; color: #00f0ff; font-size: 11px; letter-spacing: 1.6px; text-transform: uppercase;
        }
        .top-bar .hint { color: rgba(128,235,255,0.68); font-size: 10.5px; letter-spacing: 0.8px; }
        .link-svg { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 3; }
        .orbit-wrap {
          position: absolute; left: 50%; top: 52%; width: 560px; height: 560px;
          transform: translate(-50%, -50%);
          transition: left 0.55s cubic-bezier(.22,1,.36,1), transform 0.55s cubic-bezier(.22,1,.36,1);
          z-index: 4;
        }
        .stage.expanded .orbit-wrap { left: 28%; transform: translate(-50%, -50%) scale(0.90); }
        .core-btn {
          position: absolute; left: 50%; top: 50%; width: 210px; height: 210px;
          transform: translate(-50%, -50%); cursor: grab; z-index: 6;
          display: flex; align-items: center; justify-content: center;
        }
        .core-btn:active { cursor: grabbing; }
        .core-svg { width: 210px; height: 210px; overflow: visible; filter: drop-shadow(0 0 14px rgba(0,240,255,0.45)); }
        .core-center {
          position: absolute; text-align: center; pointer-events: none;
        }
        .core-title { font-size: 11px; letter-spacing: 2px; color: #80e5ff; font-weight: 700; }
        .core-status { font-size: 16px; font-weight: 800; color: #00f0ff; text-shadow: 0 0 12px rgba(0,240,255,0.8); margin: 2px 0; }
        .core-sub { font-size: 10px; color: #9ed4e0; letter-spacing: 0.7px; }
        .node {
          position: absolute; left: 50%; top: 50%; width: 146px;
          padding: 8px 10px; cursor: pointer;
          background: rgba(3, 18, 34, 0.86);
          border: 1px solid rgba(0, 240, 255, 0.55);
          clip-path: polygon(10px 0, 100% 0, 100% calc(100% - 10px), calc(100% - 10px) 100%, 0 100%, 0 10px);
          box-shadow: inset 0 0 14px rgba(0,240,255,0.14), 0 0 14px rgba(0,240,255,0.22);
          transition: border-color 0.25s, box-shadow 0.25s, background 0.25s, opacity 0.35s;
          will-change: transform;
        }
        .node:hover { background: rgba(0, 42, 68, 0.92); border-color: #00f0ff; box-shadow: inset 0 0 18px rgba(0,240,255,0.28), 0 0 22px rgba(0,240,255,0.55); }
        .node.active { border-color: #69f0ae; background: rgba(0, 56, 72, 0.96); box-shadow: inset 0 0 20px rgba(105,240,174,0.32), 0 0 26px rgba(0,240,255,0.75); }
        .node.alert { border-color: #ff4757; box-shadow: inset 0 0 16px rgba(255,71,87,0.28), 0 0 20px rgba(255,71,87,0.65); }
        .node.warn { border-color: #ffbe2e; box-shadow: inset 0 0 14px rgba(255,190,46,0.22), 0 0 18px rgba(255,190,46,0.5); }
        .n-hdr { display: flex; align-items: center; justify-content: space-between; gap: 6px; margin-bottom: 3px; }
        .n-ico { width: 16px; height: 16px; fill: #00f0ff; flex-shrink: 0; }
        .node.alert .n-ico { fill: #ff4757; }
        .n-name { font-size: 11px; font-weight: 800; letter-spacing: 1px; color: #e8fcff; flex: 1; }
        .n-badge { font-size: 10px; font-weight: 800; color: #00f0ff; background: rgba(0,240,255,0.14); padding: 1px 5px; border-radius: 3px; }
        .node.alert .n-badge { color: #ff6b81; background: rgba(255,71,87,0.2); }
        .n-sub { font-size: 10px; color: #8ecad8; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

        .detail-panel {
          position: absolute; right: 34px; top: 52%; width: 43%; max-width: 530px; min-width: 340px;
          transform: translate(60px, -50%) scale(0.92); opacity: 0; pointer-events: none;
          transition: transform 0.48s cubic-bezier(.22,1,.36,1), opacity 0.35s ease;
          background: rgba(3, 16, 30, 0.93);
          border: 1.5px solid #00f0ff;
          clip-path: polygon(18px 0, 100% 0, 100% calc(100% - 18px), calc(100% - 18px) 100%, 0 100%, 0 18px);
          box-shadow: inset 0 0 28px rgba(0,240,255,0.14), 0 0 34px rgba(0,240,255,0.28);
          padding: 16px 18px; z-index: 8; color: #dffaff;
        }
        .stage.expanded .detail-panel { transform: translate(0, -50%) scale(1); opacity: 1; pointer-events: auto; }
        .close-x {
          position: absolute; top: 10px; right: 12px; width: 26px; height: 26px; cursor: pointer;
          border: 1px solid rgba(0,240,255,0.45); background: rgba(0,240,255,0.08); color: #00f0ff;
          display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: 700;
        }
        .close-x:hover { background: rgba(255,71,87,0.25); border-color: #ff4757; color: #fff; }
        .d-title { font-size: 13px; font-weight: 800; letter-spacing: 1.2px; color: #00f0ff; margin-bottom: 12px; padding-right: 32px; display: flex; align-items: center; gap: 8px; }
        .ro-tag { font-size: 9px; padding: 2px 6px; border: 1px solid rgba(105,240,174,0.6); color: #69f0ae; letter-spacing: 0.8px; }
        .m-bar-wrap { margin-bottom: 10px; }
        .m-bar-hdr { display: flex; justify-content: space-between; font-size: 11px; font-weight: 700; color: #9ed4e0; margin-bottom: 4px; }
        .m-bar-track { height: 7px; background: rgba(0,240,255,0.12); border: 1px solid rgba(0,240,255,0.25); overflow: hidden; }
        .m-bar-fill { height: 100%; transition: width 0.6s ease; }
        .kv-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 10px; }
        .kv { background: rgba(0,240,255,0.05); border-left: 2px solid rgba(0,240,255,0.55); padding: 6px 8px; }
        .kv-k { display: block; font-size: 9.5px; color: #7cb8c9; letter-spacing: 0.7px; margin-bottom: 2px; }
        .kv-v { font-size: 12.5px; font-weight: 800; }
        .speed-strip { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 10px; }
        .sp-box { background: rgba(0,240,255,0.08); border: 1px solid rgba(0,240,255,0.32); padding: 8px 10px; }
        .sp-lbl { font-size: 9.5px; color: #7cb8c9; letter-spacing: 0.8px; }
        .sp-val { font-size: 20px; font-weight: 800; color: #00f0ff; margin-top: 2px; }
        .sp-val span { font-size: 11px; color: #9ed4e0; font-weight: 600; }
        .c-list { display: flex; flex-direction: column; gap: 5px; max-height: 310px; overflow-y: auto; padding-right: 4px; }
        .c-row { display: grid; grid-template-columns: 10px 1fr auto auto; align-items: center; gap: 8px; font-size: 11.5px; padding: 4px 7px; background: rgba(0,240,255,0.04); border: 1px solid rgba(0,240,255,0.12); }
        .dot { width: 7px; height: 7px; border-radius: 50%; }
        .c-name { font-weight: 700; color: #e8fcff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
        .c-meta { font-size: 10.5px; color: #8ecad8; }
        .c-st { font-size: 10px; font-weight: 800; letter-spacing: 0.5px; }
        .alert-box { background: rgba(255,71,87,0.18); border: 1px solid #ff4757; color: #ff8a80; padding: 6px 8px; font-size: 11px; font-weight: 700; margin-bottom: 8px; }
        .d-foot { margin-top: 8px; font-size: 10px; color: rgba(142,202,216,0.7); }
        @keyframes dataFlow { from { stroke-dashoffset: 48; } to { stroke-dashoffset: 0; } }
        .beam-pulse { stroke-dasharray: 12 12; animation: dataFlow 1.1s linear infinite; }
      </style>
      <div class="stage" id="stage">
        <div class="hud-frame"></div>
        <div class="top-bar">
          <span>◈ MYHOME INFRASTRUCTURE CORE // TELEMETRY HUD v2</span>
          <span class="hint">КРУТИ ЯДРО ПАЛЬЦЕМ · НАЖМИ НА УЗЕЛ ДЛЯ ДИАГНОСТИКИ</span>
        </div>
        <svg class="link-svg" id="linkSvg"></svg>
        <div class="orbit-wrap" id="orbitWrap">
          <div class="core-btn" id="coreBtn">
            <svg class="core-svg" viewBox="0 0 220 220" id="coreSvg">
              <defs>
                <radialGradient id="cg"><stop offset="0%" stop-color="#00f0ff" stop-opacity="0.32"/><stop offset="60%" stop-color="#00f0ff" stop-opacity="0.06"/><stop offset="100%" stop-color="#00f0ff" stop-opacity="0"/></radialGradient>
              </defs>
              <circle cx="110" cy="110" r="102" fill="url(#cg)"/>
              <g id="ringOuter" transform="rotate(0 110 110)">
                <circle cx="110" cy="110" r="96" fill="none" stroke="#00f0ff" stroke-width="2" stroke-dasharray="36 14 10 14" opacity="0.85"/>
                <circle cx="110" cy="110" r="88" fill="none" stroke="#00f0ff" stroke-width="5" stroke-dasharray="6 9" opacity="0.55"/>
              </g>
              <g id="ringInner" transform="rotate(0 110 110)">
                <circle cx="110" cy="110" r="72" fill="none" stroke="#00f0ff" stroke-width="2.5" stroke-dasharray="55 20" opacity="0.9"/>
                <circle cx="110" cy="110" r="62" fill="none" stroke="rgba(0,240,255,0.4)" stroke-width="1.2"/>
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
        <div class="detail-panel" id="detailPanel">
          <div class="close-x" id="closeX">✕</div>
          <div id="detailBody"></div>
        </div>
      </div>`;

    const orbitWrap = this.shadowRoot.getElementById("orbitWrap");
    const closeX = this.shadowRoot.getElementById("closeX");
    const coreBtn = this.shadowRoot.getElementById("coreBtn");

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
    this._activeId = this._activeId === id ? null : id;
    const stage = this.shadowRoot.getElementById("stage");
    stage.classList.toggle("expanded", Boolean(this._activeId));
    this._updateData();
    this._updateOrbitPositions();
    setTimeout(() => this._drawLinks(), 120);
    setTimeout(() => this._drawLinks(), 560);
  }

  _updateOrbitPositions() {
    const nodesLayer = this.shadowRoot.getElementById("nodesLayer");
    if (!nodesLayer) return;
    const deg = (this._angle * 180) / Math.PI;
    const rOut = this.shadowRoot.getElementById("ringOuter");
    const rIn = this.shadowRoot.getElementById("ringInner");
    if (rOut) rOut.setAttribute("transform", `rotate(${deg.toFixed(1)} 110 110)`);
    if (rIn) rIn.setAttribute("transform", `rotate(${(-deg * 1.4).toFixed(1)} 110 110)`);

    const rx = 218;
    const ry = 192;
    const els = nodesLayer.querySelectorAll(".node");
    const n = els.length || 6;
    els.forEach((el, i) => {
      const a = this._angle + (i * Math.PI * 2) / n;
      const x = Math.cos(a) * rx;
      const y = Math.sin(a) * ry;
      // 3D depth effect: front (bottom) slightly larger, back (top) slightly smaller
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
      const col = isAlert ? "rgba(255,71,87,0.55)" : "rgba(0,240,255,0.28)";
      lines += `<line x1="${cx.toFixed(0)}" y1="${cy.toFixed(0)}" x2="${nx.toFixed(0)}" y2="${ny.toFixed(0)}" stroke="${col}" stroke-width="1.2" stroke-dasharray="4 4"/>`;
    });

    if (this._activeId && panel) {
      const pr = panel.getBoundingClientRect();
      const px = pr.left - sr.left;
      const py = pr.top - sr.top + pr.height * 0.42;
      const midX = cx + (px - cx) * 0.52;
      const pathD = `M ${cx.toFixed(0)} ${cy.toFixed(0)} L ${(midX - 24).toFixed(0)} ${cy.toFixed(0)} L ${(midX + 12).toFixed(0)} ${py.toFixed(0)} L ${px.toFixed(0)} ${py.toFixed(0)}`;
      lines += `
        <path d="${pathD}" fill="none" stroke="rgba(0,240,255,0.35)" stroke-width="4"/>
        <path class="beam-pulse" d="${pathD}" fill="none" stroke="#00f0ff" stroke-width="2.2" filter="drop-shadow(0 0 6px #00f0ff)"/>
        <circle cx="${px.toFixed(0)}" cy="${py.toFixed(0)}" r="5" fill="#69f0ae" filter="drop-shadow(0 0 8px #69f0ae)"/>`;
    }

    svg.innerHTML = lines;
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
