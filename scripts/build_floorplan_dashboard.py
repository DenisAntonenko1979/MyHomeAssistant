import json
from pathlib import Path

KEYFRAMES_COMMON = """
@keyframes fpAmberPulse {
  0%, 100% { box-shadow: 0 0 8px rgba(255,170,0,0.60), 0 0 0 0 rgba(255,196,0,0.55); transform: scale(1); }
  50% { box-shadow: 0 0 24px rgba(255,185,0,1), 0 0 0 6px rgba(255,196,0,0); transform: scale(1.08); }
}
@keyframes fpCyanPulse {
  0%, 100% { box-shadow: 0 0 8px rgba(0,229,255,0.60), 0 0 0 0 rgba(0,229,255,0.55); transform: scale(1); }
  50% { box-shadow: 0 0 24px rgba(0,229,255,1), 0 0 0 6px rgba(0,229,255,0); transform: scale(1.08); }
}
@keyframes fpPurplePulse {
  0%, 100% { box-shadow: 0 0 8px rgba(186,104,200,0.65); transform: scale(1); }
  50% { box-shadow: 0 0 24px rgba(206,147,216,1); transform: scale(1.08); }
}
@keyframes fpAlertPulse {
  0%, 100% { box-shadow: 0 0 10px rgba(255,82,82,0.75); transform: scale(1); }
  50% { box-shadow: 0 0 26px rgba(255,82,82,1); transform: scale(1.10); }
}
"""

# Base template WITHOUT state array (prevents state-array collision in button-card!)
button_card_templates = {
    "fp_base": {
        "show_name": False,
        "show_state": False,
        "show_label": False,
        "tap_action": {"action": "toggle"},
        "hold_action": {"action": "more-info"},
        "extra_styles": KEYFRAMES_COMMON,
        "styles": {
            "card": [
                {"width": "37px"},
                {"height": "37px"},
                {"border-radius": "50%!important"},
                {"padding": "0"},
                {"background": "rgba(10,20,34,0.82)!important"},
                {"border": "1px solid rgba(0,229,255,0.45)!important"},
                {"box-shadow": "0 2px 8px rgba(0,0,0,0.5)"},
            ],
            "icon": [{"width": "21px"}, {"color": "#7dd8e8"}],
        },
    },
    "fp_icon": {
        "template": "fp_base",
        "extra_styles": KEYFRAMES_COMMON,
        "state": [
            {
                "value": "on",
                "styles": {
                    "card": [
                        {"background": "rgba(255,170,0,0.36)!important"},
                        {"border": "1.5px solid #ffc400!important"},
                        {"animation": "fpAmberPulse 1.8s ease-in-out infinite"},
                    ],
                    "icon": [{"color": "#ffca28"}],
                },
            },
            {"value": "unavailable", "styles": {"card": [{"opacity": "0.5"}], "icon": [{"color": "#607d8b"}]}},
        ],
    },
    "fp_cyan": {
        "template": "fp_base",
        "extra_styles": KEYFRAMES_COMMON,
        "state": [
            {
                "value": "on",
                "styles": {
                    "card": [
                        {"background": "rgba(0,229,255,0.34)!important"},
                        {"border": "1.5px solid #00e5ff!important"},
                        {"animation": "fpCyanPulse 1.8s ease-in-out infinite"},
                    ],
                    "icon": [{"color": "#00e5ff"}],
                },
            },
            {"value": "unavailable", "styles": {"card": [{"opacity": "0.5"}], "icon": [{"color": "#607d8b"}]}},
        ],
    },
    "fp_fan": {
        "template": "fp_base",
        "extra_styles": KEYFRAMES_COMMON,
        "styles": {
            "card": [
                {"background": "rgba(10,20,34,0.84)!important"},
                {"border": "1px solid rgba(120,144,156,0.55)!important"},
            ],
            "icon": [{"color": "#78909c"}],
        },
        "state": [
            {
                "value": "on",
                "spin": True,
                "styles": {
                    "card": [
                        {"background": "rgba(0,184,212,0.38)!important"},
                        {"border": "1.5px solid #00e5ff!important"},
                        {"animation": "fpCyanPulse 1.8s ease-in-out infinite"},
                    ],
                    "icon": [{"color": "#e0f7fa"}],
                },
            },
        ],
    },
    "fp_motion": {
        "template": "fp_base",
        "tap_action": {"action": "more-info"},
        "styles": {"card": [{"width": "32px"}, {"height": "32px"}], "icon": [{"width": "18px"}]},
        "state": [
            {
                "value": "on",
                "styles": {
                    "card": [
                        {"background": "rgba(0,230,118,0.28)!important"},
                        {"border": "1.5px solid #00e676!important"},
                        {"box-shadow": "0 0 14px rgba(0,230,118,0.85)!important"},
                    ],
                    "icon": [{"color": "#00e676"}],
                },
            }
        ],
    },
    "fp_alert": {
        "template": "fp_base",
        "extra_styles": KEYFRAMES_COMMON,
        "tap_action": {"action": "more-info"},
        "styles": {"card": [{"width": "32px"}, {"height": "32px"}], "icon": [{"width": "18px"}]},
        "state": [
            {
                "value": "on",
                "styles": {
                    "card": [
                        {"background": "rgba(255,82,82,0.40)!important"},
                        {"border": "1.5px solid #ff5252!important"},
                        {"animation": "fpAlertPulse 1.4s ease-in-out infinite"},
                    ],
                    "icon": [{"color": "#ff5252"}],
                },
            }
        ],
    },
    "fp_door": {
        "template": "fp_base",
        "extra_styles": KEYFRAMES_COMMON,
        "tap_action": {"action": "more-info"},
        "styles": {
            "card": [
                {"width": "32px"},
                {"height": "32px"},
                {"background": "[[[ return ['on','unlocked'].includes(entity?.state) ? '#d32f2f' : '#1b8a3e'; ]]]"},
                {"border": "[[[ return ['on','unlocked'].includes(entity?.state) ? '1.5px solid #ff8a80' : '1.5px solid #69f0ae'; ]]]"},
                {"box-shadow": "[[[ return ['on','unlocked'].includes(entity?.state) ? '0 0 18px rgba(255,82,82,0.95)' : '0 0 10px rgba(0,230,118,0.45)'; ]]]"},
                {"animation": "[[[ return ['on','unlocked'].includes(entity?.state) ? 'fpAlertPulse 1.4s ease-in-out infinite' : 'none'; ]]]"},
            ],
            "icon": [{"width": "18px"}, {"color": "#ffffff"}],
        },
        "state": [
            {"value": "on", "icon": "mdi:door-open"},
            {"value": "unlocked", "icon": "mdi:lock-open-variant"},
        ],
    },
    "fp_pill": {
        "show_name": False,
        "show_state": False,
        "show_label": True,
        "tap_action": {"action": "more-info"},
        "styles": {
            "card": [
                {"width": "auto"},
                {"height": "28px"},
                {"border-radius": "999px!important"},
                {"padding": "0 9px"},
                {"background": "rgba(8,18,30,0.86)!important"},
                {"border": "1px solid rgba(0,229,255,0.45)!important"},
            ],
            "grid": [{"grid-template-areas": '"i l"'}, {"grid-template-columns": "auto auto"}, {"column-gap": "4px"}],
            "icon": [{"width": "15px"}, {"color": "#4dd0e1"}],
            "label": [{"font-size": "11.5px"}, {"font-weight": "700"}, {"color": "#eafcff"}, {"white-space": "nowrap"}],
        },
    },
}


