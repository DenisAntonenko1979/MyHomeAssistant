import json
from pathlib import Path

# Exact 90° CCW rotation transform from v3 (1344x756) -> v4 (1344x756)
_SW, _SH = 1344, 756
_X0, _Y0, _X1, _Y1 = 369, 27, 976, 729
_CROP_W = _X1 - _X0  # 607
_OX, _OY = 309, 64
_SCALE = 1.0327635327635327


def rot90(left_pct: float, top_pct: float) -> tuple[str, str]:
    """Transform (left%, top%) on v3 image to exact (left%, top%) on 90° CCW rotated v4 image."""
    u = left_pct / 100.0 * _SW - _X0
    v = top_pct / 100.0 * _SH - _Y0
    x_new = _OX + v * _SCALE
    y_new = _OY + (_CROP_W - u) * _SCALE
    return f"{x_new / _SW * 100:.2f}%", f"{y_new / _SH * 100:.2f}%"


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


def el_rot(entity, v3_left, v3_top, icon, tooltip, template="fp_icon", **extra):
    lx, ty = rot90(v3_left, v3_top)
    d = {"type": "custom:button-card", "template": template, "entity": entity, "icon": icon, "tooltip": tooltip, "style": {"left": lx, "top": ty}}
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


def sconce_halo_rot(entity, v3_left, v3_top, v4_wall="bottom"):
    # After 90° CCW rotation: Зал sconces are on BOTTOM wall facing UP; Кухня sconces are on TOP wall facing DOWN
    lx, ty = rot90(v3_left, v3_top)
    cy = "82%" if v4_wall == "bottom" else "18%"
    gid = f"g_{entity.replace('.', '_')}"
    svg = (
        f'<svg viewBox="0 0 100 100" style="width:100%;height:auto;display:block;overflow:visible;">'
        f'<defs><radialGradient id="{gid}" cx="50%" cy="{cy}" r="58%">'
        '<stop offset="0%" stop-color="rgba(255,205,70,0.72)"/>'
        '<stop offset="48%" stop-color="rgba(255,175,30,0.32)"/>'
        '<stop offset="100%" stop-color="rgba(255,160,0,0)"/>'
        f'</radialGradient></defs>'
        f'<circle class="sh" cx="50" cy="50" r="50" fill="url(#{gid})"/>'
        '</svg>'
    )
    return svg_overlay(
        entity, lx, ty, "7.0%",
        f"[[[ return entity?.state === 'on' ? `{svg}` : ''; ]]]",
        extra_styles="@keyframes shBreathe{0%,100%{opacity:.78;}50%{opacity:1;}} .sh{animation:shBreathe 2.6s ease-in-out infinite;}",
    )


def s_tile(entity, icon, name, tap_action=None, alert=False, door=False, on_color="#ffca28", compact=False, show_toggle_label=False, active_spin=False):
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
        if active_spin:
            states.append({"value": "active", "spin": True, "styles": {"card": [{"background": "rgba(0,184,212,0.34)"}, {"border": "1.5px solid #00e5ff"}], "icon": [{"color": "#80f4ff"}]}})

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


def s_panel(label_js, cards, left, top, width="21.2%", columns=2, extra_html=None, pulse_entity=None):
    areas = '"l" "extra" "body"' if extra_html else '"l" "body"'
    rows = "auto auto auto" if extra_html else "auto auto"
    cf = {"body": {"card": {"type": "grid", "columns": columns, "square": False, "cards": cards}}}
    cfs = {"body": [{"width": "100%"}]}
    if extra_html:
        cf["extra"] = extra_html
        cfs["extra"] = [{"width": "100%"}]
    card_styles = [
        {"background": "rgba(10,20,34,0.82)!important"},
        {"border": f"[[[ return states['{pulse_entity}']?.state === 'on' ? '1.5px solid #00e676!important' : '1px solid rgba(0,229,255,0.28)!important'; ]]]" if pulse_entity else "1px solid rgba(0,229,255,0.28)!important"},
        {"border-radius": "14px!important"},
        {"padding": "8px 9px 7px"},
        {"box-shadow": "0 4px 16px rgba(0,0,0,0.45)"},
        {"cursor": "default"},
        {"width": "100%"},
    ]
    if pulse_entity:
        card_styles.append({"animation": f"[[[ return states['{pulse_entity}']?.state === 'on' ? 'fpGatePulse 1.6s ease-in-out infinite' : 'none'; ]]]"})
    return {
        "type": "custom:button-card",
        "show_icon": False,
        "show_name": False,
        "show_state": False,
        "show_label": True,
        "label": label_js,
        "triggers_update": "all",
        "tap_action": {"action": "none"},
        "extra_styles": "@keyframes fpShimmer{0%{background-position:200% 0;}100%{background-position:-200% 0;}} @keyframes fpGatePulse{0%,100%{box-shadow:0 0 10px rgba(0,230,118,0.45);}50%{box-shadow:0 0 26px rgba(0,230,118,0.95);}}",
        "custom_fields": cf,
        "styles": {
            "card": card_styles,
            "grid": [{"grid-template-areas": areas}, {"grid-template-columns": "1fr"}, {"grid-template-rows": rows}, {"row-gap": "6px"}],
            "label": [{"width": "100%"}, {"justify-self": "stretch"}, {"text-align": "left"}],
            "custom_fields": cfs,
        },
        "style": {"left": left, "top": top, "width": width},
    }


# ==================== ROTATED (90° CCW) SVG ANIMATED OVERLAYS ====================

# 1. Гирлянда по периметру террасы (теперь терраса СЛЕВА: внешние стороны top, left, bottom!)
gb_on, gb_off = [], []
for i, y in enumerate(range(10, 195, 18)):
    c = ["#ffd54f", "#ffab00", "#fff59d"][i % 3]
    gb_on.append(f'<circle class="gb" cx="8" cy="{y}" r="3.6" fill="{c}" style="animation-delay:{(i*0.27)%2:.2f}s"/>')
    gb_off.append(f'<circle cx="8" cy="{y}" r="3.0" fill="rgba(165,180,195,0.45)" stroke="rgba(45,55,65,0.85)" stroke-width="0.9"/>')
for i, x in enumerate(range(26, 98, 22)):
    c1, c2 = ["#ffab00", "#ffd54f", "#fff59d"][i % 3], ["#fff59d", "#ffd54f", "#ffab00"][i % 3]
    gb_on.append(f'<circle class="gb" cx="{x}" cy="8" r="3.6" fill="{c1}" style="animation-delay:{(i*0.35+0.4)%2:.2f}s"/>')
    gb_on.append(f'<circle class="gb" cx="{x}" cy="192" r="3.6" fill="{c2}" style="animation-delay:{(i*0.31+0.8)%2:.2f}s"/>')
    gb_off.append(f'<circle cx="{x}" cy="8" r="3.0" fill="rgba(165,180,195,0.45)" stroke="rgba(45,55,65,0.85)" stroke-width="0.9"/>')
    gb_off.append(f'<circle cx="{x}" cy="192" r="3.0" fill="rgba(165,180,195,0.45)" stroke="rgba(45,55,65,0.85)" stroke-width="0.9"/>')

garland_svg_on = '<svg viewBox="0 0 105 200" style="width:100%;height:auto;display:block;overflow:visible;"><path d="M100,8 L8,8 L8,192 L100,192" fill="none" stroke="rgba(255,213,79,0.75)" stroke-width="1.8"/>' + "".join(gb_on) + "</svg>"
garland_svg_off = '<svg viewBox="0 0 105 200" style="width:100%;height:auto;display:block;overflow:visible;"><path d="M100,8 L8,8 L8,192 L100,192" fill="none" stroke="rgba(55,65,78,0.85)" stroke-width="1.5"/>' + "".join(gb_off) + "</svg>"

gx, gy = rot90(46.2, 11.2)
terrace_garland_overlay = svg_overlay(
    "light.ulitsa_umnoe_rele_terassa", gx, gy, "8.9%",
    f"[[[ return entity?.state === 'on' ? `{garland_svg_on}` : `{garland_svg_off}`; ]]]",
    extra_styles="@keyframes fpTwinkle{0%,100%{opacity:.35;filter:drop-shadow(0 0 2px #ffab00);}50%{opacity:1;filter:drop-shadow(0 0 10px #fff176);}} .gb{animation:fpTwinkle 1.6s ease-in-out infinite;}",
)

# 2. Свечение экрана ТВ в зале (после поворота 90° CCW ТВ на ВЕРХНЕЙ стене Зала и светит ВНИЗ!)
tv_cone_svg = (
    '<svg viewBox="0 0 180 120" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<defs><radialGradient id="tvg" cx="50%" cy="0%" r="85%">'
    '<stop offset="0%" stop-color="rgba(0,229,255,0.82)"/>'
    '<stop offset="45%" stop-color="rgba(64,196,255,0.38)"/>'
    '<stop offset="100%" stop-color="rgba(0,229,255,0)"/>'
    '</radialGradient></defs>'
    '<polygon class="tvs" points="28,0 152,0 180,120 0,120" fill="url(#tvg)"/>'
    '</svg>'
)
tvx, tvy = rot90(48.2, 41.5)
tv_glow_overlay = svg_overlay(
    "media_player.smart_tv_pro_2", tvx, tvy, "11.5%",
    f"[[[ const on = ['on','playing','paused'].includes(states['media_player.smart_tv_pro_2']?.state) || states['remote.smart_tv_pro']?.state === 'on' || ['on','playing','paused'].includes(states['media_player.smart_tv_pro_3']?.state) || states['binary_sensor.55c765_screen']?.state === 'on'; return on ? `{tv_cone_svg}` : ''; ]]]",
    extra_styles="@keyframes fpTv{0%,100%{opacity:.62;filter:hue-rotate(0deg);}33%{opacity:1;filter:hue-rotate(22deg);}66%{opacity:.72;filter:hue-rotate(-18deg);}} .tvs{animation:fpTv 2.6s ease-in-out infinite;}",
    triggers=["media_player.smart_tv_pro_2", "remote.smart_tv_pro", "media_player.smart_tv_pro_3", "binary_sensor.55c765_screen"],
)

