"""Generate compass-and-straightedge medallion-coin SVGs for phiarchitect.com.

Follows the canonical ``geometor.press`` 4-layer adaptive ``medallion-coin``
specification (``viewBox="-100 -108 200 200"``, ``512x512``, zero Bezier
commands — pure straightedge lines, circles, and circular arcs).

Outputs:
    - ``docsrc/_static/logos/harmonic-resonance.svg``
    - ``docsrc/_static/medallions/fabrica.svg``
    - ``docsrc/_static/medallions/holonica.svg``
    - ``docsrc/_static/medallions/orders.svg``
    - ``docsrc/_static/medallions/mount-angel.svg``
    - ``docsrc/_static/medallions/gor-9.svg``
"""

from __future__ import annotations

import html
import math
from pathlib import Path
from typing import Any

MED_CX: float = 0.0
MED_CY: float = -8.0
MED_R: float = 92.0
RIM_R: float = 95.2
SEAL_R: float = 68.0
PHI: float = (1.0 + math.sqrt(5.0)) / 2.0

_FORBIDDEN_PATH_COMMANDS = ("C", "Q", "S", "T", "c", "q", "s", "t")


def polar(cx: float, cy: float, r: float, deg: float) -> tuple[float, float]:
    """Return ``(x, y)`` on circle ``(cx, cy, r)`` at angle ``deg`` (0=right, 90=down)."""
    rad = math.radians(deg)
    return (cx + r * math.cos(rad), cy + r * math.sin(rad))


def arc_path(cx: float, cy: float, r: float, deg1: float, deg2: float) -> str:
    """Return exact SVG circular arc path (``M ... A ...`` only — zero Beziers)."""
    x1, y1 = polar(cx, cy, r, deg1)
    x2, y2 = polar(cx, cy, r, deg2)
    delta = deg2 - deg1
    sweep = 1 if delta >= 0.0 else 0
    large = 1 if abs(delta) > 180.0 else 0
    return f"M {x1:.2f} {y1:.2f} A {r:.2f} {r:.2f} 0 {large} {sweep} {x2:.2f} {y2:.2f}"


class MedallionBuilder:
    """Four-layer straightedge-and-compass geometry collector."""

    def __init__(self) -> None:
        self.layers: dict[str, list[dict[str, Any]]] = {
            "scaffold": [],
            "golden": [],
            "detail": [],
            "primary": [],
        }

    def add_circle(
        self,
        layer: str,
        cx: float,
        cy: float,
        r: float,
        *,
        filled: bool = False,
    ) -> None:
        self.layers[layer].append(
            {"kind": "circle", "cx": cx, "cy": cy, "r": r, "filled": filled}
        )

    def add_line(
        self,
        layer: str,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
    ) -> None:
        self.layers[layer].append(
            {"kind": "line", "x1": x1, "y1": y1, "x2": x2, "y2": y2}
        )

    def add_arc(
        self,
        layer: str,
        cx: float,
        cy: float,
        r: float,
        deg1: float,
        deg2: float,
    ) -> None:
        self.layers[layer].append(
            {"kind": "arc", "d": arc_path(cx, cy, r, deg1, deg2)}
        )

    def add_polygon(
        self,
        layer: str,
        pts: list[tuple[float, float]],
        *,
        closed: bool = True,
    ) -> None:
        count = len(pts) if closed else len(pts) - 1
        for i in range(count):
            p1 = pts[i]
            p2 = pts[(i + 1) % len(pts)]
            self.add_line(layer, p1[0], p1[1], p2[0], p2[1])

    def add_rect(
        self,
        layer: str,
        x: float,
        y: float,
        w: float,
        h: float,
    ) -> None:
        self.add_polygon(
            layer,
            [(x, y), (x + w, y), (x + w, y + h), (x, y + h)],
            closed=True,
        )

    def add_node(
        self,
        layer: str,
        cx: float,
        cy: float,
        r_outer: float = 3.2,
        r_inner: float = 1.5,
    ) -> None:
        self.add_circle(layer, cx, cy, r_outer, filled=False)
        self.add_circle(layer, cx, cy, r_inner, filled=True)