def el(entity, left, top, icon, tooltip, template="fp_icon", **extra):
    d = {"type": "custom:button-card", "template": template, "entity": entity, "icon": icon, "tooltip": tooltip, "style": {"left": left, "top": top}}
    d.update(extra)
    return d


def svg_overlay(entity, left, top, width, label_js, *, extra_styles="", triggers=None):
    d = {
        "type": "custom:button-card",
        "entity": entity,
        "show_icon": False,
        "show_name": False,
        "show_state": False,
        "show_label": True,
        "tap_action": {"action": "none"},
        "label": label_js,
        "styles": {
            "card": [
                {"width": "100%"},
                {"background": "transparent!important"},
                {"backdrop-filter": "none!important"},
                {"-webkit-backdrop-filter": "none!important"},
                {"border": "none!important"},
                {"box-shadow": "none!important"},
                {"padding": "0"},
                {"pointer-events": "none"},
                {"overflow": "visible"},
            ],
            "grid": [{"grid-template-areas": '"l"'}, {"grid-template-columns": "1fr"}, {"grid-template-rows": "1fr"}],
            "label": [{"width": "100%"}, {"display": "block"}, {"pointer-events": "none"}],
        },
        "style": {"left": left, "top": top, "width": width, "pointer-events": "none"},
    }
    if extra_styles:
        d["extra_styles"] = extra_styles
    if triggers:
        d["triggers_update"] = triggers
    return d


def sconce_halo(entity, left, top, side="left"):
    # Warm golden radial wall-wash SVG halo behind wall sconces (Бра)
    cx = "18%" if side == "left" else "82%"
    gid = f"g_{entity.replace('.', '_')}"
    svg = (
        f'<svg viewBox="0 0 100 100" style="width:100%;height:auto;display:block;overflow:visible;">'
        f'<defs><radialGradient id="{gid}" cx="{cx}" cy="50%" r="58%">'
        '<stop offset="0%" stop-color="rgba(255,205,70,0.72)"/>'
        '<stop offset="48%" stop-color="rgba(255,175,30,0.32)"/>'
        '<stop offset="100%" stop-color="rgba(255,160,0,0)"/>'
        f'</radialGradient></defs>'
        f'<circle class="sh" cx="50" cy="50" r="50" fill="url(#{gid})"/>'
        '</svg>'
    )
    return svg_overlay(
        entity, left, top, "7.2%",
        f"[[[ return entity?.state === 'on' ? `{svg}` : ''; ]]]",
        extra_styles="@keyframes shBreathe{0%,100%{opacity:.78;}50%{opacity:1;}} .sh{animation:shBreathe 2.6s ease-in-out infinite;}",
    )


def s_tile(entity, icon, name, tap_action=None, alert=False, door=False, on_color="#ffca28", compact=False, show_toggle_label=False):
    if door:
        card_bg = f"[[[ return states['{entity}']?.state === 'on' ? '#d32f2f' : '#1b8a3e'; ]]]"
        card_bd = f"[[[ return states['{entity}']?.state === 'on' ? '1.5px solid #ff8a80' : '1px solid #69f0ae'; ]]]"
        off_ic = "#ffffff"
        states = [{"value": "on", "icon": "mdi:gate-open" if "kalitka" in entity else "mdi:door-open"}]
    else:
        card_bg, card_bd, off_ic = "rgba(255,255,255,0.06)", "1px solid rgba(0,229,255,0.20)", "#7dd8e8"
        if alert:
            bg, bd, ic = "rgba(255,68,68,0.32)", "1.5px solid #ff5252", "#ff6b6b"
        elif on_color == "#00e676":
            bg, bd, ic = "rgba(0,200,83,0.32)", "1.5px solid #00e676", "#69f0ae"
        elif on_color == "#00e5ff":
            bg, bd, ic = "rgba(0,184,212,0.32)", "1.5px solid #00e5ff", "#80f4ff"
        else:
            bg, bd, ic = "rgba(255,170,0,0.24)", "1px solid #ffc400", "#ffca28"
        states = [{"value": "on", "styles": {"card": [{"background": bg}, {"border": bd}], "icon": [{"color": ic}]}}]

    d = {
        "type": "custom:button-card",
        "entity": entity,
        "triggers_update": [entity],
        "icon": icon,
        "name": name,
        "show_name": True,
        "show_state": False,
        "show_label": show_toggle_label,
        "tap_action": tap_action or {"action": "toggle", "haptic": "light"},
        "hold_action": {"action": "more-info"},
        "state": states,
        "styles": {
            "card": [
                {"border-radius": "10px"},
                {"padding": "5px 2px" if compact else "6px 4px"},
                {"background": card_bg},
                {"border": card_bd},
                {"transition": "all 0.2s ease"},
            ],
            "icon": [{"width": "16px" if compact else "18px"}, {"color": off_ic}],
            "name": [{"font-size": "9.5px" if compact else "10.5px"}, {"font-weight": "600"}, {"color": "#ffffff" if door else "#dff6ff"}, {"margin-top": "2px"}],
        },
    }
    if show_toggle_label:
        d["label"] = f"[[[ return states['{entity}']?.state === 'on' ? 'ВКЛ' : 'ВЫКЛ'; ]]]"
        d["styles"]["label"] = [
            {"font-size": "9px"},
            {"font-weight": "800"},
            {"letter-spacing": "0.5px"},
            {"color": f"[[[ return states['{entity}']?.state === 'on' ? '#69f0ae' : '#90a4ae'; ]]]"},
            {"margin-top": "1px"},
        ]
    return d


def s_panel(label_js, cards, left, top, width="24.2%", columns=2, extra_html=None):
    areas = '"l" "extra" "body"' if extra_html else '"l" "body"'
    rows = "auto auto auto" if extra_html else "auto auto"
    cf = {"body": {"card": {"type": "grid", "columns": columns, "square": False, "cards": cards}}}
    cfs = {"body": [{"width": "100%"}]}
    if extra_html:
        cf["extra"] = extra_html
        cfs["extra"] = [{"width": "100%"}]
    return {
        "type": "custom:button-card",
        "show_icon": False,
        "show_name": False,
        "show_state": False,
        "show_label": True,
        "label": label_js,
        "triggers_update": "all",
        "tap_action": {"action": "none"},
        "custom_fields": cf,
        "styles": {
            "card": [
                {"background": "rgba(10,20,34,0.82)!important"},
                {"border": "1px solid rgba(0,229,255,0.28)!important"},
                {"border-radius": "14px!important"},
                {"padding": "9px 10px 8px"},
                {"box-shadow": "0 4px 16px rgba(0,0,0,0.45)"},
                {"cursor": "default"},
                {"width": "100%"},
            ],
            "grid": [{"grid-template-areas": areas}, {"grid-template-columns": "1fr"}, {"grid-template-rows": rows}, {"row-gap": "7px"}],
            "label": [{"width": "100%"}, {"justify-self": "stretch"}, {"text-align": "left"}],
            "custom_fields": cfs,
        },
        "style": {"left": left, "top": top, "width": width},
    }