# 3. Анимированная штора в спальне (после поворота 90° CCW окно на ЛЕВОЙ стене Спальни, штора вертикальная!)
cx, cy = rot90(61.0, 21.6)
bedroom_curtain_overlay = svg_overlay(
    "cover.spalnia_motor_dlia_shtor", cx, cy, "2.1%",
    """[[[
      const st = entity?.state;
      const pos = st === 'opening' ? 100 : (st === 'closing' ? 0 : (entity?.attributes?.current_position ?? (st === 'open' ? 100 : 0)));
      const h = Math.round(18 + (100 - pos) * 0.80);
      const y0 = 100 - h;
      const col = pos < 20 ? '#00e5ff' : '#ffca28';
      return `<svg viewBox="0 0 28 100" style="width:100%;height:auto;display:block;overflow:visible;">
        <defs><pattern id="pl" width="28" height="8" patternUnits="userSpaceOnUse">
          <rect width="28" height="4" fill="rgba(165,195,208,0.95)"/>
          <rect y="4" width="28" height="4" fill="rgba(115,148,164,0.95)"/>
        </pattern></defs>
        <line x1="3" y1="0" x2="3" y2="100" stroke="rgba(255,255,255,0.45)" stroke-width="2"/>
        <rect x="5" y="${y0}" width="20" height="${h}" rx="3" fill="url(#pl)" stroke="${col}" stroke-width="1.8" style="transition:all 2.8s ease-in-out;"/>
      </svg>`;
    ]]]""",
)

# 4. Подсветка изголовья в спальне (после поворота 90° CCW изголовье на ВЕРХНЕЙ стене Спальни — горизонтальная!)
hb_leds_on = "".join(
    f'<circle class="hb" cx="{x}" cy="12" r="3.2" fill="{["#00e5ff","#80f4ff","#40c4ff"][i%3]}" style="animation-delay:{(i*0.25)%1.8:.2f}s"/>'
    for i, x in enumerate(range(12, 114, 14))
)
hb_leds_off = "".join(
    f'<circle cx="{x}" cy="12" r="2.5" fill="rgba(140,160,175,0.45)" stroke="rgba(45,55,65,0.8)" stroke-width="0.8"/>'
    for x in range(12, 114, 14)
)
hb_svg_on = (
    '<svg viewBox="0 0 124 36" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<defs><linearGradient id="hbg" x1="0%" y1="0%" x2="0%" y2="100%">'
    '<stop offset="0%" stop-color="rgba(0,229,255,0.72)"/>'
    '<stop offset="100%" stop-color="rgba(0,229,255,0)"/>'
    '</linearGradient></defs>'
    '<rect class="hba" x="6" y="10" width="112" height="26" rx="4" fill="url(#hbg)"/>'
    '<line x1="8" y1="12" x2="116" y2="12" stroke="rgba(0,229,255,0.85)" stroke-width="2"/>'
    + hb_leds_on + "</svg>"
)
hb_svg_off = (
    '<svg viewBox="0 0 124 36" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<line x1="8" y1="12" x2="116" y2="12" stroke="rgba(60,72,85,0.8)" stroke-width="1.6"/>'
    + hb_leds_off + "</svg>"
)
hbx, hby = rot90(69.8, 34.5)
headboard_led_overlay = svg_overlay(
    "light.spalnia_podstvetka", hbx, hby, "11.5%",
    f"[[[ return entity?.state === 'on' ? `{hb_svg_on}` : `{hb_svg_off}`; ]]]",
    extra_styles="@keyframes hbGlow{0%,100%{opacity:.45;filter:drop-shadow(0 0 3px #00e5ff);}50%{opacity:1;filter:drop-shadow(0 0 10px #80f4ff);}} .hb{animation:hbGlow 1.8s ease-in-out infinite;} .hba{animation:hbGlow 2.4s ease-in-out infinite;}",
)

# 5. Анимация протечки воды на кухне (видна только при тревоге)
flood_svg = (
    '<svg viewBox="0 0 160 160" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<circle class="fw1" cx="80" cy="80" r="68" fill="rgba(0,176,255,0.34)" stroke="rgba(64,196,255,0.9)" stroke-width="3"/>'
    '<circle class="fw2" cx="80" cy="80" r="68" fill="rgba(0,145,234,0.24)" stroke="rgba(128,216,255,0.85)" stroke-width="2.5"/>'
    '<rect x="24" y="66" width="112" height="28" rx="14" fill="rgba(213,0,0,0.92)" stroke="#ff8a80" stroke-width="2"/>'
    '<text x="80" y="85" text-anchor="middle" fill="#fff" font-size="13" font-weight="800">💧 ПРОТЕЧКА!</text>'
    '</svg>'
)
flx, fly = rot90(44.0, 84.0)
kitchen_flood_overlay = svg_overlay(
    "binary_sensor.datchik_protechki", flx, fly, "10.5%",
    f"[[[ return entity?.state === 'on' ? `{flood_svg}` : ''; ]]]",
    extra_styles="@keyframes fwRip{0%{transform:scale(.35);opacity:.95;}100%{transform:scale(1.15);opacity:.08;}} .fw1,.fw2{transform-origin:80px 80px;animation:fwRip 2.0s ease-out infinite;} .fw2{animation-delay:1.0s;}",
)

# 6. Графическое наложение открытых дверей (повёрнуто на 90° CCW)
# Дверь на террасу (слева, открывается вправо в Зал)
terrace_door_open_svg = (
    '<svg viewBox="0 0 65 80" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<rect x="2" y="12" width="8" height="56" rx="2" fill="rgba(20,28,38,0.85)"/>'
    '<path d="M10,14 A52,52 0 0,1 55,52" fill="rgba(255,82,82,0.22)" stroke="#ff5252" stroke-width="2" stroke-dasharray="4 3"/>'
    '<line x1="6" y1="66" x2="54" y2="46" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round" style="filter:drop-shadow(3px 2px 4px rgba(0,0,0,0.65));"/>'
    '<line x1="6" y1="66" x2="54" y2="46" stroke="#90caf9" stroke-width="2" stroke-linecap="round"/>'
    '</svg>'
)
tdx, tdy = rot90(46.0, 24.2)
terrace_door_overlay = svg_overlay(
    "binary_sensor.unknown", tdx, tdy, "4.2%",
    f"[[[ return entity?.state === 'on' ? `{terrace_door_open_svg}` : ''; ]]]",
)

# Входная дверь (справа от Прихожей внизу, открывается влево в Прихожую)
entry_door_open_svg = (
    '<svg viewBox="0 0 65 80" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<rect x="55" y="12" width="8" height="56" rx="2" fill="rgba(20,28,38,0.85)"/>'
    '<path d="M55,14 A52,52 0 0,0 10,52" fill="rgba(255,82,82,0.24)" stroke="#ff5252" stroke-width="2" stroke-dasharray="4 3"/>'
    '<line x1="59" y1="66" x2="11" y2="46" stroke="#f5f5f5" stroke-width="6" stroke-linecap="round" style="filter:drop-shadow(-3px 2px 4px rgba(0,0,0,0.65));"/>'
    '<line x1="59" y1="66" x2="11" y2="46" stroke="#b0bec5" stroke-width="2" stroke-linecap="round"/>'
    '</svg>'
)
edx, edy = rot90(33.6, 66.0)
entry_door_overlay = svg_overlay(
    "binary_sensor.datchik_dveri_vkhod", edx, edy, "4.0%",
    f"[[[ return entity?.state === 'on' ? `{entry_door_open_svg}` : ''; ]]]",
)

# 7. Поток прохладного воздуха от кондиционера в спальне (идёт вправо-вверх к кровати)
ac_svg = (
    '<svg viewBox="0 0 110 80" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<path class="ac1" d="M6,64 Q36,48 56,52 T102,26" fill="none" stroke="#64f4ff" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="14 10"/>'
    '<path class="ac2" d="M12,74 Q42,58 64,62 T106,40" fill="none" stroke="#80f4ff" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="12 10"/>'
    '<path class="ac3" d="M4,52 Q30,36 52,40 T94,14" fill="none" stroke="#40c4ff" stroke-width="2.0" stroke-linecap="round" stroke-dasharray="10 10"/>'
    '</svg>'
)
acx, acy = rot90(59.6, 25.5)
ac_airflow_overlay = svg_overlay(
    "switch.spalnia_rozetka_konditsioner", acx, acy, "7.8%",
    f"[[[ return entity?.state === 'on' ? `{ac_svg}` : ''; ]]]",
    extra_styles="@keyframes fpAc{0%{stroke-dashoffset:48;opacity:.25;}50%{opacity:.92;}100%{stroke-dashoffset:0;opacity:.25;}} .ac1{animation:fpAc 1.7s linear infinite;} .ac2{animation:fpAc 1.9s .4s linear infinite;} .ac3{animation:fpAc 2.1s .8s linear infinite;}",
)

# 8. Пар от увлажнителя в спальне
mist_svg = (
    '<svg viewBox="0 0 80 90" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<defs><radialGradient id="mg"><stop offset="0%" stop-color="rgba(225,248,255,0.85)"/><stop offset="100%" stop-color="rgba(225,248,255,0)"/></radialGradient></defs>'
    '<circle class="ms1" cx="32" cy="72" r="14" fill="url(#mg)"/>'
    '<circle class="ms2" cx="48" cy="76" r="12" fill="url(#mg)"/>'
    '<circle class="ms3" cx="40" cy="70" r="16" fill="url(#mg)"/>'
    '</svg>'
)
mx, my = rot90(58.5, 34.8)
humidifier_mist_overlay = svg_overlay(
    "input_boolean.uvlazhnitel_spalnia_rabotaet", mx, my, "5.2%",
    f"[[[ return entity?.state === 'on' ? `{mist_svg}` : ''; ]]]",
    extra_styles="@keyframes fpMist{0%{transform:translateY(0) scale(.6);opacity:0;}25%{opacity:.85;}100%{transform:translateY(-48px) scale(1.45);opacity:0;}} .ms1{animation:fpMist 2.6s ease-out infinite;} .ms2{animation:fpMist 2.9s .9s ease-out infinite;} .ms3{animation:fpMist 3.2s 1.7s ease-out infinite;}",
)