def add_astrolabe_seal(mb: MedallionBuilder, *, r_seal: float = SEAL_R) -> None:
    """Add the unified graduated astrolabe seal matching GEOMETOR medallions."""
    ox, oy = MED_CX, MED_CY
    r_bezel = r_seal + 4.8

    mb.add_circle("scaffold", ox, oy, MED_R)
    for r in (78.0, 52.0, 26.0):
        mb.add_circle("scaffold", ox, oy, r)
    mb.add_line("scaffold", ox, oy - MED_R, ox, oy + MED_R)
    mb.add_line("scaffold", ox - MED_R, oy, ox + MED_R, oy)
    for deg in (45.0, 135.0, 225.0, 315.0):
        p_in = polar(ox, oy, 78.0, deg)
        p_out = polar(ox, oy, MED_R, deg)
        mb.add_line("scaffold", p_in[0], p_in[1], p_out[0], p_out[1])

    mb.add_circle("primary", ox, oy, r_seal)
    mb.add_circle("detail", ox, oy, r_bezel)

    for k in range(36):
        deg = float(k * 10)
        if k % 9 == 0:
            p1 = polar(ox, oy, r_seal, deg)
            p2 = polar(ox, oy, r_bezel + 3.2, deg)
            mb.add_line("golden", p1[0], p1[1], p2[0], p2[1])
            tip = polar(ox, oy, r_bezel + 4.8, deg)
            mb.add_circle("golden", tip[0], tip[1], 1.15, filled=True)
        elif k % 3 == 0:
            p1 = polar(ox, oy, r_seal, deg)
            p2 = polar(ox, oy, r_bezel + 1.4, deg)
            mb.add_line("detail", p1[0], p1[1], p2[0], p2[1])
        else:
            p1 = polar(ox, oy, r_seal + 1.1, deg)
            p2 = polar(ox, oy, r_bezel, deg)
            mb.add_line("detail", p1[0], p1[1], p2[0], p2[1])


def render_medallion_coin_svg(
    layers: dict[str, list[dict[str, Any]]],
    *,
    label: str = "",
) -> str:
    """Render an adaptive dark/light square circular medallion-coin SVG."""
    bg = "var(--med-bg, #0d1017)"
    fg = "var(--med-fg, #eef2f7)"
    det = "var(--med-det, #8e9db2)"
    scaf = "var(--med-scaf, #46566c)"
    gold = "var(--med-gold, #d4af37)"

    escaped_label = html.escape(label, quote=True) if label else ""
    aria = f' role="img" aria-label="{escaped_label}"' if escaped_label else ""
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-100 -108 200 200" '
        f'width="512" height="512" class="euclid-graphic medallion-coin"{aria}>',
        "  <style>",
        "    .medallion-coin {",
        "      --med-bg: #0d1017;",
        "      --med-fg: #eef2f7;",
        "      --med-det: #8e9db2;",
        "      --med-scaf: #46566c;",
        "      --med-gold: #d4af37;",
        "    }",
        "    @media (prefers-color-scheme: light) {",
        "      .medallion-coin {",
        "        --med-bg: #f8f5ee;",
        "        --med-fg: #181c24;",
        "        --med-det: #556173;",
        "        --med-scaf: #9da8b8;",
        "        --med-gold: #b07f10;",
        "      }",
        "    }",
        "    body.light-mode .medallion-coin {",
        "      --med-bg: #f8f5ee;",
        "      --med-fg: #181c24;",
        "      --med-det: #556173;",
        "      --med-scaf: #9da8b8;",
        "      --med-gold: #b07f10;",
        "    }",
        "  </style>",
        f'  <circle cx="{MED_CX:.2f}" cy="{MED_CY:.2f}" r="{RIM_R:.2f}" '
        f'fill="{bg}" class="layer-disc"/>',
    ]

    def emit(
        items: list[dict[str, Any]],
        stroke: str,
        width: float,
        opacity: float,
        cls: str,
    ) -> None:
        out.append(
            f'  <g class="{cls}" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linecap="round" fill="none" opacity="{opacity}">'
        )
        for el in items:
            kind = el["kind"]
            if kind == "circle":
                fill = stroke if el.get("filled") else "none"
                out.append(
                    f'    <circle cx="{el["cx"]:.2f}" cy="{el["cy"]:.2f}" '
                    f'r="{el["r"]:.2f}" fill="{fill}"/>'
                )
            elif kind == "line":
                out.append(
                    f'    <line x1="{el["x1"]:.2f}" y1="{el["y1"]:.2f}" '
                    f'x2="{el["x2"]:.2f}" y2="{el["y2"]:.2f}"/>'
                )
            elif kind == "arc":
                d = str(el["d"])
                for forbidden in _FORBIDDEN_PATH_COMMANDS:
                    if forbidden in d:
                        msg = f"Forbidden Bezier command {forbidden!r} in path: {d}"
                        raise ValueError(msg)
                out.append(f'    <path d="{d}"/>')
            else:
                msg = f"Unsupported primitive kind: {kind!r}"
                raise ValueError(msg)
        out.append("  </g>")

    emit(layers["scaffold"], scaf, 0.44, 0.45, "layer-scaffold")
    emit(layers["golden"], gold, 0.88, 0.94, "layer-golden")
    emit(layers["detail"], det, 0.64, 0.84, "layer-detail")
    emit(layers["primary"], fg, 1.22, 1.0, "layer-primary")
    out.append(
        f'  <circle cx="{MED_CX:.2f}" cy="{MED_CY:.2f}" r="{RIM_R:.2f}" '
        f'stroke="{gold}" stroke-width="1.05" fill="none" opacity="0.88" class="layer-rim"/>'
    )
    out.append("</svg>\n")
    return "\n".join(out)