# ==================== SVG ANIMATED OVERLAYS ====================

# 1. Гирлянда по периметру террасы (статичная выкл + золотая мерцающая вкл)
gb_on, gb_off = [], []
for i, x in enumerate(range(10, 195, 18)):
    c = ["#ffd54f", "#ffab00", "#fff59d"][i % 3]
    gb_on.append(f'<circle class="gb" cx="{x}" cy="8" r="3.6" fill="{c}" style="animation-delay:{(i*0.27)%2:.2f}s"/>')
    gb_off.append(f'<circle cx="{x}" cy="8" r="3.0" fill="rgba(165,180,195,0.45)" stroke="rgba(45,55,65,0.85)" stroke-width="0.9"/>')
for i, y in enumerate(range(26, 98, 22)):
    c1, c2 = ["#ffab00", "#ffd54f", "#fff59d"][i % 3], ["#fff59d", "#ffd54f", "#ffab00"][i % 3]
    gb_on.append(f'<circle class="gb" cx="8" cy="{y}" r="3.6" fill="{c1}" style="animation-delay:{(i*0.35+0.4)%2:.2f}s"/>')
    gb_on.append(f'<circle class="gb" cx="192" cy="{y}" r="3.6" fill="{c2}" style="animation-delay:{(i*0.31+0.8)%2:.2f}s"/>')
    gb_off.append(f'<circle cx="8" cy="{y}" r="3.0" fill="rgba(165,180,195,0.45)" stroke="rgba(45,55,65,0.85)" stroke-width="0.9"/>')
    gb_off.append(f'<circle cx="192" cy="{y}" r="3.0" fill="rgba(165,180,195,0.45)" stroke="rgba(45,55,65,0.85)" stroke-width="0.9"/>')

garland_svg_on = '<svg viewBox="0 0 200 105" style="width:100%;height:auto;display:block;overflow:visible;"><path d="M8,100 L8,8 L192,8 L192,100" fill="none" stroke="rgba(255,213,79,0.75)" stroke-width="1.8"/>' + "".join(gb_on) + "</svg>"
garland_svg_off = '<svg viewBox="0 0 200 105" style="width:100%;height:auto;display:block;overflow:visible;"><path d="M8,100 L8,8 L192,8 L192,100" fill="none" stroke="rgba(55,65,78,0.85)" stroke-width="1.5"/>' + "".join(gb_off) + "</svg>"

terrace_garland_overlay = svg_overlay(
    "light.ulitsa_umnoe_rele_terassa", "46.2%", "11.2%", "17.2%",
    f"[[[ return entity?.state === 'on' ? `{garland_svg_on}` : `{garland_svg_off}`; ]]]",
    extra_styles="@keyframes fpTwinkle{0%,100%{opacity:.35;filter:drop-shadow(0 0 2px #ffab00);}50%{opacity:1;filter:drop-shadow(0 0 10px #fff176);}} .gb{animation:fpTwinkle 1.6s ease-in-out infinite;}",
)

# 2. Свечение экрана ТВ в зале (SVG конус света на пол перед ТВ)
tv_cone_svg = (
    '<svg viewBox="0 0 120 180" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<defs><radialGradient id="tvg" cx="100%" cy="50%" r="85%">'
    '<stop offset="0%" stop-color="rgba(0,229,255,0.82)"/>'
    '<stop offset="45%" stop-color="rgba(64,196,255,0.38)"/>'
    '<stop offset="100%" stop-color="rgba(0,229,255,0)"/>'
    '</radialGradient></defs>'
    '<polygon class="tvs" points="120,28 120,152 0,180 0,0" fill="url(#tvg)"/>'
    '</svg>'
)
tv_glow_overlay = svg_overlay(
    "media_player.smart_tv_pro_2", "48.2%", "41.5%", "8.8%",
    f"[[[ const on = ['on','playing','paused'].includes(states['media_player.smart_tv_pro_2']?.state) || states['remote.smart_tv_pro']?.state === 'on' || ['on','playing','paused'].includes(states['media_player.smart_tv_pro_3']?.state) || states['binary_sensor.55c765_screen']?.state === 'on'; return on ? `{tv_cone_svg}` : ''; ]]]",
    extra_styles="@keyframes fpTv{0%,100%{opacity:.62;filter:hue-rotate(0deg);}33%{opacity:1;filter:hue-rotate(22deg);}66%{opacity:.72;filter:hue-rotate(-18deg);}} .tvs{animation:fpTv 2.6s ease-in-out infinite;}",
    triggers=["media_player.smart_tv_pro_2", "remote.smart_tv_pro", "media_player.smart_tv_pro_3", "binary_sensor.55c765_screen"],
)

# 3. Анимированная штора в спальне (SVG полотно по левой части окна, плавная ширина)
bedroom_curtain_overlay = svg_overlay(
    "cover.spalnia_motor_dlia_shtor", "61.0%", "21.6%", "7.4%",
    """[[[
      const st = entity?.state;
      const pos = st === 'opening' ? 100 : (st === 'closing' ? 0 : (entity?.attributes?.current_position ?? (st === 'open' ? 100 : 0)));
      const w = Math.round(18 + (100 - pos) * 0.80);
      const col = pos < 20 ? '#00e5ff' : '#ffca28';
      return `<svg viewBox="0 0 100 28" style="width:100%;height:auto;display:block;overflow:visible;">
        <defs><pattern id="pl" width="8" height="28" patternUnits="userSpaceOnUse">
          <rect width="4" height="28" fill="rgba(165,195,208,0.95)"/>
          <rect x="4" width="4" height="28" fill="rgba(115,148,164,0.95)"/>
        </pattern></defs>
        <line x1="0" y1="3" x2="100" y2="3" stroke="rgba(255,255,255,0.45)" stroke-width="2"/>
        <rect x="0" y="5" width="${w}" height="20" rx="3" fill="url(#pl)" stroke="${col}" stroke-width="1.8" style="transition:width 2.8s ease-in-out;"/>
      </svg>`;
    ]]]""",
)