# 9. Звуковые волны от Яндекс Станции Макс (при playing)
station_svg = (
    '<svg viewBox="0 0 120 120" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<circle class="sw1" cx="60" cy="60" r="52" fill="none" stroke="#ce93d8" stroke-width="2.6"/>'
    '<circle class="sw2" cx="60" cy="60" r="52" fill="none" stroke="#00e5ff" stroke-width="2.2"/>'
    '<circle class="sw3" cx="60" cy="60" r="52" fill="none" stroke="#ea80fc" stroke-width="2.0"/>'
    '</svg>'
)
stx, sty = rot90(52.6, 47.8)
station_waves_overlay = svg_overlay(
    "media_player.yandex_station_xb000000000000027121000295b158f4", stx, sty, "8.2%",
    f"[[[ return entity?.state === 'playing' ? `{station_svg}` : ''; ]]]",
    extra_styles="@keyframes fpWave{0%{transform:scale(.25);opacity:.95;}100%{transform:scale(1.1);opacity:0;}} .sw1,.sw2,.sw3{transform-origin:60px 60px;animation:fpWave 2.1s ease-out infinite;} .sw2{animation-delay:.7s;} .sw3{animation-delay:1.4s;}",
)

# 10. Поток чистого воздуха от очистителя в зале (цвет по PM2.5)
px, py = rot90(42.0, 49.5)
purifier_aura_overlay = svg_overlay(
    "climate.ochistitel_vozdukha", px, py, "7.8%",
    """[[[
      const st = entity?.state;
      if (!st || st === 'off' || st === 'unavailable' || st === 'unknown') return '';
      const pm = parseFloat(states['sensor.ochistitel_vozdukha_uroven_chastits_pm2_5']?.state);
      const col = isNaN(pm) || pm < 25 ? '#00e5ff' : (pm < 50 ? '#ffca28' : '#ff5252');
      return `<svg viewBox="0 0 120 120" style="width:100%;height:auto;display:block;overflow:visible;">
        <circle class="pa1" cx="60" cy="60" r="50" fill="none" stroke="${col}" stroke-width="2.2" stroke-dasharray="10 8"/>
        <circle class="pa2" cx="60" cy="60" r="50" fill="none" stroke="${col}" stroke-width="1.8"/>
      </svg>`;
    ]]]""",
    extra_styles="@keyframes fpPur{0%{transform:scale(.3);opacity:.85;}100%{transform:scale(1.08);opacity:0;}} .pa1,.pa2{transform-origin:60px 60px;animation:fpPur 2.8s ease-out infinite;} .pa2{animation-delay:1.4s;}",
    triggers=["climate.ochistitel_vozdukha", "sensor.ochistitel_vozdukha_uroven_chastits_pm2_5"],
)

# 11. Радарная волна присутствия/движения
def motion_radar_rot(entity, v3_left, v3_top):
    lx, ty = rot90(v3_left, v3_top)
    radar_svg = (
        '<svg viewBox="0 0 100 100" style="width:100%;height:auto;display:block;overflow:visible;">'
        '<circle class="mr1" cx="50" cy="50" r="44" fill="none" stroke="#00e676" stroke-width="2.2"/>'
        '<circle class="mr2" cx="50" cy="50" r="44" fill="none" stroke="#69f0ae" stroke-width="1.6"/>'
        '</svg>'
    )
    return svg_overlay(
        entity, lx, ty, "6.5%",
        f"[[[ return entity?.state === 'on' ? `{radar_svg}` : ''; ]]]",
        extra_styles="@keyframes fpRad{0%{transform:scale(.25);opacity:.9;}100%{transform:scale(1.1);opacity:0;}} .mr1,.mr2{transform-origin:50px 50px;animation:fpRad 2.2s ease-out infinite;} .mr2{animation-delay:1.1s;}",
    )

# 12. Живые осадки по реальной погоде (дождь / ливень / сильный снег / гроза поверх фона)
_rain_lines = "".join(
    f'<line class="rn{(i%3)+1}" x1="{(i*59)%1344}" y1="-30" x2="{((i*59)%1344)-16}" y2="10" stroke="rgba(160,220,255,0.58)" stroke-width="1.8" stroke-linecap="round" style="animation-delay:{(i*0.17)%1.4:.2f}s"/>'
    for i in range(24)
)
_snow_dots = "".join(
    f'<circle class="sn{(i%2)+1}" cx="{(i*77)%1344}" cy="-20" r="{3.2+(i%3)*1.1:.1f}" fill="rgba(255,255,255,0.85)" style="animation-delay:{(i*0.55)%6:.2f}s"/>'
    for i in range(18)
)
weather_precip_overlay = svg_overlay(
    "weather.yandex_weather", "50%", "50%", "100%",
    f"""[[[
      const s = entity?.state;
      if (['rainy','pouring','lightning-rainy'].includes(s)) {{
        const fl = s === 'lightning-rainy' ? '<rect class="lfl" width="1344" height="756" fill="rgba(220,240,255,0.45)"/>' : '';
        return `<svg viewBox="0 0 1344 756" style="width:100%;height:auto;display:block;overflow:hidden;">${{fl}}{_rain_lines}</svg>`;
      }}
      if (['snowy','snowy-rainy'].includes(s)) {{
        return `<svg viewBox="0 0 1344 756" style="width:100%;height:auto;display:block;overflow:hidden;">{_snow_dots}</svg>`;
      }}
      return '';
    ]]]""",
    extra_styles=(
        "@keyframes fpRain{0%{transform:translate(0,0);opacity:0;}15%{opacity:.85;}85%{opacity:.7;}100%{transform:translate(-110px,790px);opacity:0;}}"
        "@keyframes fpSnowH{0%{transform:translate(0,0);opacity:0;}12%{opacity:.9;}88%{opacity:.8;}100%{transform:translate(45px,780px);opacity:0;}}"
        "@keyframes fpFlash{0%,92%,100%{opacity:0;}94%{opacity:.65;}96%{opacity:0;}98%{opacity:.4;}}"
        ".rn1{animation:fpRain 1.05s linear infinite;} .rn2{animation:fpRain 1.25s linear infinite;} .rn3{animation:fpRain 0.9s linear infinite;}"
        ".sn1{animation:fpSnowH 5.5s linear infinite;} .sn2{animation:fpSnowH 7.2s linear infinite;} .lfl{animation:fpFlash 7s ease-in-out infinite;}"
    ),
)