def build_fabrica() -> dict[str, list[dict[str, Any]]]:
    """Fabrica — Master Builder's 90° Framing Square, Cellular Web & 3-4-5 Proof."""
    mb = MedallionBuilder()
    add_astrolabe_seal(mb)
    ox, oy = MED_CX, MED_CY

    # Outer square timber boundary inscribed in r=68 (half-side 42 -> corner r=59.4)
    hs = 42.0
    step = 28.0  # 3x3 cellular 90-degree shear-web grid (-42, -14, +14, +42)
    coords = (-hs, -hs + step, hs - step, hs)

    # Fine cellular 90-deg shear-web ribs
    for c in coords:
        mb.add_line("detail", ox + c, oy - hs, ox + c, oy + hs)
        mb.add_line("detail", ox - hs, oy + c, ox + hs, oy + c)

    # Small 90-degree mortise-and-tenon node squares at inner intersections
    node_half = 4.0
    for gx in (-14.0, 14.0):
        for gy in (-14.0, 14.0):
            mb.add_rect("detail", ox + gx - node_half, oy + gy - node_half, 2 * node_half, 2 * node_half)

    # Heavy L-shaped Master Carpenter's Framing Square (primary)
    sq_out = 44.0
    arm = 13.0
    l_pts = [
        (ox - sq_out, oy - sq_out),
        (ox - sq_out + arm, oy - sq_out),
        (ox - sq_out + arm, oy + sq_out - arm),
        (ox + sq_out, oy + sq_out - arm),
        (ox + sq_out, oy + sq_out),
        (ox - sq_out, oy + sq_out),
    ]
    mb.add_polygon("primary", l_pts, closed=True)

    # Graduated rule ticks along inner edges of the framing square
    for i in range(1, 10):
        y_t = oy - sq_out + i * ((2 * sq_out - arm) / 10.0)
        tick = 4.2 if i % 2 == 0 else 2.4
        mb.add_line("detail", ox - sq_out + arm - tick, y_t, ox - sq_out + arm, y_t)
        x_t = ox - sq_out + arm + i * ((2 * sq_out - arm) / 10.0)
        mb.add_line("detail", x_t, oy + sq_out - arm, x_t, oy + sq_out - arm + tick)

    # Inner architectural module square (upper right quadrant)
    mb.add_rect("primary", ox - 14.0, oy - 42.0, 56.0, 56.0)
    mb.add_line("primary", ox + 14.0, oy - 42.0, ox + 14.0, oy + 14.0)
    mb.add_line("primary", ox - 14.0, oy - 14.0, ox + 42.0, oy - 14.0)

    # Exact 3-4-5 right triangle proof anchored to Working Point (-31, +31) -> (+25, +31) -> (-31, -11)
    wp_x, wp_y = ox - 31.0, oy + 31.0
    leg_x = 56.0  # 4 * 14
    leg_y = 42.0  # 3 * 14
    p_a = (wp_x, wp_y)
    p_b = (wp_x + leg_x, wp_y)
    p_c = (wp_x, wp_y - leg_y)
    mb.add_polygon("golden", [p_a, p_b, p_c], closed=True)

    # Compass verification arcs from WP datum and center
    mb.add_arc("golden", wp_x, wp_y, leg_y, -90.0, 0.0)
    mb.add_circle("golden", ox + 14.0, oy - 14.0, 28.0)

    # Radiant Working-Point Datum nodes
    mb.add_node("golden", wp_x, wp_y, 4.2, 2.0)
    mb.add_node("golden", p_b[0], p_b[1], 3.0, 1.4)
    mb.add_node("golden", p_c[0], p_c[1], 3.0, 1.4)
    mb.add_node("golden", ox + 14.0, oy - 14.0, 3.4, 1.6)
    return mb.layers