# 4. Подсветка изголовья в спальне (статичная полоска выкл + переливающееся свечение вкл)
hb_leds_on = "".join(
    f'<circle class="hb" cx="24" cy="{y}" r="3.2" fill="{["#00e5ff","#80f4ff","#40c4ff"][i%3]}" style="animation-delay:{(i*0.25)%1.8:.2f}s"/>'
    for i, y in enumerate(range(12, 114, 14))
)
hb_leds_off = "".join(
    f'<circle cx="24" cy="{y}" r="2.5" fill="rgba(140,160,175,0.45)" stroke="rgba(45,55,65,0.8)" stroke-width="0.8"/>'
    for y in range(12, 114, 14)
)
hb_svg_on = (
    '<svg viewBox="0 0 36 124" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<defs><linearGradient id="hbg" x1="100%" y1="0%" x2="0%" y2="0%">'
    '<stop offset="0%" stop-color="rgba(0,229,255,0.72)"/>'
    '<stop offset="100%" stop-color="rgba(0,229,255,0)"/>'
    '</linearGradient></defs>'
    '<rect class="hba" x="0" y="6" width="26" height="112" rx="4" fill="url(#hbg)"/>'
    '<line x1="24" y1="8" x2="24" y2="116" stroke="rgba(0,229,255,0.85)" stroke-width="2"/>'
    + hb_leds_on + "</svg>"
)
hb_svg_off = (
    '<svg viewBox="0 0 36 124" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<line x1="24" y1="8" x2="24" y2="116" stroke="rgba(60,72,85,0.8)" stroke-width="1.6"/>'
    + hb_leds_off + "</svg>"
)
headboard_led_overlay = svg_overlay(
    "light.spalnia_podstvetka", "69.8%", "34.5%", "3.4%",
    f"[[[ return entity?.state === 'on' ? `{hb_svg_on}` : `{hb_svg_off}`; ]]]",
    extra_styles="@keyframes hbGlow{0%,100%{opacity:.45;filter:drop-shadow(0 0 3px #00e5ff);}50%{opacity:1;filter:drop-shadow(0 0 10px #80f4ff);}} .hb{animation:hbGlow 1.8s ease-in-out infinite;} .hba{animation:hbGlow 2.4s ease-in-out infinite;}",
)

# 5. Анимация протечки воды на кухне (SVG, видна только при тревоге)
flood_svg = (
    '<svg viewBox="0 0 160 160" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<circle class="fw1" cx="80" cy="80" r="68" fill="rgba(0,176,255,0.34)" stroke="rgba(64,196,255,0.9)" stroke-width="3"/>'
    '<circle class="fw2" cx="80" cy="80" r="68" fill="rgba(0,145,234,0.24)" stroke="rgba(128,216,255,0.85)" stroke-width="2.5"/>'
    '<rect x="24" y="66" width="112" height="28" rx="14" fill="rgba(213,0,0,0.92)" stroke="#ff8a80" stroke-width="2"/>'
    '<text x="80" y="85" text-anchor="middle" fill="#fff" font-size="13" font-weight="800">💧 ПРОТЕЧКА!</text>'
    '</svg>'
)
kitchen_flood_overlay = svg_overlay(
    "binary_sensor.datchik_protechki", "44.0%", "84.0%", "12.5%",
    f"[[[ return entity?.state === 'on' ? `{flood_svg}` : ''; ]]]",
    extra_styles="@keyframes fwRip{0%{transform:scale(.35);opacity:.95;}100%{transform:scale(1.15);opacity:.08;}} .fw1,.fw2{transform-origin:80px 80px;animation:fwRip 2.0s ease-out infinite;} .fw2{animation-delay:1.0s;}",
)

# 6. Графическое наложение открытых дверей (в закрытом состоянии скрыто, в открытом — створка распахнута)
terrace_door_open_svg = (
    '<svg viewBox="0 0 80 65" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<rect x="12" y="2" width="56" height="8" rx="2" fill="rgba(20,28,38,0.85)"/>'
    '<path d="M66,10 A52,52 0 0,1 28,55" fill="rgba(255,82,82,0.22)" stroke="#ff5252" stroke-width="2" stroke-dasharray="4 3"/>'
    '<line x1="14" y1="6" x2="34" y2="54" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round" style="filter:drop-shadow(2px 4px 4px rgba(0,0,0,0.65));"/>'
    '<line x1="14" y1="6" x2="34" y2="54" stroke="#90caf9" stroke-width="2" stroke-linecap="round"/>'
    '</svg>'
)
terrace_door_overlay = svg_overlay(
    "binary_sensor.unknown", "46.0%", "24.2%", "5.2%",
    f"[[[ return entity?.state === 'on' ? `{terrace_door_open_svg}` : ''; ]]]",
)

entry_door_open_svg = (
    '<svg viewBox="0 0 80 65" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<rect x="12" y="55" width="56" height="8" rx="2" fill="rgba(20,28,38,0.85)"/>'
    '<path d="M66,55 A52,52 0 0,0 28,10" fill="rgba(255,82,82,0.24)" stroke="#ff5252" stroke-width="2" stroke-dasharray="4 3"/>'
    '<line x1="14" y1="59" x2="34" y2="11" stroke="#f5f5f5" stroke-width="6" stroke-linecap="round" style="filter:drop-shadow(2px -3px 4px rgba(0,0,0,0.65));"/>'
    '<line x1="14" y1="59" x2="34" y2="11" stroke="#b0bec5" stroke-width="2" stroke-linecap="round"/>'
    '</svg>'
)
entry_door_overlay = svg_overlay(
    "binary_sensor.datchik_dveri_vkhod", "33.6%", "66.0%", "5.0%",
    f"[[[ return entity?.state === 'on' ? `{entry_door_open_svg}` : ''; ]]]",
)

# 7. Новогодний падающий снег поверх тёмного фона (лёгкий SVG, pointer-events: none)
snow_flakes = []
for i in range(28):
    x = int((i * 37 + 17) % 100)
    r = [1.4, 2.0, 2.6, 1.7][i % 4]
    dur = 9 + (i % 7) * 1.8
    delay = -((i * 1.7) % dur)
    op = [0.45, 0.65, 0.80, 0.55][i % 4]
    cls = "sn1" if i % 2 == 0 else "sn2"
    snow_flakes.append(
        f'<circle class="{cls}" cx="{x}%" cy="0" r="{r}" fill="#e8f6ff" opacity="{op}" '
        f'style="animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s;"/>'
    )
snow_svg = '<svg viewBox="0 0 1344 756" style="width:100%;height:auto;display:block;overflow:hidden;">' + "".join(snow_flakes) + "</svg>"
new_year_snow_overlay = svg_overlay(
    "sun.sun", "50%", "50%", "100%",
    f"[[[ return `{snow_svg}`; ]]]",
    extra_styles="""
@keyframes snFall1 {
  0% { transform: translate(0px, -20px); opacity: 0; }
  10% { opacity: 0.75; }
  90% { opacity: 0.65; }
  100% { transform: translate(28px, 780px); opacity: 0; }
}
@keyframes snFall2 {
  0% { transform: translate(0px, -20px); opacity: 0; }
  10% { opacity: 0.70; }
  90% { opacity: 0.60; }
  100% { transform: translate(-26px, 780px); opacity: 0; }
}
.sn1 { animation: snFall1 12s linear infinite; }
.sn2 { animation: snFall2 14s linear infinite; }
""",
)


CAM_OPTIONS = [
    ("Домофон", "camera.ulitsa_camera_doorphone", "mdi:doorbell-video"),
    ("Ворота 1", "camera.gates1_substream", "mdi:cctv"),
    ("Ворота 2", "camera.hikvision_ds_2cd1043g0_i_substream_2", "mdi:cctv"),
    ("Вход", "camera.hikvision_ds_2cd1043g0_i_mainstream", "mdi:cctv"),
]