# 13. Интерактивная Новогодняя Ёлка в Зале (ИК через Aqara Matter: script.elka_vkliuchit / script.elka_vykliuchit)
_tree_svg_on = (
    '<svg viewBox="0 0 120 135" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<defs>'
    '<radialGradient id="trHalo"><stop offset="0%" stop-color="rgba(255,213,79,0.68)"/><stop offset="55%" stop-color="rgba(255,171,0,0.22)"/><stop offset="100%" stop-color="rgba(255,171,0,0)"/></radialGradient>'
    '<radialGradient id="trStar"><stop offset="0%" stop-color="#fffde7"/><stop offset="50%" stop-color="#ffd54f" stop-opacity="0.7"/><stop offset="100%" stop-color="#ffab00" stop-opacity="0"/></radialGradient>'
    '</defs>'
    '<ellipse class="trh" cx="60" cy="112" rx="52" ry="22" fill="url(#trHalo)"/>'
    '<ellipse cx="60" cy="116" rx="34" ry="11" fill="rgba(0,0,0,0.38)"/>'
    '<rect x="54" y="102" width="12" height="16" rx="3" fill="#5d3a1a"/>'
    '<polygon points="60,46 16,106 104,106" fill="#145a32" stroke="#1e8449" stroke-width="1.5"/>'
    '<polygon points="60,30 24,80 96,80" fill="#196f3d" stroke="#27ae60" stroke-width="1.5"/>'
    '<polygon points="60,16 34,56 86,56" fill="#229954" stroke="#52be80" stroke-width="1.5"/>'
    '<path d="M40,48 Q60,57 80,48 M30,72 Q60,84 90,72 M22,97 Q60,110 98,97" fill="none" stroke="#ffe082" stroke-width="2" stroke-dasharray="4 3" opacity="0.9"/>'
    '<circle class="tb1" cx="50" cy="44" r="3.6" fill="#ff5252"/>'
    '<circle class="tb2" cx="69" cy="47" r="3.6" fill="#ffd54f"/>'
    '<circle class="tb3" cx="42" cy="68" r="3.8" fill="#00e5ff"/>'
    '<circle class="tb1" cx="60" cy="65" r="3.8" fill="#ffd54f"/>'
    '<circle class="tb2" cx="77" cy="70" r="3.8" fill="#69f0ae"/>'
    '<circle class="tb3" cx="33" cy="94" r="4.0" fill="#ffd54f"/>'
    '<circle class="tb1" cx="51" cy="91" r="4.0" fill="#00e5ff"/>'
    '<circle class="tb2" cx="70" cy="94" r="4.0" fill="#ff5252"/>'
    '<circle class="tb3" cx="87" cy="96" r="4.0" fill="#ffd54f"/>'
    '<circle class="trs" cx="60" cy="14" r="16" fill="url(#trStar)"/>'
    '<polygon class="trs" points="60,3 63,11 71,11 65,16 67,24 60,19 53,24 55,16 49,11 57,11" fill="#fff59d" stroke="#ffb300" stroke-width="1"/>'
    '</svg>'
)
_tree_svg_off = (
    '<svg viewBox="0 0 120 135" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<ellipse cx="60" cy="116" rx="32" ry="10" fill="rgba(0,0,0,0.35)"/>'
    '<rect x="54" y="102" width="12" height="16" rx="3" fill="#4a2e16"/>'
    '<polygon points="60,46 16,106 104,106" fill="#0e3d22" stroke="#185a34" stroke-width="1.4"/>'
    '<polygon points="60,30 24,80 96,80" fill="#134e2c" stroke="#1e6f40" stroke-width="1.4"/>'
    '<polygon points="60,16 34,56 86,56" fill="#186036" stroke="#28824d" stroke-width="1.4"/>'
    '<circle cx="50" cy="44" r="3" fill="#546e7a"/><circle cx="69" cy="47" r="3" fill="#607d8b"/>'
    '<circle cx="42" cy="68" r="3.2" fill="#546e7a"/><circle cx="60" cy="65" r="3.2" fill="#607d8b"/><circle cx="77" cy="70" r="3.2" fill="#546e7a"/>'
    '<circle cx="33" cy="94" r="3.4" fill="#607d8b"/><circle cx="51" cy="91" r="3.4" fill="#546e7a"/><circle cx="70" cy="94" r="3.4" fill="#607d8b"/><circle cx="87" cy="96" r="3.4" fill="#546e7a"/>'
    '<polygon points="60,5 62.5,11.5 69,11.5 64,15.5 66,22 60,18 54,22 56,15.5 51,11.5 57.5,11.5" fill="#78909c" stroke="#455a64" stroke-width="1"/>'
    '</svg>'
)
tx, ty = rot90(48.0, 28.5)
christmas_tree_element = {
    "type": "custom:button-card",
    "entity": "input_boolean.elka_gorit",
    "tooltip": "Новогодняя ёлка (вкл / выкл)",
    "show_icon": False,
    "show_name": False,
    "show_state": False,
    "show_label": True,
    "tap_action": {
        "action": "call-service",
        "service": "script.turn_on",
        "service_data": {
            "entity_id": "[[[ return entity?.state === 'on' ? 'script.elka_vykliuchit' : 'script.elka_vkliuchit'; ]]]"
        },
        "haptic": "light",
    },
    "hold_action": {"action": "more-info"},
    "label": f"[[[ return entity?.state === 'on' ? `{_tree_svg_on}` : `{_tree_svg_off}`; ]]]",
    "extra_styles": (
        "@keyframes trTw{0%,100%{opacity:.4;filter:drop-shadow(0 0 2px currentColor);}50%{opacity:1;filter:drop-shadow(0 0 8px #fff59d);}}"
        "@keyframes trPulse{0%,100%{opacity:.72;transform:scale(.95);}50%{opacity:1;transform:scale(1.06);}}"
        ".tb1{animation:trTw 1.4s ease-in-out infinite;}"
        ".tb2{animation:trTw 1.8s .5s ease-in-out infinite;}"
        ".tb3{animation:trTw 2.1s 1.0s ease-in-out infinite;}"
        ".trh,.trs{transform-origin:60px 14px;animation:trPulse 2.4s ease-in-out infinite;}"
        ".trh{transform-origin:60px 112px;}"
    ),
    "styles": {
        "card": [
            {"width": "100%"},
            {"background": "transparent!important"},
            {"backdrop-filter": "none!important"},
            {"-webkit-backdrop-filter": "none!important"},
            {"border": "none!important"},
            {"box-shadow": "none!important"},
            {"padding": "0"},
            {"overflow": "visible"},
            {"cursor": "pointer"},
        ],
        "grid": [{"grid-template-areas": '"l"'}, {"grid-template-columns": "1fr"}, {"grid-template-rows": "1fr"}],
        "label": [{"width": "100%"}, {"display": "block"}],
    },
    "style": {"left": tx, "top": ty, "width": "4.8%"},
}


# 14. Всплывающее расширенное окно камер поверх 3D-плана ("Гость у калитки")
def _zoomed_cam_tile(entity: str, title: str, scale: float, origin: str):
    return {
        "type": "custom:button-card",
        "show_icon": False,
        "show_name": False,
        "show_state": False,
        "show_label": True,
        "tap_action": {"action": "none"},
        "label": f"<div style='display:flex;justify-content:space-between;align-items:center;font-size:10.5px;font-weight:700;color:#80e5ff;padding:0 2px;'><span>🎥 {title}</span><span style='color:#69f0ae;font-size:9.5px;'>🔍 {scale:.1f}x</span></div>",
        "custom_fields": {
            "feed": {
                "card": {
                    "type": "picture-entity",
                    "entity": entity,
                    "camera_view": "live",
                    "show_name": False,
                    "show_state": False,
                    "aspect_ratio": "16:9",
                    "tap_action": {"action": "more-info"},
                    "card_mod": {
                        "style": (
                            "ha-card { border-radius: 10px !important; overflow: hidden !important; border: 1px solid rgba(0,229,255,0.32) !important; background: #000 !important; }"
                            f"hui-image, ha-camera-stream {{ display: block !important; transform: scale({scale}) !important; transform-origin: {origin} !important; }}"
                        )
                    },
                }
            }
        },
        "styles": {
            "card": [
                {"background": "rgba(6,14,26,0.75)!important"},
                {"border": "1px solid rgba(0,229,255,0.22)!important"},
                {"border-radius": "12px!important"},
                {"padding": "4px 5px 5px"},
                {"width": "100%"},
                {"cursor": "default"},
            ],
            "grid": [{"grid-template-areas": '"l" "feed"'}, {"grid-template-columns": "1fr"}, {"grid-template-rows": "auto auto"}, {"row-gap": "3px"}],
            "label": [{"width": "100%"}],
            "custom_fields": {"feed": [{"width": "100%"}]},
        },
    }


gate_visitor_popup_overlay = {
    "type": "conditional",
    "conditions": [{"entity": "input_boolean.gost_u_kalitki_okno_kamer", "state": "on"}],
    "elements": [
        # Затемнённая подложка на весь экран (тап по фону закрывает окно)
        {
            "type": "custom:button-card",
            "show_icon": False,
            "show_name": False,
            "show_state": False,
            "tap_action": {
                "action": "call-service",
                "service": "input_boolean.turn_off",
                "service_data": {"entity_id": "input_boolean.gost_u_kalitki_okno_kamer"},
                "haptic": "light",
            },
            "styles": {
                "card": [
                    {"width": "100%"},
                    {"height": "100%"},
                    {"background": "rgba(3,10,20,0.76)!important"},
                    {"backdrop-filter": "blur(4px)!important"},
                    {"-webkit-backdrop-filter": "blur(4px)!important"},
                    {"border": "none!important"},
                    {"border-radius": "0!important"},
                    {"box-shadow": "none!important"},
                ]
            },
            "style": {"left": "50%", "top": "50%", "width": "100%", "height": "100%", "z-index": "98"},
        },
        # Само расширенное окно: слева большой Домофон, справа 3 приближённых камеры на калитку
        {
            "type": "custom:button-card",
            "show_icon": False,
            "show_name": False,
            "show_state": False,
            "show_label": False,
            "triggers_update": "all",
            "tap_action": {"action": "none"},
            "extra_styles": "@keyframes gvPulse{0%,100%{box-shadow:0 0 18px rgba(0,229,255,0.45);}50%{box-shadow:0 0 36px rgba(0,230,118,0.85);}}",
            "custom_fields": {
                "hdr": """[[[
                  const ev = states['sensor.gate_ai_poslednee_sobytie_gate_ai']?.state || 'Обнаружен человек у калитки';
                  const face = states['sensor.gate_ai_poslednee_litso_u_kalitki']?.state || '—';
                  return `<div style="display:flex;align-items:center;gap:10px;min-width:0;text-align:left;">
                    <span style="display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border-radius:99px;background:rgba(0,230,118,0.22);border:1px solid #00e676;color:#69f0ae;font-size:11.5px;font-weight:800;letter-spacing:.6px;flex-shrink:0;">🚨 ГОСТЬ У КАЛИТКИ</span>
                    <span style="font-size:12.5px;font-weight:700;color:#ffffff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">👤 ${face} · <span style="color:#b8e2ee;font-weight:500;">${ev}</span></span>
                  </div>`;
                ]]]""",
                "open_btn": {
                    "card": {
                        "type": "custom:button-card",
                        "icon": "mdi:gate-open",
                        "name": "Открыть калитку",
                        "show_name": True,
                        "show_icon": True,
                        "tap_action": {
                            "action": "call-service",
                            "service": "script.turn_on",
                            "service_data": {"entity_id": "script.open_hikvision_door_1"},
                            "haptic": "success",
                        },
                        "styles": {
                            "card": [
                                {"background": "#1b8a3e!important"},
                                {"border": "1.5px solid #69f0ae!important"},
                                {"border-radius": "10px!important"},
                                {"padding": "6px 12px"},
                                {"box-shadow": "0 0 14px rgba(0,230,118,0.45)"},
                            ],
                            "grid": [{"grid-template-areas": '"i n"'}, {"grid-template-columns": "auto auto"}, {"column-gap": "6px"}],
                            "icon": [{"width": "18px"}, {"color": "#ffffff"}],
                            "name": [{"font-size": "12px"}, {"font-weight": "700"}, {"color": "#ffffff"}],
                        },
                    }
                },
                "close_btn": {
                    "card": {
                        "type": "custom:button-card",
                        "icon": "mdi:close",
                        "name": "Закрыть",
                        "show_name": True,
                        "show_icon": True,
                        "tap_action": {
                            "action": "call-service",
                            "service": "input_boolean.turn_off",
                            "service_data": {"entity_id": "input_boolean.gost_u_kalitki_okno_kamer"},
                            "haptic": "light",
                        },
                        "styles": {
                            "card": [
                                {"background": "rgba(255,82,82,0.22)!important"},
                                {"border": "1px solid rgba(255,138,128,0.65)!important"},
                                {"border-radius": "10px!important"},
                                {"padding": "6px 12px"},
                            ],
                            "grid": [{"grid-template-areas": '"i n"'}, {"grid-template-columns": "auto auto"}, {"column-gap": "5px"}],
                            "icon": [{"width": "18px"}, {"color": "#ff8a80"}],
                            "name": [{"font-size": "12px"}, {"font-weight": "700"}, {"color": "#ffffff"}],
                        },
                    }
                },
                "main_cam": {
                    "card": {
                        "type": "picture-entity",
                        "entity": "camera.ulitsa_camera_doorphone",
                        "camera_view": "live",
                        "show_name": False,
                        "show_state": False,
                        "aspect_ratio": "16:9",
                        "tap_action": {"action": "more-info"},
                        "card_mod": {
                            "style": "ha-card { border-radius: 12px !important; overflow: hidden !important; border: 1.5px solid rgba(0,229,255,0.45) !important; background: #000 !important; }"
                        },
                    }
                },
                "side_cams": {
                    "card": {
                        "type": "grid",
                        "columns": 1,
                        "square": False,
                        "cards": [
                            _zoomed_cam_tile("camera.gates1_substream", "Ворота 1 (улица)", 2.0, "28% 58%"),
                            _zoomed_cam_tile("camera.hikvision_ds_2cd1043g0_i_substream_2", "Ворота 2 (сбоку)", 2.1, "82% 48%"),
                            _zoomed_cam_tile("camera.hikvision_ds_2cd1043g0_i_mainstream", "Вход (из двора)", 2.1, "44% 25%"),
                        ],
                    }
                },
            },
            "styles": {
                "card": [
                    {"background": "rgba(8,18,32,0.94)!important"},
                    {"border": "1.5px solid #00e5ff!important"},
                    {"border-radius": "18px!important"},
                    {"padding": "10px 12px"},
                    {"animation": "gvPulse 2.4s ease-in-out infinite"},
                    {"cursor": "default"},
                    {"width": "100%"},
                ],
                "grid": [
                    {"grid-template-areas": '"hdr open_btn close_btn" "main_cam side_cams side_cams"'},
                    {"grid-template-columns": "1fr auto auto"},
                    {"grid-template-rows": "auto 1fr"},
                    {"column-gap": "10px"},
                    {"row-gap": "8px"},
                    {"align-items": "center"},
                ],
                "custom_fields": {
                    "hdr": [{"width": "100%"}, {"min-width": "0"}],
                    "open_btn": [{"justify-self": "end"}],
                    "close_btn": [{"justify-self": "end"}],
                    "main_cam": [{"width": "100%"}, {"align-self": "center"}],
                    "side_cams": [{"width": "100%"}, {"min-width": "240px"}, {"max-width": "290px"}],
                },
            },
            "style": {"left": "50%", "top": "50%", "width": "88%", "z-index": "99"},
        },
    ],
}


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
            "name": [{"font-size": "9px"}, {"font-weight": "600"}, {"color": f"[[[ return {is_sel} ? '#ffffff' : '#dff6ff'; ]]]"}, {"margin-top": "2px"}],
        },
    }