def build_holonica() -> dict[str, list[dict[str, Any]]]:
    """Holonica — 7 Tangent Physiological Organ Holons Around a Central Living Cavity."""
    mb = MedallionBuilder()
    add_astrolabe_seal(mb)
    ox, oy = MED_CX, MED_CY

    n_organs = 7
    r_orbit = 35.0
    # Exact mutual external tangency radius for 7 equal circles on r_orbit:
    r_organ = r_orbit * math.sin(math.pi / n_organs)
    r_outer_skin = r_orbit + r_organ  # ~50.19 (cleanly inside SEAL_R=68)
    r_cavity = r_orbit - r_organ  # ~19.81 (exact internal tangency!)

    # Outer protective homeostatic membrane ("bodies living in bodies")
    mb.add_circle("primary", ox, oy, r_outer_skin)
    mb.add_circle("detail", ox, oy, r_outer_skin + 5.0)
    mb.add_circle("golden", ox, oy, r_orbit)

    # Central Living Cavity (inner holon)
    mb.add_circle("primary", ox, oy, r_cavity)
    mb.add_circle("golden", ox, oy, r_cavity / PHI)
    mb.add_node("golden", ox, oy, 3.8, 1.8)

    organ_centers: list[tuple[float, float]] = []
    for k in range(n_organs):
        deg = -90.0 + k * (360.0 / n_organs)
        cx, cy = polar(ox, oy, r_orbit, deg)
        organ_centers.append((cx, cy))

        # Primary organ holon circle + nested sub-holon ring
        mb.add_circle("primary", cx, cy, r_organ)
        mb.add_circle("detail", cx, cy, r_organ / PHI)

        # Radial FlowPort channel from central cavity to organ center
        p_cav = polar(ox, oy, r_cavity, deg)
        p_in = polar(ox, oy, r_cavity / PHI, deg)
        mb.add_line("detail", p_in[0], p_in[1], cx, cy)
        mb.add_node("golden", p_cav[0], p_cav[1], 2.2, 1.1)
        mb.add_node("golden", cx, cy, 3.2, 1.5)

    # Golden heptagon & subtle {7/2} star connecting the 7 organ holons
    mb.add_polygon("golden", organ_centers, closed=True)
    for k in range(n_organs):
        p1 = organ_centers[k]
        p2 = organ_centers[(k + 2) % n_organs]
        mb.add_line("detail", p1[0], p1[1], p2[0], p2[1])

    return mb.layers