def cam_btn(opt, cam_entity, icon):
    is_sel = f"states['input_select.floorplan_camera']?.state === '{opt}'"
    return {
        "type": "custom:button-card",
        "entity": cam_entity,
        "triggers_update": ["input_select.floorplan_camera"],
        "icon": icon,
        "name": opt,
        "show_name": True,
        "show_state": False,
        "tap_action": {
            "action": "call-service",
            "service": "input_select.select_option",
            "service_data": {"entity_id": "input_select.floorplan_camera", "option": opt},
            "haptic": "light",
        },
        "double_tap_action": {"action": "more-info"},
        "hold_action": {"action": "more-info"},
        "styles": {
            "card": [
                {"border-radius": "10px"},
                {"padding": "5px 2px"},
                {"background": f"[[[ return {is_sel} ? 'rgba(0,229,255,0.26)' : 'rgba(255,255,255,0.06)'; ]]]"},
                {"border": f"[[[ return {is_sel} ? '1.5px solid #00e5ff' : '1px solid rgba(0,229,255,0.20)'; ]]]"},
                {"transition": "all 0.2s ease"},
            ],
            "icon": [{"width": "16px"}, {"color": f"[[[ return {is_sel} ? '#00e5ff' : '#7dd8e8'; ]]]"}],
            "name": [{"font-size": "9.5px"}, {"font-weight": "600"}, {"color": f"[[[ return {is_sel} ? '#ffffff' : '#dff6ff'; ]]]"}, {"margin-top": "2px"}],
        },
    }


left_panels = [
    s_panel(
        "[[[ const t=parseFloat(states['sensor.datchik_temperatury_ulitsa_temperatura']?.state); const h=parseFloat(states['sensor.datchik_temperatury_ulitsa_vlazhnost']?.state); return `<div style=\"display:flex;justify-content:space-between;align-items:center;\"><span style=\"font-size:11px;font-weight:700;letter-spacing:.7px;color:#80e5ff;text-transform:uppercase;\">Улица</span><span style=\"font-size:12px;font-weight:700;color:#fff;\">${isNaN(t)?'—':t.toFixed(1)+'°C'} · ${isNaN(h)?'—':Math.round(h)+'%'}</span></div>`; ]]]",
        [
            s_tile("binary_sensor.datchik_dveri_kalitka_otkrytie", "mdi:gate", "Калитка", tap_action={"action": "more-info"}, door=True),
            s_tile("script.open_hikvision_door_1", "mdi:door-open", "Открыть", tap_action={"action": "call-service", "service": "script.turn_on", "service_data": {"entity_id": "script.open_hikvision_door_1"}}),
            s_tile("light.svet_parkovka_1", "mdi:car-parking-lights", "Парковка 1"),
            s_tile("light.svet_parkovka_2", "mdi:car-light-high", "Парковка 2"),
        ],
        left="13.2%", top="16.5%",
    ),
    {
        "type": "custom:button-card",
        "show_icon": False,
        "show_name": False,
        "show_state": False,
        "show_label": False,
        "tap_action": {"action": "none"},
        "custom_fields": {
            "cam": {
                "card": {
                    "type": "vertical-stack",
                    "cards": [
                        {
                            "type": "conditional",
                            "conditions": [{"condition": "state", "entity": "input_select.floorplan_camera", "state": opt}],
                            "card": {
                                "type": "picture-entity",
                                "entity": cam_ent,
                                "camera_image": cam_ent,
                                "camera_view": "live",
                                "show_name": False,
                                "show_state": False,
                                "aspect_ratio": "16:9",
                                "tap_action": {"action": "more-info"},
                                "card_mod": {"style": "ha-card{border-radius:10px!important;overflow:hidden!important;border:1px solid rgba(0,229,255,0.22)!important;}"},
                            },
                        }
                        for opt, cam_ent, _ in CAM_OPTIONS
                    ],
                }
            },
            "btns": {
                "card": {
                    "type": "grid",
                    "columns": 4,
                    "square": False,
                    "cards": [cam_btn(opt, cam_ent, ico) for opt, cam_ent, ico in CAM_OPTIONS],
                }
            },
        },
        "styles": {
            "card": [
                {"background": "rgba(10,20,34,0.82)!important"},
                {"border": "1px solid rgba(0,229,255,0.28)!important"},
                {"border-radius": "14px!important"},
                {"padding": "7px"},
                {"box-shadow": "0 4px 16px rgba(0,0,0,0.45)"},
                {"cursor": "default"},
                {"width": "100%"},
            ],
            "grid": [{"grid-template-areas": '"cam" "btns"'}, {"grid-template-columns": "1fr"}, {"grid-template-rows": "auto auto"}, {"row-gap": "6px"}],
            "custom_fields": {"cam": [{"width": "100%"}], "btns": [{"width": "100%"}]},
        },
        "style": {"left": "13.2%", "top": "50.5%", "width": "24.2%"},
    },
    s_panel(
        "[[[ const ids=['light.lumi_lumi_switch_l2aeu1_osveshchenie_3','light.lumi_lumi_switch_l2aeu1_osveshchenie_4','light.nochnik','light.lenta','switch.lumi_lumi_switch_l1aeu1_2','light.spalnia_podstvetka','light.kabinet_torsher','light.gostinaia_tv_backlight_3_lite','switch.lumi_lumi_switch_l2aeu1_vykliuchatel','switch.lumi_lumi_switch_l2aeu1_vykliuchatel_2','switch.bra_vykliuchatel','switch.bra_vykliuchatel_2','switch.aqara_lumi_switch_acn058_vykliuchatel','switch.aqara_lumi_switch_acn058_vykliuchatel_2','switch.aqara_lumi_switch_acn058_vykliuchatel_3','switch.lumi_lumi_switch_l1aeu1','switch.unknown','light.girlianda','light.lampa','light.ulitsa_umnoe_rele_terassa','light.ulitsa_umnoe_rele_terassa_2','light.svet_parkovka_1','light.svet_parkovka_2']; const c=ids.filter(i=>states[i]?.state==='on').length; return `<div style=\"display:flex;justify-content:space-between;align-items:center;\"><span style=\"font-size:11px;font-weight:700;letter-spacing:.7px;color:#80e5ff;text-transform:uppercase;\">Свет</span><span style=\"font-size:11px;font-weight:700;color:${c>0?'#ffca28':'#7dd8e8'};\">${c>0?'Горит: '+c:'Всё выкл'}</span></div>`; ]]]",
        [
            s_tile("script.lights_all_home_off", "mdi:home-lightbulb-outline", "Выкл. дом", tap_action={"action": "call-service", "service": "script.turn_on", "service_data": {"entity_id": "script.lights_all_home_off"}}),
            s_tile("script.lights_outdoor_off", "mdi:pine-tree-variant-outline", "Выкл. улицу", tap_action={"action": "call-service", "service": "script.turn_on", "service_data": {"entity_id": "script.lights_outdoor_off"}}),
            s_tile("script.lights_scene_cinema", "mdi:movie-open-outline", "Кино", tap_action={"action": "call-service", "service": "script.turn_on", "service_data": {"entity_id": "script.lights_scene_cinema"}}),
            s_tile("script.lights_scene_evening", "mdi:weather-sunset-down", "Уют", tap_action={"action": "call-service", "service": "script.turn_on", "service_data": {"entity_id": "script.lights_scene_evening"}}),
        ],
        left="13.2%", top="83.5%",
    ),
]