left_panels = [
    # 1. Камера — выше и правее, прямо в нише рядом со Спальней над Террасой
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
                {"padding": "6px"},
                {"box-shadow": "0 4px 16px rgba(0,0,0,0.45)"},
                {"cursor": "default"},
                {"width": "100%"},
            ],
            "grid": [{"grid-template-areas": '"cam" "btns"'}, {"grid-template-columns": "1fr"}, {"grid-template-rows": "auto auto"}, {"row-gap": "6px"}],
            "custom_fields": {"cam": [{"width": "100%"}], "btns": [{"width": "100%"}]},
        },
        "style": {"left": "19.5%", "top": "23.0%", "width": "22.0%"},
    },
    # 2. Улица и Свет — бок о бок сразу под камерой в средней зоне слева от Террасы
    s_panel(
        "[[[ const t=parseFloat(states['sensor.datchik_temperatury_ulitsa_temperatura']?.state); return `<div style=\"display:flex;justify-content:space-between;align-items:center;gap:6px;\"><span style=\"font-size:10.5px;font-weight:700;letter-spacing:.5px;color:#80e5ff;text-transform:uppercase;\">Улица</span><span style=\"font-size:11px;font-weight:700;color:#fff;\">${isNaN(t)?'—':t.toFixed(1)+'°'}</span></div>`; ]]]",
        [
            s_tile("binary_sensor.datchik_dveri_kalitka_otkrytie", "mdi:gate", "Калитка", tap_action={"action": "more-info"}, door=True, compact=True),
            s_tile("script.open_hikvision_door_1", "mdi:door-open", "Открыть", tap_action={"action": "call-service", "service": "script.turn_on", "service_data": {"entity_id": "script.open_hikvision_door_1"}}, compact=True),
            s_tile("light.svet_parkovka_1", "mdi:car-parking-lights", "Парк. 1", compact=True),
            s_tile("light.svet_parkovka_2", "mdi:car-light-high", "Парк. 2", compact=True),
        ],
        left="5.8%", top="56.5%", width="10.6%",
    ),
    s_panel(
        "[[[ const ids=['light.lumi_lumi_switch_l2aeu1_osveshchenie_3','light.lumi_lumi_switch_l2aeu1_osveshchenie_4','light.nochnik','light.lenta','switch.lumi_lumi_switch_l1aeu1_2','light.spalnia_podstvetka','light.kabinet_torsher','light.gostinaia_tv_backlight_3_lite','switch.lumi_lumi_switch_l2aeu1_vykliuchatel','switch.lumi_lumi_switch_l2aeu1_vykliuchatel_2','switch.bra_vykliuchatel','switch.bra_vykliuchatel_2','switch.aqara_lumi_switch_acn058_vykliuchatel','switch.aqara_lumi_switch_acn058_vykliuchatel_2','switch.aqara_lumi_switch_acn058_vykliuchatel_3','switch.lumi_lumi_switch_l1aeu1','switch.unknown','light.girlianda','light.lampa','light.ulitsa_umnoe_rele_terassa','light.ulitsa_umnoe_rele_terassa_2','light.svet_parkovka_1','light.svet_parkovka_2','input_boolean.elka_gorit']; const c=ids.filter(i=>states[i]?.state==='on').length; return `<div style=\"display:flex;justify-content:space-between;align-items:center;gap:6px;\"><span style=\"font-size:10.5px;font-weight:700;letter-spacing:.5px;color:#80e5ff;text-transform:uppercase;\">Свет</span><span style=\"font-size:11px;font-weight:700;color:${c>0?'#ffca28':'#7dd8e8'};\">${c>0?c:'Выкл'}</span></div>`; ]]]",
        [
            s_tile("script.lights_all_home_off", "mdi:home-lightbulb-outline", "Дом ✕", tap_action={"action": "call-service", "service": "script.turn_on", "service_data": {"entity_id": "script.lights_all_home_off"}}, compact=True),
            s_tile("script.lights_outdoor_off", "mdi:pine-tree-variant-outline", "Улица ✕", tap_action={"action": "call-service", "service": "script.turn_on", "service_data": {"entity_id": "script.lights_outdoor_off"}}, compact=True),
            s_tile("script.lights_scene_cinema", "mdi:movie-open-outline", "Кино", tap_action={"action": "call-service", "service": "script.turn_on", "service_data": {"entity_id": "script.lights_scene_cinema"}}, compact=True),
            s_tile("script.lights_scene_evening", "mdi:weather-sunset-down", "Уют", tap_action={"action": "call-service", "service": "script.turn_on", "service_data": {"entity_id": "script.lights_scene_evening"}}, compact=True),
        ],
        left="16.8%", top="56.5%", width="10.6%",
    ),
    # 3. Широкая кастомная метео-панель внизу слева, прижатая к стене Туалета
    {
        "type": "custom:button-card",
        "entity": "weather.yandex_weather",
        "show_icon": False,
        "show_name": False,
        "show_state": False,
        "show_label": True,
        "triggers_update": [
            "weather.yandex_weather",
            "sensor.datchik_temperatury_ulitsa_temperatura",
            "sensor.datchik_temperatury_ulitsa_vlazhnost",
            "sensor.datchik_temperatury_ulitsa_davlenie",
            "sun.sun",
        ],
        "tap_action": {"action": "more-info"},
        "label": """[[[
          const w = states['weather.yandex_weather'];
          const attr = w?.attributes || {};
          const condMap = {
            sunny: 'Ясно', 'clear-night': 'Ясно', partlycloudy: 'Малооблачно',
            cloudy: 'Пасмурно', fog: 'Туман', rainy: 'Дождь', pouring: 'Ливень',
            snowy: 'Снег', 'snowy-rainy': 'Снег с дождём', lightning: 'Гроза',
            'lightning-rainy': 'Гроза', windy: 'Ветрено', hail: 'Град'
          };
          const cond = condMap[w?.state] || (w?.state || '—');
          const icon = attr.entity_picture || '';
          const yT = attr.temperature;
          const feels = attr.feels_like;
          const ws = attr.wind_speed;
          const wb = attr.wind_bearing;
          const dirs = ['С','СВ','В','ЮВ','Ю','ЮЗ','З','СЗ'];
          const wDir = (wb !== undefined && wb !== null) ? dirs[Math.round(((wb % 360) + 360) % 360 / 45) % 8] : '';

          const tOut = parseFloat(states['sensor.datchik_temperatury_ulitsa_temperatura']?.state);
          const hOut = parseFloat(states['sensor.datchik_temperatury_ulitsa_vlazhnost']?.state);
          const pHpa = parseFloat(states['sensor.datchik_temperatury_ulitsa_davlenie']?.state);
          const pMm = isNaN(pHpa) ? '—' : Math.round(pHpa * 0.750062);

          const sun = states['sun.sun']?.attributes || {};
          const fmtHM = (iso) => iso ? new Date(iso).toLocaleTimeString('ru-RU',{hour:'2-digit',minute:'2-digit'}) : '—';
          const rise = fmtHM(sun.next_rising);
          const set = fmtHM(sun.next_setting);

          const fh = Array.isArray(attr.forecastHourly) ? attr.forecastHourly : [];
          const fIcons = Array.isArray(attr.forecast_icons) ? attr.forecast_icons : [];
          const nowMs = Date.now();
          let startIdx = fh.findIndex(x => new Date(x.datetime).getTime() >= nowMs - 1800000);
          if (startIdx < 0) startIdx = 0;
          const gust = fh[startIdx]?.native_wind_gust_speed;

          const slots = [];
          for (let i = startIdx + 1; i < fh.length && slots.length < 6; i += 3) {
            const it = fh[i];
            const hh = new Date(it.datetime).toLocaleTimeString('ru-RU',{hour:'2-digit',minute:'2-digit'});
            const ic = fIcons[i] || '';
            const tt = it.native_temperature;
            slots.push(`<div style="display:flex;flex-direction:column;align-items:center;gap:1px;padding:3px 2px;background:rgba(255,255,255,0.05);border-radius:7px;min-width:0;">
              <span style="font-size:9.5px;color:#8ecad8;font-weight:600;">${hh}</span>
              ${ic ? `<img src="${ic}" style="width:20px;height:20px;object-fit:contain;"/>` : '<span style="font-size:13px;">☁️</span>'}
              <span style="font-size:11px;font-weight:700;color:#eafcff;">${tt !== undefined && tt !== null ? (tt > 0 ? '+' + tt : tt) + '°' : '—'}</span>
            </div>`);
          }

          return `<div style="display:flex;flex-direction:column;gap:6px;width:100%;text-align:left;">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
              <div style="display:flex;align-items:center;gap:8px;min-width:0;">
                ${icon ? `<img src="${icon}" style="width:36px;height:36px;object-fit:contain;flex-shrink:0;"/>` : ''}
                <div style="display:flex;flex-direction:column;line-height:1.15;">
                  <div style="display:flex;align-items:baseline;gap:6px;">
                    <span style="font-size:21px;font-weight:800;color:#ffffff;">${yT !== undefined ? (yT > 0 ? '+' + yT : yT) + '°' : '—'}</span>
                    <span style="font-size:10.5px;color:#9ed4e0;font-weight:600;">ощущ. ${feels !== undefined ? (feels > 0 ? '+' + feels : feels) + '°' : '—'}</span>
                  </div>
                  <span style="font-size:11px;color:#cfeaf2;font-weight:600;">${cond}</span>
                </div>
              </div>
              <div style="display:flex;flex-direction:column;align-items:flex-end;gap:1px;padding:4px 8px;background:rgba(0,229,255,0.08);border:1px solid rgba(0,229,255,0.22);border-radius:9px;flex-shrink:0;">
                <span style="font-size:9px;font-weight:700;letter-spacing:.5px;color:#80e5ff;text-transform:uppercase;">Во дворе</span>
                <span style="font-size:12.5px;font-weight:800;color:#ffffff;">${isNaN(tOut)?'—':tOut.toFixed(1)+'°'} · ${isNaN(hOut)?'—':Math.round(hOut)+'%'}</span>
                <span style="font-size:10px;color:#9ed4e0;font-weight:600;">${pMm} мм рт.ст.</span>
              </div>
            </div>
            <div style="display:flex;justify-content:space-between;align-items:center;font-size:10.5px;color:#b8e2ee;padding:3px 6px;background:rgba(255,255,255,0.04);border-radius:7px;">
              <span>💨 ${wDir} ${ws !== undefined ? ws + ' м/с' : '—'}${gust ? ` · порывы ${gust}` : ''}</span>
              <span>🌅 ${rise} · 🌇 ${set}</span>
            </div>
            ${slots.length ? `<div style="display:grid;grid-template-columns:repeat(${slots.length},1fr);gap:4px;width:100%;">${slots.join('')}</div>` : ''}
          </div>`;
        ]]]""",
        "styles": {
            "card": [
                {"background": "rgba(10,20,34,0.82)!important"},
                {"border": "1px solid rgba(0,229,255,0.28)!important"},
                {"border-radius": "14px!important"},
                {"padding": "8px 10px"},
                {"box-shadow": "0 4px 16px rgba(0,0,0,0.45)"},
                {"width": "100%"},
            ],
            "label": [{"width": "100%"}],
        },
        "style": {"left": "18.8%", "top": "84.5%", "width": "32.5%"},
    },
]