def build_orders() -> dict[str, list[dict[str, Any]]]:
    """Architectural Orders — Vignola 1562 Exact Modular Column Elevation & Volutes."""
    mb = MedallionBuilder()
    add_astrolabe_seal(mb)
    ox, oy = MED_CX, MED_CY

    # Vignola exact 19/12 ratio: pedestal : column : entablature = 4 : 12 : 3
    # Total height = 114 -> pedestal=24, column=72, entablature=18
    y_bot = oy + 55.0
    y_ped_top = y_bot - 24.0   # oy + 31
    y_col_top = y_ped_top - 72.0  # oy - 41
    y_top = y_col_top - 18.0   # oy - 59

    # Golden proportional horizon lines across bezel showing 1/3, 1, 1/4 invariants
    for y_h in (y_bot, y_ped_top, y_col_top, y_top):
        dx = math.sqrt(max(0.0, (SEAL_R - 4.0) ** 2 - (y_h - oy) ** 2))
        mb.add_line("golden", ox - dx, y_h, ox + dx, y_h)
        mb.add_node("golden", ox - dx, y_h, 2.2, 1.0)
        mb.add_node("golden", ox + dx, y_h, 2.2, 1.0)

    # Vertical central module axis
    mb.add_line("detail", ox, y_top - 4.0, ox, y_bot + 4.0)

    # Pedestal (plinth, dado, cap)
    mb.add_rect("primary", ox - 23.0, y_bot - 5.0, 46.0, 5.0)
    mb.add_rect("primary", ox - 16.0, y_ped_top + 4.0, 32.0, 15.0)
    mb.add_rect("detail", ox - 11.5, y_ped_top + 7.5, 23.0, 8.0)
    mb.add_rect("primary", ox - 21.0, y_ped_top, 42.0, 4.0)

    # Column Attic base
    y_shaft_bot = y_ped_top - 6.0
    mb.add_rect("primary", ox - 15.0, y_ped_top - 3.0, 30.0, 3.0)
    mb.add_rect("primary", ox - 12.5, y_shaft_bot, 25.0, 3.0)

    # Classical shaft with exact Vignola 5/6 top diminution (r_bot=9.6, r_top=8.0)
    y_shaft_top = y_col_top + 10.0
    r_bot = 9.6
    r_top = 8.0  # 5/6 * 9.6
    y_entasis = y_shaft_bot - (y_shaft_bot - y_shaft_top) / 3.0

    # Left & right shaft profiles (straight lower 1/3, tapered upper 2/3)
    mb.add_line("primary", ox - r_bot, y_shaft_bot, ox - r_bot, y_entasis)
    mb.add_line("primary", ox - r_bot, y_entasis, ox - r_top, y_shaft_top)
    mb.add_line("primary", ox + r_bot, y_shaft_bot, ox + r_bot, y_entasis)
    mb.add_line("primary", ox + r_bot, y_entasis, ox + r_top, y_shaft_top)
    mb.add_line("primary", ox - r_top - 1.5, y_shaft_top, ox + r_top + 1.5, y_shaft_top)

    # Classical fluting lines in detail layer
    for frac in (-0.65, -0.32, 0.0, 0.32, 0.65):
        mb.add_line("detail", ox + frac * r_bot, y_shaft_bot - 1.5, ox + frac * r_top, y_shaft_top + 1.5)

    # Ionic Capital: echinus, abacus, and paired compass-constructed spiral volutes
    mb.add_rect("primary", ox - 14.0, y_col_top, 28.0, 3.5)
    mb.add_line("primary", ox - 10.5, y_col_top + 3.5, ox - r_top, y_shaft_top)
    mb.add_line("primary", ox + 10.5, y_col_top + 3.5, ox + r_top, y_shaft_top)

    for sign in (-1.0, 1.0):
        vcx = ox + sign * 13.5
        vcy = y_col_top + 7.5
        mb.add_circle("primary", vcx, vcy, 6.4)
        mb.add_circle("detail", vcx - sign * 0.8, vcy + 0.4, 4.1)
        mb.add_circle("golden", vcx - sign * 1.2, vcy + 0.6, 2.0)
        mb.add_circle("golden", vcx - sign * 1.2, vcy + 0.6, 0.9, filled=True)

    # Entablature: architrave, frieze, projecting cornice
    y_arch_top = y_col_top - 5.0
    y_frieze_top = y_arch_top - 6.0
    mb.add_rect("primary", ox - 18.0, y_arch_top, 36.0, 5.0)
    mb.add_rect("primary", ox - 19.5, y_frieze_top, 39.0, 6.0)
    mb.add_rect("primary", ox - 26.0, y_top, 52.0, 7.0)
    mb.add_line("detail", ox - 23.0, y_top + 3.2, ox + 23.0, y_top + 3.2)

    # Subtle compass proportional arcs referencing geometric module M
    mb.add_arc("detail", ox, y_ped_top, 24.0, -180.0, 0.0)
    mb.add_arc("golden", ox, y_col_top, 18.0, 0.0, 180.0)
    return mb.layers