right_panels = [
    s_panel(
        "[[[ const t=parseFloat(states['sensor.unk_manufacturer_lumi_sensor_ht_agl02_temperatura']?.state); const h=parseFloat(states['sensor.unk_manufacturer_lumi_sensor_ht_agl02_vlazhnost']?.state); return `<div style=\"display:flex;justify-content:space-between;align-items:center;\"><span style=\"font-size:11px;font-weight:700;letter-spacing:.7px;color:#80e5ff;text-transform:uppercase;\">Пристройка</span><span style=\"font-size:12px;font-weight:700;color:#fff;\">${isNaN(t)?'—':t.toFixed(1)+'°C'} · ${isNaN(h)?'—':Math.round(h)+'%'}</span></div>`; ]]]",
        [
            s_tile("light.lampa", "mdi:lightbulb-on", "Лампа"),
            s_tile("light.girlianda", "mdi:string-lights", "Гирлянда"),
            s_tile("binary_sensor.datchik_dveri_pristroika", "mdi:door-closed", "Дверь", tap_action={"action": "more-info"}, door=True),
            s_tile("sensor.pristroika_samsung_dryer_da_wm_tp2_20_common_machine_state", "mdi:tumble-dryer", "Сушилка", tap_action={"action": "navigate", "navigation_path": "/dashboard-lights"}),
        ],
        left="86.8%", top="19.5%",
        extra_html="[[[ const ms=states['sensor.pristroika_samsung_dryer_da_wm_tp2_20_common_machine_state']?.state; const pct=Number(states['sensor.pristroika_samsung_dryer_da_wm_tp2_20_common_progress_percent']?.state||0); const rem=states['sensor.pristroika_samsung_dryer_da_wm_tp2_20_common_completion_time']?.state; const a=ms==='active'; const txt=a?`Сушка ${pct}% · ${rem??'?'} мин`:(ms==='pause'?'Пауза':'Сушилка выкл'); const w=a?Math.max(4,Math.min(100,pct)):0; return `<div style=\"width:100%;\"><div style=\"font-size:11px;font-weight:600;color:${a?'#00e5ff':'#8aa5b0'};margin-bottom:4px;\">🌀 ${txt}</div><div style=\"height:5px;width:100%;background:rgba(255,255,255,0.08);border-radius:99px;overflow:hidden;\"><div style=\"height:100%;width:${w}%;background:linear-gradient(90deg,#00b8d4,#00e5ff);border-radius:99px;\"></div></div></div>`; ]]]",
    ),
    s_panel(
        "[[[ const t=parseFloat(states['sensor.datchik_temperatury_boilernaia_temperatura']?.state); const h=parseFloat(states['sensor.datchik_temperatury_boilernaia_vlazhnost']?.state); const g=states['binary_sensor.boilernaia_datchik_gaza']?.state==='on'; return `<div style=\"display:flex;flex-direction:column;gap:2px;\"><div style=\"display:flex;justify-content:space-between;align-items:center;\"><span style=\"font-size:11px;font-weight:700;letter-spacing:.7px;color:#80e5ff;text-transform:uppercase;\">Бойлерная</span><span style=\"font-size:12px;font-weight:700;color:#fff;\">${isNaN(t)?'—':t.toFixed(1)+'°C'} · ${isNaN(h)?'—':Math.round(h)+'%'}</span></div><div style=\"font-size:11px;font-weight:600;color:${g?'#ff5252':'#69f0ae'};\">${g?'🚨 ТРЕВОГА ГАЗА!':'✓ Газ в норме'}</div></div>`; ]]]",
        [
            s_tile("binary_sensor.boilernaia_datchik_gaza", "mdi:gas-cylinder", "Газ / CO", tap_action={"action": "more-info"}, alert=True),
            s_tile("binary_sensor.datchik_dveri_boilernaia", "mdi:door-closed", "Дверь", tap_action={"action": "more-info"}, door=True),
            s_tile("input_boolean.kto_to_doma", "mdi:home-account", "Дома", tap_action={"action": "more-info"}, on_color="#00e676"),
            s_tile("binary_sensor.expertwifi_ebg15_internet", "mdi:web", "Интернет", tap_action={"action": "more-info"}, on_color="#00e676"),
        ],
        left="86.8%", top="54.5%",
    ),
    s_panel(
        "[[[ const ev=states['sensor.gate_ai_poslednee_sobytie_gate_ai']?.state||'Нет событий'; const car=states['sensor.gate_ai_poslednee_avto_u_vorot']?.state||'—'; return `<div style=\"display:flex;flex-direction:column;gap:3px;\"><div style=\"display:flex;justify-content:space-between;align-items:center;\"><span style=\"font-size:11px;font-weight:700;letter-spacing:.7px;color:#80e5ff;text-transform:uppercase;\">Gate AI</span><span style=\"font-size:10.5px;color:#9ed4e0;\">🚗 ${car}</span></div><div style=\"font-size:10.5px;color:#dff6ff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;\">${ev}</div></div>`; ]]]",
        [
            s_tile("switch.gate_ai_avtootkrytie_kalitki", "mdi:face-recognition", "Автокалитка", tap_action={"action": "toggle", "haptic": "light"}, on_color="#00e676", show_toggle_label=True),
            s_tile("switch.gate_ai_okhrana_dvora_net_doma", "mdi:shield-home", "Охрана", tap_action={"action": "toggle", "haptic": "light"}, on_color="#00e5ff", show_toggle_label=True),
        ],
        left="86.8%", top="84.5%",
    ),
]

top_niche_clock = {
    "type": "custom:button-card",
    "show_icon": False,
    "show_name": False,
    "show_state": False,
    "show_label": True,
    "triggers_update": "all",
    "tap_action": {"action": "navigate", "navigation_path": "/my-home/main"},
    "label": "[[[ const now=new Date(); const hhmm=now.toLocaleTimeString('ru-RU',{hour:'2-digit',minute:'2-digit'}); const d=now.toLocaleDateString('ru-RU',{weekday:'short',day:'numeric',month:'short'}); const home=states['input_boolean.kto_to_doma']?.state==='on'; const wm={sunny:'☀️','clear-night':'🌙',cloudy:'☁️',partlycloudy:'⛅',rainy:'🌧️',pouring:'🌧️',snowy:'❄️',fog:'🌫️',windy:'💨'}; const w=wm[states['weather.yandex_weather']?.state]||'☁️'; return `<div style=\"display:flex;flex-direction:column;align-items:center;gap:2px;\"><div style=\"font-size:24px;font-weight:800;color:#eafcff;line-height:1.05;\">${hhmm}</div><div style=\"font-size:11px;color:#9ed4e0;text-transform:capitalize;\">${w} ${d} · <span style=\"color:${home?'#69f0ae':'#ffab40'}\">${home?'Дома':'Нет дома'}</span></div></div>`; ]]]",
    "styles": {
        "card": [
            {"background": "rgba(10,20,34,0.80)!important"},
            {"border": "1px solid rgba(0,229,255,0.28)!important"},
            {"border-radius": "14px!important"},
            {"padding": "8px 10px"},
        ],
        "label": [{"width": "100%"}],
    },
    "style": {"left": "63.8%", "top": "10.5%", "width": "16.5%"},
}