right_panels = [
    s_panel(
        "[[[ const t=parseFloat(states['sensor.unk_manufacturer_lumi_sensor_ht_agl02_temperatura']?.state); const h=parseFloat(states['sensor.unk_manufacturer_lumi_sensor_ht_agl02_vlazhnost']?.state); return `<div style=\"display:flex;justify-content:space-between;align-items:center;gap:8px;\"><span style=\"font-size:11px;font-weight:700;letter-spacing:.7px;color:#80e5ff;text-transform:uppercase;\">Пристройка</span><span style=\"font-size:12px;font-weight:700;color:#fff;white-space:nowrap;\">${isNaN(t)?'—':t.toFixed(1)+'°C'} · ${isNaN(h)?'—':Math.round(h)+'%'}</span></div>`; ]]]",
        [
            s_tile("light.lampa", "mdi:lightbulb-on", "Лампа"),
            s_tile("light.girlianda", "mdi:string-lights", "Гирлянда"),
            s_tile("binary_sensor.datchik_dveri_pristroika", "mdi:door-closed", "Дверь", tap_action={"action": "more-info"}, door=True),
            s_tile("sensor.pristroika_samsung_dryer_da_wm_tp2_20_common_machine_state", "mdi:tumble-dryer", "Сушилка", tap_action={"action": "navigate", "navigation_path": "/dashboard-lights"}, active_spin=True),
        ],
        left="88.5%", top="34.5%",
        extra_html="[[[ const ms=states['sensor.pristroika_samsung_dryer_da_wm_tp2_20_common_machine_state']?.state; const pct=Number(states['sensor.pristroika_samsung_dryer_da_wm_tp2_20_common_progress_percent']?.state||0); const rem=states['sensor.pristroika_samsung_dryer_da_wm_tp2_20_common_completion_time']?.state; const a=ms==='active'; const txt=a?`Сушка ${pct}% · ${rem??'?'} мин`:(ms==='pause'?'Пауза':'Сушилка выкл'); const w=a?Math.max(4,Math.min(100,pct)):0; const anim=a?'background:linear-gradient(90deg,#00b8d4,#00e5ff,#b2ff59,#00e5ff,#00b8d4);background-size:200% 100%;animation:fpShimmer 2.2s linear infinite;':'background:linear-gradient(90deg,#00b8d4,#00e5ff);'; return `<div style=\"width:100%;\"><div style=\"font-size:11px;font-weight:600;color:${a?'#00e5ff':'#8aa5b0'};margin-bottom:4px;\">🌀 ${txt}</div><div style=\"height:5px;width:100%;background:rgba(255,255,255,0.08);border-radius:99px;overflow:hidden;\"><div style=\"height:100%;width:${w}%;${anim}border-radius:99px;\"></div></div></div>`; ]]]",
    ),
    s_panel(
        "[[[ const t=parseFloat(states['sensor.datchik_temperatury_boilernaia_temperatura']?.state); const h=parseFloat(states['sensor.datchik_temperatury_boilernaia_vlazhnost']?.state); const g=states['binary_sensor.boilernaia_datchik_gaza']?.state==='on'; return `<div style=\"display:flex;flex-direction:column;gap:2px;\"><div style=\"display:flex;justify-content:space-between;align-items:center;gap:8px;\"><span style=\"font-size:11px;font-weight:700;letter-spacing:.7px;color:#80e5ff;text-transform:uppercase;\">Бойлерная</span><span style=\"font-size:12px;font-weight:700;color:#fff;white-space:nowrap;\">${isNaN(t)?'—':t.toFixed(1)+'°C'} · ${isNaN(h)?'—':Math.round(h)+'%'}</span></div><div style=\"font-size:11px;font-weight:600;color:${g?'#ff5252':'#69f0ae'};\">${g?'🚨 ТРЕВОГА ГАЗА!':'✓ Газ в норме'}</div></div>`; ]]]",
        [
            s_tile("binary_sensor.boilernaia_datchik_gaza", "mdi:gas-cylinder", "Газ / CO", tap_action={"action": "more-info"}, alert=True),
            s_tile("binary_sensor.datchik_dveri_boilernaia", "mdi:door-closed", "Дверь", tap_action={"action": "more-info"}, door=True),
            s_tile("input_boolean.kto_to_doma", "mdi:home-account", "Дома", tap_action={"action": "more-info"}, on_color="#00e676"),
            s_tile("binary_sensor.expertwifi_ebg15_internet", "mdi:web", "Интернет", tap_action={"action": "more-info"}, on_color="#00e676"),
        ],
        left="88.5%", top="60.0%",
    ),
    s_panel(
        "[[[ const ev=states['sensor.gate_ai_poslednee_sobytie_gate_ai']?.state||'Нет событий'; const car=states['sensor.gate_ai_poslednee_avto_u_vorot']?.state||'—'; return `<div style=\"display:flex;flex-direction:column;gap:3px;min-width:0;\"><div style=\"display:flex;justify-content:space-between;align-items:center;gap:6px;min-width:0;\"><span style=\"font-size:11px;font-weight:700;letter-spacing:.7px;color:#80e5ff;text-transform:uppercase;flex-shrink:0;\">Gate AI</span><span style=\"font-size:10.5px;color:#9ed4e0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0;\">🚗 ${car}</span></div><div style=\"font-size:10.5px;color:#dff6ff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;\">${ev}</div></div>`; ]]]",
        [
            s_tile("switch.gate_ai_avtootkrytie_kalitki", "mdi:face-recognition", "Калитка AI", tap_action={"action": "toggle", "haptic": "light"}, on_color="#00e676", show_toggle_label=True),
            s_tile("switch.gate_ai_okhrana_dvora_net_doma", "mdi:shield-home", "Охрана", tap_action={"action": "toggle", "haptic": "light"}, on_color="#00e5ff", show_toggle_label=True),
        ],
        left="88.5%", top="81.5%",
        pulse_entity="binary_sensor.datchik_dveri_kalitka_otkrytie",
    ),
]