def build_mount_angel() -> dict[str, list[dict[str, Any]]]:
    """Mount Angel Abbey Library — Alvar Aalto's Radial Fan Plan & Reading Well."""
    mb = MedallionBuilder()
    add_astrolabe_seal(mb)
    ox, oy = MED_CX, MED_CY

    # Working Point WP #3 (hinge between south brick pavilion & northward fan)
    wp_x, wp_y = ox, oy + 19.0

    # South Entry Pavilion & Lobby bar
    mb.add_rect("primary", ox - 38.0, wp_y, 76.0, 18.0)
    mb.add_line("detail", ox - 38.0, wp_y + 9.0, ox + 38.0, wp_y + 9.0)
    # South entry canopy projection
    mb.add_rect("primary", ox - 14.0, wp_y + 18.0, 28.0, 6.0)
    # Lobby internal partitions (auditorium / rare book room / entry)
    for lx in (-22.0, -8.0, 8.0, 22.0):
        mb.add_line("detail", ox + lx, wp_y, ox + lx, wp_y + 18.0)

    # Fan sweep angles (Alvar Aalto's asymmetrical/radiant fan: 5 structural rays A-E)
    fan_a1 = -152.0
    fan_a2 = -28.0
    r_well = 16.0
    r_mezz = 31.0
    r_stacks = 45.0
    r_scoop = 58.0

    # Concentric arcs: Reading Well rim, Mezzanine gallery, Reading Room wall, North Daylight Scoop
    mb.add_arc("golden", wp_x, wp_y, r_well, fan_a1, fan_a2)
    mb.add_arc("detail", wp_x, wp_y, r_mezz, fan_a1, fan_a2)
    mb.add_arc("primary", wp_x, wp_y, r_stacks, fan_a1, fan_a2)
    mb.add_arc("primary", wp_x, wp_y, r_scoop, fan_a1, fan_a2)

    # Flanking walls A & E closing the fan down to the south pavilion
    for deg in (fan_a1, fan_a2):
        p_in = polar(wp_x, wp_y, r_well, deg)
        p_out = polar(wp_x, wp_y, r_scoop, deg)
        mb.add_line("primary", wp_x, wp_y, p_out[0], p_out[1])
        mb.add_node("golden", p_out[0], p_out[1], 2.4, 1.1)
        mb.add_node("detail", p_in[0], p_in[1], 1.8, 0.9)

    # Interior structural rays B, C, D + intermediate bookcase radials
    for k in range(1, 4):
        deg = fan_a1 + k * (fan_a2 - fan_a1) / 4.0
        p_mid = polar(wp_x, wp_y, r_well, deg)
        p_end = polar(wp_x, wp_y, r_scoop, deg)
        mb.add_line("golden", wp_x, wp_y, p_end[0], p_end[1])
        mb.add_node("golden", p_mid[0], p_mid[1], 2.0, 1.0)
        mb.add_node("golden", p_end[0], p_end[1], 2.2, 1.0)

    # Radial birch bookcase divisions between mezzanine & outer fan wall
    for k in range(1, 12):
        if k % 3 == 0:
            continue
        deg = fan_a1 + k * (fan_a2 - fan_a1) / 12.0
        p1 = polar(wp_x, wp_y, r_mezz, deg)
        p2 = polar(wp_x, wp_y, r_stacks, deg)
        mb.add_line("detail", p1[0], p1[1], p2[0], p2[1])

    # Iconic circular Sunken Reading Well (WP #3A, offset slightly north along central ray)
    well_cx, well_cy = ox, wp_y - 11.5
    mb.add_circle("primary", well_cx, well_cy, 11.5)
    mb.add_circle("golden", well_cx, well_cy, 6.2)
    mb.add_node("golden", well_cx, well_cy, 2.4, 1.2)

    # Conical skylights arcing above the north reading room
    for k in range(1, 8):
        deg = fan_a1 + k * (fan_a2 - fan_a1) / 8.0
        sx, sy = polar(wp_x, wp_y, 51.5, deg)
        mb.add_circle("detail", sx, sy, 2.2)

    # Working Point #3 primary datum
    mb.add_node("golden", wp_x, wp_y, 4.0, 1.9)
    return mb.layers