vacuum_card_mod = {
    "style": """
{% set r = states('sensor.pylik_current_room') | lower %}
{% set pos = {'left': '61.2%', 'top': '51.5%'} %}
{% if 'гостин' in r or 'зал' in r %}{% set pos = {'left': '46%', 'top': '38%'} %}
{% elif 'кухн' in r %}{% set pos = {'left': '46%', 'top': '72%'} %}
{% elif 'спальн' in r %}{% set pos = {'left': '63%', 'top': '33%'} %}
{% elif 'кабинет' in r %}{% set pos = {'left': '63%', 'top': '80%'} %}
{% elif 'коридор' in r %}{% set pos = {'left': '57%', 'top': '55%'} %}
{% endif %}
:host {
  left: {{ pos.left }} !important;
  top: {{ pos.top }} !important;
  transition: left 1.5s ease, top 1.5s ease !important;
}
"""
}

elements = [
    # Анимированные SVG-слои (под иконками!)
    terrace_garland_overlay,
    tv_glow_overlay,
    bedroom_curtain_overlay,
    headboard_led_overlay,
    kitchen_flood_overlay,
    terrace_door_overlay,
    entry_door_overlay,
    sconce_halo("switch.lumi_lumi_switch_l2aeu1_vykliuchatel", "41.5%", "34.5%", "left"),
    sconce_halo("switch.lumi_lumi_switch_l2aeu1_vykliuchatel_2", "41.5%", "42.0%", "left"),
    sconce_halo("switch.bra_vykliuchatel", "51.0%", "73.5%", "right"),
    sconce_halo("switch.bra_vykliuchatel_2", "51.0%", "80.5%", "right"),

    # 0. Терраса
    el("light.ulitsa_umnoe_rele_terassa", "41%", "12%", "mdi:outdoor-lamp", "Терраса 1 (Гирлянда)"),
    el("light.ulitsa_umnoe_rele_terassa_2", "50.5%", "12%", "mdi:outdoor-lamp", "Терраса 2"),
    el("binary_sensor.ulitsa_datchik_prisutstviia_ulitsa_zaniatost", "46%", "14%", "mdi:motion-sensor", "Присутствие терраса", "fp_motion"),
    el("binary_sensor.unknown", "46%", "21.5%", "mdi:door-closed", "Дверь на террасу", "fp_door"),

    # 1. Туалет / Ванная
    el("binary_sensor.lumi_lumi_motion_agl02_zaniatost", "30.2%", "30.5%", "mdi:motion-sensor", "Движение и освещённость (Ванная)", "fp_motion"),
    el("switch.rozetka_ventiliator", "35.4%", "30.5%", "mdi:fan", "Вытяжной вентилятор", "fp_fan"),
    el("sensor.lumi_lumi_weather_temperatura_2", "31.8%", "39.5%", "mdi:thermometer", "Климат (Ванная)", "fp_pill", label="[[[ const t=parseFloat(states['sensor.lumi_lumi_weather_temperatura_2']?.state); const h=parseFloat(states['sensor.lumi_lumi_weather_vlazhnost_2']?.state); return `${isNaN(t)?'—':t.toFixed(1)}° ${isNaN(h)?'—':Math.round(h)}%`; ]]]", triggers_update=["sensor.lumi_lumi_weather_temperatura_2", "sensor.lumi_lumi_weather_vlazhnost_2"]),
    el("switch.unknown", "32.5%", "47.2%", "mdi:vanity-light", "Свет над зеркалом"),

    # 2. Вход / Прихожая
    el("lock.gostinaia_zamok_vkhodnoi_dveri", "31.5%", "68%", "mdi:lock", "Замок входной двери", "fp_door"),
    el("binary_sensor.datchik_dveri_vkhod", "35.4%", "68%", "mdi:door-closed", "Входная дверь", "fp_door"),

    # 3. Зал
    el("light.kabinet_torsher", "40.2%", "26.5%", "mdi:floor-lamp", "Торшер"),
    el("switch.lumi_lumi_switch_l2aeu1_vykliuchatel", "39.2%", "34.5%", "mdi:wall-sconce", "Бра 1 (Зал)"),
    el("switch.lumi_lumi_switch_l2aeu1_vykliuchatel_2", "39.2%", "42%", "mdi:wall-sconce", "Бра 2 (Зал)"),
    el("climate.ochistitel_vozdukha", "42%", "49.5%", "mdi:air-purifier", "Очиститель воздуха", "fp_pill", label="[[[ const pm=states['sensor.ochistitel_vozdukha_uroven_chastits_pm2_5']?.state; return `PM ${pm??'—'}`; ]]]", triggers_update=["climate.ochistitel_vozdukha", "sensor.ochistitel_vozdukha_uroven_chastits_pm2_5"]),
    el("light.gostinaia_tv_backlight_3_lite", "52.6%", "35.5%", "mdi:television-ambient-light", "Govee подсветка ТВ", "fp_cyan"),
    el(
        "media_player.smart_tv_pro_3", "52.6%", "41.5%", "mdi:television", "ТВ 55C765", "fp_base",
        tap_action={"action": "more-info"},
        triggers_update=["media_player.smart_tv_pro_3", "media_player.smart_tv_pro_2", "remote.smart_tv_pro"],
        styles={
            "card": [
                {"background": "[[[ return (states['media_player.smart_tv_pro_2']?.state === 'on' || states['remote.smart_tv_pro']?.state === 'on') ? 'rgba(0,229,255,0.32)!important' : 'rgba(10,20,34,0.82)!important'; ]]]"},
                {"border": "[[[ return (states['media_player.smart_tv_pro_2']?.state === 'on' || states['remote.smart_tv_pro']?.state === 'on') ? '1.5px solid #00e5ff!important' : '1px solid rgba(0,229,255,0.45)!important'; ]]]"},
                {"animation": "[[[ return (states['media_player.smart_tv_pro_2']?.state === 'on' || states['remote.smart_tv_pro']?.state === 'on') ? 'fpCyanPulse 2.0s ease-in-out infinite' : 'none'; ]]]"},
            ],
            "icon": [{"color": "[[[ return (states['media_player.smart_tv_pro_2']?.state === 'on' || states['remote.smart_tv_pro']?.state === 'on') ? '#00e5ff' : '#7dd8e8'; ]]]"}],
        },
    ),
    el("media_player.yandex_station_xb000000000000027121000295b158f4", "52.6%", "47.8%", "mdi:speaker", "Яндекс Станция Макс", "fp_base", tap_action={"action": "more-info"}, state=[{"value": "playing", "styles": {"card": [{"background": "rgba(156,39,176,0.36)!important"}, {"border": "1.5px solid #ce93d8!important"}, {"animation": "fpPurplePulse 1.8s ease-in-out infinite"}], "icon": [{"color": "#ce93d8"}]}}]),
    el("sensor.lumi_lumi_sensor_ht_agl02_temperatura", "51.8%", "53.5%", "mdi:thermometer", "Климат (Зал)", "fp_pill", label="[[[ const t=parseFloat(states['sensor.lumi_lumi_sensor_ht_agl02_temperatura']?.state); const h=parseFloat(states['sensor.lumi_lumi_sensor_ht_agl02_vlazhnost']?.state); return `${isNaN(t)?'—':t.toFixed(1)}° ${isNaN(h)?'—':Math.round(h)}%`; ]]]", triggers_update=["sensor.lumi_lumi_sensor_ht_agl02_temperatura", "sensor.lumi_lumi_sensor_ht_agl02_vlazhnost"]),
    el("camera.kladovka_videoregistrator_gostinaia", "52.8%", "24%", "mdi:cctv", "Камера Зал", "fp_cyan", tap_action={"action": "more-info"}),

    # 4. Кухня
    el("switch.aqara_lumi_switch_acn058_vykliuchatel_3", "46.5%", "89%", "mdi:light-recessed", "Рабочая поверхность (Кухня)"),
    el("switch.aqara_lumi_switch_acn058_vykliuchatel", "47.2%", "76%", "mdi:ceiling-light", "Свет над столом"),
    el("switch.aqara_lumi_switch_acn058_vykliuchatel_2", "40.2%", "80%", "mdi:lightbulb-on", "Свет над мойкой"),
    el("binary_sensor.datchik_protechki", "40.2%", "86.5%", "mdi:water-check", "Датчик протечки", "fp_alert", state=[{"value": "on", "icon": "mdi:water-alert"}]),
    el("switch.bra_vykliuchatel", "53.2%", "73.5%", "mdi:wall-sconce", "Бра 1 (Кухня)"),
    el("switch.bra_vykliuchatel_2", "53.2%", "80.5%", "mdi:wall-sconce", "Бра 2 (Кухня)"),

    # 5. Спальня
    el("switch.spalnia_rozetka_konditsioner", "56.6%", "23%", "mdi:air-conditioner", "Кондиционер (розетка)", "fp_cyan"),
    el("binary_sensor.aqara_motion_and_light_sensor_p2_zaniatost", "56.6%", "28.5%", "mdi:motion-sensor", "Датчик движения P2 (Спальня)", "fp_motion"),
    el("cover.spalnia_motor_dlia_shtor", "60.8%", "26.5%", "mdi:curtains-closed", "Шторы (Спальня)", "fp_base", state=[{"value": "open", "icon": "mdi:curtains", "styles": {"card": [{"background": "rgba(255,170,0,0.34)!important"}, {"border": "1.5px solid #ffc400!important"}], "icon": [{"color": "#ffca28"}]}}]),
    el("input_boolean.uvlazhnitel_spalnia_rabotaet", "56.5%", "34.8%", "mdi:air-humidifier", "Увлажнитель воздуха", "fp_cyan", tap_action={"action": "call-service", "service": "script.turn_on", "service_data": {"entity_id": "[[[ return entity?.state === 'on' ? 'script.uvlazhnitel_spalnia_vykliuchit' : 'script.uvlazhnitel_spalnia_vkliuchit'; ]]]"}}),
    el("switch.lumi_lumi_switch_l1aeu1_2", "61.2%", "41%", "mdi:ceiling-light", "Свет спальня"),
    el("light.spalnia_podstvetka", "68.5%", "34.5%", "mdi:led-strip-variant", "Подсветка изголовья", "fp_cyan"),

    # 6. Кладовка
    el(
        "vacuum.pylik", "61.2%", "51.5%", "mdi:robot-vacuum", "Робот-пылесос", "fp_base",
        tap_action={"action": "more-info"},
        card_mod=vacuum_card_mod,
        state=[{"value": "cleaning", "spin": True, "styles": {"card": [{"background": "rgba(0,229,255,0.34)!important"}, {"border": "1.5px solid #00e5ff!important"}, {"animation": "fpCyanPulse 1.8s ease-in-out infinite"}], "icon": [{"color": "#00e5ff"}]}}],
    ),
    el("switch.lumi_lumi_switch_l1aeu1", "61.2%", "58.8%", "mdi:ceiling-light", "Свет кладовка"),
    el("binary_sensor.expertwifi_ebg15_internet", "67.4%", "65.8%", "mdi:router-network-wireless", "Сетевое оборудование (ротанг)", "fp_motion"),

    # 7. Кабинет
    el("light.lumi_lumi_switch_l2aeu1_osveshchenie_3", "60.5%", "78.5%", "mdi:ceiling-light", "Люстра 1 (Кабинет)"),
    el("light.lumi_lumi_switch_l2aeu1_osveshchenie_4", "65.5%", "78.5%", "mdi:ceiling-light", "Люстра 2 (Кабинет)"),
    el("light.lenta", "59.5%", "88.5%", "mdi:led-strip-variant", "Лента (Кабинет)", "fp_cyan"),
    el("light.nochnik", "67.8%", "83.5%", "mdi:lamp", "Ночник (Кабинет)", "fp_cyan"),

    # Ниша над спальней + боковые панели
    top_niche_clock,
    *left_panels,
    *right_panels,
]