# Ниша сверху-слева (над Террасой, слева от Спальни): Часы + Дата + Погода + Переключатель День/Ночь/Авто
top_niche_clock = {
    "type": "custom:button-card",
    "entity": "input_select.floorplan_theme_mode",
    "show_icon": False,
    "show_name": False,
    "show_state": False,
    "show_label": True,
    "triggers_update": "all",
    "tap_action": {
        "action": "call-service",
        "service": "input_select.select_next",
        "service_data": {"entity_id": "input_select.floorplan_theme_mode"},
        "haptic": "light",
    },
    "hold_action": {"action": "navigate", "navigation_path": "/my-home/main"},
    "label": """[[[
      const now=new Date();
      const hhmm=now.toLocaleTimeString('ru-RU',{hour:'2-digit',minute:'2-digit'});
      const d=now.toLocaleDateString('ru-RU',{weekday:'short',day:'numeric',month:'short'});
      const home=states['input_boolean.kto_to_doma']?.state==='on';
      const mode=states['input_select.floorplan_theme_mode']?.state||'Авто';
      const isDay=mode==='День'||(mode==='Авто'&&states['sun.sun']?.state==='above_horizon');
      const mIcon=mode==='Авто'?(isDay?'🌗 Авто·День':'🌗 Авто·Ночь'):(mode==='День'?'☀️ День':'🌙 Ночь');
      return `<div style="display:flex;flex-direction:column;align-items:center;gap:2px;">
        <div style="font-size:21px;font-weight:800;color:#eafcff;line-height:1.05;">${hhmm}</div>
        <div style="font-size:10px;color:#9ed4e0;text-transform:capitalize;">${d} · <span style="color:${home?'#69f0ae':'#ffab40'}">${home?'Дома':'Нет'}</span></div>
        <div style="font-size:9.5px;font-weight:700;color:#ffd54f;margin-top:1px;">${mIcon}</div>
      </div>`;
    ]]]""",
    "styles": {
        "card": [
            {"background": "rgba(10,20,34,0.82)!important"},
            {"border": "1px solid rgba(0,229,255,0.32)!important"},
            {"border-radius": "14px!important"},
            {"padding": "6px 8px"},
        ],
        "label": [{"width": "100%"}],
    },
    "style": {"left": "69.8%", "top": "84.5%", "width": "13.0%"},
}

# Пылесос: реальное X/Y отслеживание по координатам camera.pylik_map (в миллиметрах -> % на 3D-плане v4)
vac_base = rot90(61.2, 51.5)
vacuum_card_mod = {
    "style": f"""
{{% set st = states('vacuum.pylik_2') %}}
{{% set vp = state_attr('camera.pylik_map', 'vacuum_position') %}}
{{% if st not in ['docked', 'unavailable', 'unknown'] and vp is mapping and vp.x is defined and vp.y is defined %}}
  {{% set lx = [32.0, [74.0, (52.0 - 0.0038 * (vp.y | float))] | min] | max %}}
  {{% set ty = [14.0, [88.0, (28.6 - 0.00746 * (vp.x | float))] | min] | max %}}
  {{% set left_str = (lx | round(2)) ~ '%' %}}
  {{% set top_str = (ty | round(2)) ~ '%' %}}
{{% else %}}
  {{% set left_str = '{vac_base[0]}' %}}
  {{% set top_str = '{vac_base[1]}' %}}
{{% endif %}}
:host {{
  left: {{{{ left_str }}}} !important;
  top: {{{{ top_str }}}} !important;
  transition: left 1.2s linear, top 1.2s linear !important;
}}
"""
}

# Лидар-волны вокруг пылесоса во время уборки (следуют за ним в реальном времени по X/Y!)
vac_lidar_svg = (
    '<svg viewBox="0 0 110 110" style="width:100%;height:auto;display:block;overflow:visible;">'
    '<circle class="vl1" cx="55" cy="55" r="46" fill="rgba(0,229,255,0.12)" stroke="#00e5ff" stroke-width="2.4" stroke-dasharray="14 8"/>'
    '<circle class="vl2" cx="55" cy="55" r="46" fill="none" stroke="#80f4ff" stroke-width="1.8"/>'
    '</svg>'
)
vacuum_lidar_overlay = svg_overlay(
    "vacuum.pylik_2", vac_base[0], vac_base[1], "7.5%",
    f"[[[ return ['cleaning','returning'].includes(entity?.state) ? `{vac_lidar_svg}` : ''; ]]]",
    extra_styles="@keyframes fpVL{0%{transform:scale(.3) rotate(0deg);opacity:.95;}100%{transform:scale(1.12) rotate(120deg);opacity:0;}} .vl1,.vl2{transform-origin:55px 55px;animation:fpVL 2.0s ease-out infinite;} .vl2{animation-delay:1.0s;}",
    triggers=["vacuum.pylik_2", "camera.pylik_map"],
)
vacuum_lidar_overlay["card_mod"] = vacuum_card_mod