def build_gor9() -> dict[str, list[dict[str, Any]]]:
    """GOR-9 — 12-Station Oort Marzelvane Ring, Lattice Tower & 4 Resonant Signal Rings."""
    mb = MedallionBuilder()
    add_astrolabe_seal(mb)
    ox, oy = MED_CX, MED_CY

    # 12-station Oort Cloud Marzelvane perimeter ring (GOR-1..12 every 30 deg)
    r_oort = 61.5
    mb.add_circle("detail", ox, oy, r_oort)
    for k in range(12):
        deg = -90.0 + k * 30.0
        sx, sy = polar(ox, oy, r_oort, deg)
        if k in (0, 6):  # GOR-9 / GOR-3 antipodal VLBI pair
            mb.add_node("golden", sx, sy, 3.0, 1.5)
        else:
            mb.add_circle("detail", sx, sy, 1.8, filled=True)

    # Asteroid 3-5-1 curved basalt horizon arc at lower rim
    # Circle centered far below so arc spans smoothly across bottom of seal
    h_cy = oy + 128.0
    h_r = 90.0
    mb.add_arc("primary", ox, h_cy, h_r, -118.0, -62.0)
    mb.add_arc("detail", ox, h_cy, h_r - 3.5, -115.0, -65.0)

    # Antenna apex & 4 resonant Marzelvane signal rings (7.0 : 11.5 : 16.0 : 21.0 ratios)
    apex_x, apex_y = ox, oy - 22.0
    for r_sig in (9.1, 14.95, 20.8, 27.3):
        mb.add_circle("golden", apex_x, apex_y, r_sig)

    # 4-point Pulsar signal-lock crosshair centered on antenna apex
    mb.add_line("golden", apex_x - 35.0, apex_y, apex_x + 35.0, apex_y)
    mb.add_line("golden", apex_x, apex_y - 34.0, apex_x, apex_y + 22.0)
    mb.add_node("golden", apex_x, apex_y, 3.8, 1.9)

    # Tapered upper mast (apex down to watchroom roof)
    y_booth_top = oy + 8.0
    y_booth_bot = oy + 17.5
    y_base = oy + 41.5
    mb.add_line("primary", ox, apex_y + 3.8, ox, y_booth_top)
    mb.add_line("primary", ox - 4.5, y_booth_top, ox, apex_y + 8.0)
    mb.add_line("primary", ox + 4.5, y_booth_top, ox, apex_y + 8.0)
    mb.add_line("detail", ox - 3.2, oy - 1.0, ox + 3.2, oy - 1.0)
    mb.add_line("detail", ox - 2.0, oy - 8.5, ox + 2.0, oy - 8.5)

    # Cantilevered octagonal watchroom booth
    booth_pts = [
        (ox - 15.0, y_booth_top),
        (ox + 15.0, y_booth_top),
        (ox + 11.5, y_booth_bot),
        (ox - 11.5, y_booth_bot),
    ]
    mb.add_polygon("primary", booth_pts, closed=True)
    # Warm glowing booth window band
    win_pts = [
        (ox - 10.5, y_booth_top + 2.4),
        (ox + 10.5, y_booth_top + 2.4),
        (ox + 8.8, y_booth_bot - 2.4),
        (ox - 8.8, y_booth_bot - 2.4),
    ]
    mb.add_polygon("golden", win_pts, closed=True)

    # Open-lattice structural legs & X-bracing down to Asteroid 3-5-1 basalt shelf
    leg_top_x = 8.2
    leg_bot_x = 18.0
    mb.add_line("primary", ox - leg_top_x, y_booth_bot, ox - leg_bot_x, y_base)
    mb.add_line("primary", ox + leg_top_x, y_booth_bot, ox + leg_bot_x, y_base)
    mb.add_line("detail", ox, y_booth_bot, ox, y_base - 2.0)

    # Horizontal tiers & cross bracing
    y_mid1 = y_booth_bot + 8.0
    y_mid2 = y_booth_bot + 16.0
    x_m1 = leg_top_x + (leg_bot_x - leg_top_x) * (8.0 / (y_base - y_booth_bot))
    x_m2 = leg_top_x + (leg_bot_x - leg_top_x) * (16.0 / (y_base - y_booth_bot))
    mb.add_line("detail", ox - x_m1, y_mid1, ox + x_m1, y_mid1)
    mb.add_line("detail", ox - x_m2, y_mid2, ox + x_m2, y_mid2)
    mb.add_line("detail", ox - leg_top_x, y_booth_bot, ox + x_m1, y_mid1)
    mb.add_line("detail", ox + leg_top_x, y_booth_bot, ox - x_m1, y_mid1)
    mb.add_line("detail", ox - x_m1, y_mid1, ox + x_m2, y_mid2)
    mb.add_line("detail", ox + x_m1, y_mid1, ox - x_m2, y_mid2)
    mb.add_line("detail", ox - x_m2, y_mid2, ox + leg_bot_x, y_base)
    mb.add_line("detail", ox + x_m2, y_mid2, ox - leg_bot_x, y_base)
    return mb.layers