dashboard_config = {
    "button_card_templates": button_card_templates,
    "kiosk_mode": {
        "mobile_settings": {
            "custom_width": 1280,
            "hide_header": False,
            "hide_sidebar": True,
        }
    },
    "title": "3D План",
    "views": [
        {
            "title": "3D План",
            "path": "plan",
            "type": "panel",
            "theme": "ios-dark-mode-dark-blue",
            "background": 'center / cover no-repeat fixed url("/local/new-year-scene.svg")',
            "cards": [
                {
                    "type": "picture-elements",
                    "image": "/local/floorplan_v3_transparent.png?v=4",
                    "card_mod": {
                        "style": 'ha-card{background:center / cover no-repeat url("/local/new-year-scene.svg")!important;border:none!important;box-shadow:none!important;border-radius:0!important;max-height:calc(100vh - 56px)!important;overflow:hidden!important;display:flex!important;align-items:center!important;justify-content:center!important;} #root{width:100%!important;max-width:calc((100vh - 56px) * 1.7778)!important;margin:0 auto!important;background:transparent!important;}'
                    },
                    "elements": elements,
                }
            ],
        }
    ],
}

repo_root = Path(__file__).resolve().parent.parent
out_dir = repo_root / "dashboards"
out_dir.mkdir(parents=True, exist_ok=True)
out_json = out_dir / "floorplan-3d.json"
out_json.write_text(json.dumps(dashboard_config, ensure_ascii=False, indent=2), encoding="utf-8")
try:
    import yaml
    out_yaml = out_dir / "floorplan-3d.yaml"
    out_yaml.write_text(yaml.safe_dump(dashboard_config, allow_unicode=True, sort_keys=False), encoding="utf-8")
    print(f"Wrote {len(elements)} elements to {out_json} and {out_yaml}")
except ImportError:
    print(f"Wrote {len(elements)} elements to {out_json} (install pyyaml to also export YAML)")