elements = [
    # Живые осадки по реальной погоде (поверх фона, под иконками)
    weather_precip_overlay,
    # Анимированные SVG-слои (под иконками!)
    terrace_garland_overlay,
    tv_glow_overlay,
    bedroom_curtain_overlay,
    headboard_led_overlay,
    kitchen_flood_overlay,
    terrace_door_overlay,
    entry_door_overlay,
    ac_airflow_overlay,
    humidifier_mist_overlay,
    station_waves_overlay,
    purifier_aura_overlay,
    vacuum_lidar_overlay,
    motion_radar_rot("binary_sensor.lumi_lumi_motion_agl02_zaniatost", 30.2, 30.5),
    motion_radar_rot("binary_sensor.aqara_motion_and_light_sensor_p2_zaniatost", 56.6, 28.5),
    motion_radar_rot("binary_sensor.ulitsa_datchik_prisutstviia_ulitsa_zaniatost", 46.0, 14.0),
    sconce_halo_rot("switch.lumi_lumi_switch_l2aeu1_vykliuchatel", 41.5, 34.5, "bottom"),
    sconce_halo_rot("switch.lumi_lumi_switch_l2aeu1_vykliuchatel_2", 41.5, 42.0, "bottom"),
    sconce_halo_rot("switch.bra_vykliuchatel", 51.0, 73.5, "top"),
    sconce_halo_rot("switch.bra_vykliuchatel_2", 51.0, 80.5, "top"),

    # 0. Терраса (теперь СЛЕВА)
    el_rot("light.ulitsa_umnoe_rele_terassa", 41.0, 12.0, "mdi:outdoor-lamp", "Терраса 1 (Гирлянда)"),
    el_rot("light.ulitsa_umnoe_rele_terassa_2", 50.5, 12.0, "mdi:outdoor-lamp", "Терраса 2"),
    el_rot("binary_sensor.ulitsa_datchik_prisutstviia_ulitsa_zaniatost", 46.0, 14.0, "mdi:motion-sensor", "Присутствие терраса", "fp_motion"),
    el_rot("binary_sensor.unknown", 46.0, 21.5, "mdi:door-closed", "Дверь на террасу", "fp_door"),

    # 1. Туалет / Ванная (теперь СНИЗУ-СЛЕВА)
    el_rot("binary_sensor.lumi_lumi_motion_agl02_zaniatost", 30.2, 30.5, "mdi:motion-sensor", "Движение и освещённость (Ванная)", "fp_motion"),
    el_rot("switch.rozetka_ventiliator", 35.4, 30.5, "mdi:fan", "Вытяжной вентилятор", "fp_fan"),
    el_rot("sensor.lumi_lumi_weather_temperatura_2", 31.8, 39.5, "mdi:thermometer", "Климат (Ванная)", "fp_pill", label="[[[ const t=parseFloat(states['sensor.lumi_lumi_weather_temperatura_2']?.state); const h=parseFloat(states['sensor.lumi_lumi_weather_vlazhnost_2']?.state); return `${isNaN(t)?'—':t.toFixed(1)}° ${isNaN(h)?'—':Math.round(h)}%`; ]]]", triggers_update=["sensor.lumi_lumi_weather_temperatura_2", "sensor.lumi_lumi_weather_vlazhnost_2"]),
    el_rot("switch.unknown", 32.5, 47.2, "mdi:vanity-light", "Свет над зеркалом"),

    # 2. Вход / Прихожая (теперь СНИЗУ ПО ЦЕНТРУ)
    el_rot("lock.gostinaia_zamok_vkhodnoi_dveri", 31.5, 68.0, "mdi:lock", "Замок входной двери", "fp_door"),
    el_rot("binary_sensor.datchik_dveri_vkhod", 35.4, 68.0, "mdi:door-closed", "Входная дверь", "fp_door"),

    # 3. Зал (теперь ПО ЦЕНТРУ СЛЕВА)
    el_rot("light.kabinet_torsher", 40.2, 26.5, "mdi:floor-lamp", "Торшер"),
    el_rot("switch.lumi_lumi_switch_l2aeu1_vykliuchatel", 39.2, 34.5, "mdi:wall-sconce", "Бра 1 (Зал)"),
    el_rot("switch.lumi_lumi_switch_l2aeu1_vykliuchatel_2", 39.2, 42.0, "mdi:wall-sconce", "Бра 2 (Зал)"),
    el_rot("climate.ochistitel_vozdukha", 42.0, 49.5, "mdi:air-purifier", "Очиститель воздуха", "fp_pill", label="[[[ const pm=states['sensor.ochistitel_vozdukha_uroven_chastits_pm2_5']?.state; return `PM ${pm??'—'}`; ]]]", triggers_update=["climate.ochistitel_vozdukha", "sensor.ochistitel_vozdukha_uroven_chastits_pm2_5"]),
    el_rot("light.gostinaia_tv_backlight_3_lite", 52.6, 35.5, "mdi:television-ambient-light", "Govee подсветка ТВ", "fp_cyan"),
    el_rot(
        "media_player.smart_tv_pro_3", 52.6, 41.5, "mdi:television", "ТВ 55C765", "fp_base",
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
    el_rot("media_player.yandex_station_xb000000000000027121000295b158f4", 52.6, 47.8, "mdi:speaker", "Яндекс Станция Макс", "fp_base", tap_action={"action": "more-info"}, state=[{"value": "playing", "styles": {"card": [{"background": "rgba(156,39,176,0.36)!important"}, {"border": "1.5px solid #ce93d8!important"}, {"animation": "fpPurplePulse 1.8s ease-in-out infinite"}], "icon": [{"color": "#ce93d8"}]}}]),
    el_rot("sensor.lumi_lumi_sensor_ht_agl02_temperatura", 51.8, 53.5, "mdi:thermometer", "Климат (Зал)", "fp_pill", label="[[[ const t=parseFloat(states['sensor.lumi_lumi_sensor_ht_agl02_temperatura']?.state); const h=parseFloat(states['sensor.lumi_lumi_sensor_ht_agl02_vlazhnost']?.state); return `${isNaN(t)?'—':t.toFixed(1)}° ${isNaN(h)?'—':Math.round(h)}%`; ]]]", triggers_update=["sensor.lumi_lumi_sensor_ht_agl02_temperatura", "sensor.lumi_lumi_sensor_ht_agl02_vlazhnost"]),
    el_rot("camera.kladovka_videoregistrator_gostinaia", 52.8, 24.0, "mdi:cctv", "Камера Зал", "fp_cyan", tap_action={"action": "more-info"}),
    christmas_tree_element,

    # 4. Кухня (теперь ПО ЦЕНТРУ СПРАВА)
    el_rot("switch.aqara_lumi_switch_acn058_vykliuchatel_3", 46.5, 89.0, "mdi:light-recessed", "Рабочая поверхность (Кухня)"),
    el_rot("switch.aqara_lumi_switch_acn058_vykliuchatel", 47.2, 76.0, "mdi:ceiling-light", "Свет над столом"),
    el_rot("switch.aqara_lumi_switch_acn058_vykliuchatel_2", 40.2, 80.0, "mdi:lightbulb-on", "Свет над мойкой"),
    el_rot("binary_sensor.datchik_protechki", 40.2, 86.5, "mdi:water-check", "Датчик протечки", "fp_alert", state=[{"value": "on", "icon": "mdi:water-alert"}]),
    el_rot("switch.bra_vykliuchatel", 53.2, 73.5, "mdi:wall-sconce", "Бра 1 (Кухня)"),
    el_rot("switch.bra_vykliuchatel_2", 53.2, 80.5, "mdi:wall-sconce", "Бра 2 (Кухня)"),

    # 5. Спальня (теперь СВЕРХУ СЛЕВА)
    el_rot("switch.spalnia_rozetka_konditsioner", 56.6, 23.0, "mdi:air-conditioner", "Кондиционер (розетка)", "fp_cyan"),
    el_rot("binary_sensor.aqara_motion_and_light_sensor_p2_zaniatost", 56.6, 28.5, "mdi:motion-sensor", "Датчик движения P2 (Спальня)", "fp_motion"),
    el_rot("cover.spalnia_motor_dlia_shtor", 60.8, 26.5, "mdi:curtains-closed", "Шторы (Спальня)", "fp_base", state=[{"value": "open", "icon": "mdi:curtains", "styles": {"card": [{"background": "rgba(255,170,0,0.34)!important"}, {"border": "1.5px solid #ffc400!important"}], "icon": [{"color": "#ffca28"}]}}]),
    el_rot("input_boolean.uvlazhnitel_spalnia_rabotaet", 56.5, 34.8, "mdi:air-humidifier", "Увлажнитель воздуха", "fp_cyan", tap_action={"action": "call-service", "service": "script.turn_on", "service_data": {"entity_id": "[[[ return entity?.state === 'on' ? 'script.uvlazhnitel_spalnia_vykliuchit' : 'script.uvlazhnitel_spalnia_vkliuchit'; ]]]"}}),
    el_rot("switch.lumi_lumi_switch_l1aeu1_2", 61.2, 41.0, "mdi:ceiling-light", "Свет спальня"),
    el_rot("light.spalnia_podstvetka", 68.5, 34.5, "mdi:led-strip-variant", "Подсветка изголовья", "fp_cyan"),

    # 6. Кладовка (теперь СВЕРХУ ПО ЦЕНТРУ)
    el_rot(
        "vacuum.pylik_2", 61.2, 51.5, "mdi:robot-vacuum", "Робот-пылесос (Пылик)", "fp_base",
        tap_action={"action": "more-info"},
        triggers_update=["vacuum.pylik_2", "camera.pylik_map"],
        card_mod=vacuum_card_mod,
        state=[
            {"value": "cleaning", "spin": True, "styles": {"card": [{"background": "rgba(0,229,255,0.38)!important"}, {"border": "1.5px solid #00e5ff!important"}, {"animation": "fpCyanPulse 1.8s ease-in-out infinite"}], "icon": [{"color": "#00e5ff"}]}},
            {"value": "returning", "spin": True, "styles": {"card": [{"background": "rgba(255,170,0,0.34)!important"}, {"border": "1.5px solid #ffc400!important"}, {"animation": "fpAmberPulse 1.8s ease-in-out infinite"}], "icon": [{"color": "#ffca28"}]}},
            {"value": "paused", "styles": {"card": [{"background": "rgba(255,170,0,0.26)!important"}, {"border": "1.5px solid #ffc400!important"}], "icon": [{"color": "#ffca28"}]}},
            {"value": "error", "styles": {"card": [{"background": "rgba(255,82,82,0.40)!important"}, {"border": "1.5px solid #ff5252!important"}, {"animation": "fpAlertPulse 1.4s ease-in-out infinite"}], "icon": [{"color": "#ff5252"}]}},
            {"value": "docked", "styles": {"card": [{"background": "rgba(10,20,34,0.82)!important"}, {"border": "1.5px solid rgba(105,240,174,0.65)!important"}], "icon": [{"color": "#69f0ae"}]}},
        ],
    ),
    el_rot("switch.lumi_lumi_switch_l1aeu1", 61.2, 58.8, "mdi:ceiling-light", "Свет кладовка"),
    el_rot("binary_sensor.expertwifi_ebg15_internet", 67.4, 65.8, "mdi:router-network-wireless", "Сетевое оборудование (ротанг)", "fp_motion"),

    # 7. Кабинет (теперь СВЕРХУ СПРАВА)
    el_rot("light.lumi_lumi_switch_l2aeu1_osveshchenie_3", 60.5, 78.5, "mdi:ceiling-light", "Люстра 1 (Кабинет)"),
    el_rot("light.lumi_lumi_switch_l2aeu1_osveshchenie_4", 65.5, 78.5, "mdi:ceiling-light", "Люстра 2 (Кабинет)"),
    el_rot("light.lenta", 59.5, 88.5, "mdi:led-strip-variant", "Лента (Кабинет)", "fp_cyan"),
    el_rot("light.nochnik", 67.8, 83.5, "mdi:lamp", "Ночник (Кабинет)", "fp_cyan"),

    # Ниша сверху-слева + боковые панели
    top_niche_clock,
    *left_panels,
    *right_panels,
    # Всплывающее окно камер поверх 3D-плана при появлении гостя у калитки
    gate_visitor_popup_overlay,
]

day_night_card_mod = """{% set m = states('input_select.floorplan_theme_mode') %}
{% set is_day = (m == 'День') or (m == 'Авто' and is_state('sun.sun', 'above_horizon')) %}
ha-card {
  background: center / cover no-repeat url("{{ '/local/new-year-day-scene.svg?v=2' if is_day else '/local/new-year-scene.svg' }}") !important;
  border: none !important;
  box-shadow: none !important;
  border-radius: 0 !important;
  max-height: calc(100vh - 56px) !important;
  overflow: hidden !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  transition: background 1.2s ease !important;
}
#root {
  width: 100% !important;
  max-width: calc((100vh - 56px) * 1.7778) !important;
  margin: 0 auto !important;
  background: transparent !important;
}
#root > img {
  filter: {{ 'drop-shadow(0 10px 26px rgba(10,35,65,0.45))' if is_day else 'brightness(0.66) contrast(1.12) saturate(0.92) drop-shadow(0 12px 32px rgba(0,0,0,0.75))' }} !important;
  transition: filter 1.2s ease !important;
}"""

vacuum_view = {
    "title": "Пылесос",
    "path": "vacuum",
    "type": "panel",
    "theme": "ios-dark-mode-dark-blue",
    "cards": [
        {
            "type": "custom:dreame-vacuum-card",
            "entity": "vacuum.pylik_2",
        }
    ],
}

cyber_core_view = {
    "title": "Ядро / Сеть",
    "path": "cyber",
    "type": "panel",
    "theme": "ios-dark-mode-dark-blue",
    "background": "#020812",
    "cards": [
        {
            "type": "custom:cyber-core-card",
        }
    ],
}

dashboard_config = {
    "button_card_templates": button_card_templates,
    "kiosk_mode": {
        "mobile_settings": {
            "custom_width": 1280,
            "hide_header": False,
            "hide_sidebar": True,
        }
    },
    "title": "My Home",
    "views": [
        {
            "title": "3D План",
            "path": "plan",
            "type": "panel",
            "theme": "ios-dark-mode-dark-blue",
            "background": "#0b1e3b",
            "cards": [
                {
                    "type": "picture-elements",
                    "image": "/local/floorplan_v4_day.png?v=4",
                    "card_mod": {"style": day_night_card_mod},
                    "elements": elements,
                }
            ],
        },
        vacuum_view,
        cyber_core_view,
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
    print(f"Wrote {len(elements)} elements to {out_json}")