def build_harmonic_resonance() -> dict[str, list[dict[str, Any]]]:
    """Harmonic Resonance — Monochord Ratios, Euler 5-Limit Tonnetz & Standing Waves."""
    mb = MedallionBuilder()
    add_astrolabe_seal(mb)
    ox, oy = MED_CX, MED_CY

    # 12-semitone chromatic circle ticks inside bezel
    for k in range(12):
        deg = -90.0 + k * 30.0
        p1 = polar(ox, oy, 56.0, deg)
        p2 = polar(ox, oy, 64.0, deg)
        mb.add_line("detail", p1[0], p1[1], p2[0], p2[1])
        mb.add_circle("golden" if k in (0, 4, 7) else "detail", p1[0], p1[1], 1.7, filled=True)

    # Euler 5-limit Tonnetz hexagonal triad lattice centered on (ox, oy)
    r_hex = 32.0
    hex_pts = [polar(ox, oy, r_hex, k * 60.0) for k in range(6)]
    mb.add_polygon("primary", hex_pts, closed=True)

    # Six equilateral major/minor triad spokes + inner acoustic rosette circles
    for pt in hex_pts:
        mb.add_line("primary", ox, oy, pt[0], pt[1])
        mb.add_circle("detail", pt[0], pt[1], r_hex / 2.0)

    # Outer star of fifths / thirds connecting alternate vertices (two equilateral triads)
    mb.add_polygon("detail", [hex_pts[0], hex_pts[2], hex_pts[4]], closed=True)
    mb.add_polygon("detail", [hex_pts[1], hex_pts[3], hex_pts[5]], closed=True)

    # Horizontal Pythagorean Monochord string spanning -56..+56 across center
    mb.add_line("golden", ox - 56.0, oy, ox + 56.0, oy)

    # Standing wave harmonic circular arcs (fundamental & octave overtones — zero Beziers)
    # Two symmetric circular arcs spanning (-56, oy) to (+56, oy) with sagitta 18:
    # R = (L^2 / 4 + s^2) / (2s) where L=112, s=18 -> R = (3136 + 324)/36 = 96.11
    sag = 18.0
    r_wave = (56.0 * 56.0 + sag * sag) / (2.0 * sag)
    dy_c = r_wave - sag
    half_ang = math.degrees(math.asin(56.0 / r_wave))
    mb.add_arc("golden", ox, oy + dy_c, r_wave, -90.0 - half_ang, -90.0 + half_ang)
    mb.add_arc("golden", ox, oy - dy_c, r_wave, 90.0 - half_ang, 90.0 + half_ang)

    # Octave 2nd harmonic standing wave (two half-waves across -56..0 and 0..+56)
    sag2 = 12.0
    r_w2 = (28.0 * 28.0 + sag2 * sag2) / (2.0 * sag2)
    dy_c2 = r_w2 - sag2
    ha2 = math.degrees(math.asin(28.0 / r_w2))
    mb.add_arc("primary", ox - 28.0, oy + dy_c2, r_w2, -90.0 - ha2, -90.0 + ha2)
    mb.add_arc("primary", ox + 28.0, oy - dy_c2, r_w2, 90.0 - ha2, 90.0 + ha2)
    mb.add_arc("detail", ox - 28.0, oy - dy_c2, r_w2, 90.0 - ha2, 90.0 + ha2)
    mb.add_arc("detail", ox + 28.0, oy + dy_c2, r_w2, -90.0 - ha2, -90.0 + ha2)

    # Exact rational monochord bridge nodes: 1 (-56), 5/4 (-14), 4/3 (-18.67), 3/2 (+0? midpoint=octave!)
    # String length L=112 from -56 to +56:
    # 1/2 (octave) = 0.0; 2/3 (fifth) = +18.67; 3/4 (fourth) = +28.0; 4/5 (major third) = +33.6
    for fx in (-56.0, -28.0, 0.0, 18.67, 28.0, 56.0):
        mb.add_node("golden", ox + fx, oy, 3.0 if fx == 0.0 else 2.2, 1.4 if fx == 0.0 else 1.1)

    mb.add_node("golden", ox, oy, 4.0, 1.9)
    return mb.layers


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    static_dir = repo_root / "docsrc" / "_static"
    logos_dir = static_dir / "logos"
    medallions_dir = static_dir / "medallions"
    logos_dir.mkdir(parents=True, exist_ok=True)
    medallions_dir.mkdir(parents=True, exist_ok=True)

    outputs: list[tuple[Path, str, dict[str, list[dict[str, Any]]]]] = [
        (
            logos_dir / "harmonic-resonance.svg",
            "HARMONIC resonance — Monochord & Euler 5-Limit Tonnetz Medallion",
            build_harmonic_resonance(),
        ),
        (
            medallions_dir / "fabrica.svg",
            "Fabrica — Framing Square, 90-Degree Cellular Lattice & 3-4-5 Proof Medallion",
            build_fabrica(),
        ),
        (
            medallions_dir / "holonica.svg",
            "Holonica — Seven Physiological Organ Holons & Central Cavity Medallion",
            build_holonica(),
        ),
        (
            medallions_dir / "orders.svg",
            "Architectural Orders — Vignola 1562 Modular Five Orders Elevation Medallion",
            build_orders(),
        ),
        (
            medallions_dir / "mount-angel.svg",
            "Mount Angel Abbey Library — Alvar Aalto Radial Fan Plan & Reading Well Medallion",
            build_mount_angel(),
        ),
        (
            medallions_dir / "gor-9.svg",
            "GOR-9 — Oort Cloud 12-Station Ring & Lattice Broadcast Tower Medallion",
            build_gor9(),
        ),
    ]

    for path, label, layers in outputs:
        svg = render_medallion_coin_svg(layers, label=label)
        path.write_text(svg, encoding="utf-8")
        print(f"wrote {path.relative_to(repo_root)} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
