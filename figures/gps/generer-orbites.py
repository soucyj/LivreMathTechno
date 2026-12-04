#!/usr/bin/env python3
"""Génère les figures TikZ des orbites GPS (chapitre 8).

  figures/tikz/fig-gps-six-plans.tikz : la Terre et les six plans orbitaux
  figures/tikz/fig-gps-un-plan.tikz   : un seul plan, avec ses satellites

Projection orthographique : on regarde la Terre d'un point légèrement
au-dessus de l'équateur. Les moitiés arrière des orbites sont tracées
d'abord, puis la Terre (opaque), puis les moitiés avant.

Usage : python3 figures/gps/generer-orbites.py
"""
from math import cos, sin, radians, sqrt
from pathlib import Path

TIKZ = Path(__file__).resolve().parent.parent / "tikz"

R_TERRE = 6371.0
A_ORBITE = R_TERRE + 20200.0
RT = 0.62                       # rayon de la Terre dans la figure (cm)
A = RT * A_ORBITE / R_TERRE     # rayon des orbites dans la figure
INCL = 55.0
AZIMUT = 25.0                   # direction d'où l'on regarde (degrés)
ELEV = 18.0                     # hauteur du point de vue au-dessus de l'équateur

COULEURS = ["sectioncolor", "firebrick3", "coveraccent!85!black",
            "vertpiece", "steelblue4!70", "gray!75!black"]


def vue(p):
    """(x, y, z) -> (abscisse, ordonnée, profondeur) ; profondeur > 0 : devant."""
    x, y, z = p
    a, e = radians(AZIMUT), radians(ELEV)
    # rotation autour de z pour amener la direction de vue sur l'axe x
    x1 = cos(a) * x + sin(a) * y
    y1 = -sin(a) * x + cos(a) * y
    # inclinaison autour de y
    x2 = cos(e) * x1 + sin(e) * z
    z2 = -sin(e) * x1 + cos(e) * z
    return y1, z2, x2


def orbite(omega, u, rayon=A, incl=INCL):
    """Point d'argument u sur l'orbite de nœud ascendant omega (degrés)."""
    o, i, u = radians(omega), radians(incl), radians(u)
    xp, yp = rayon * cos(u), rayon * sin(u)
    # rotation d'angle i autour de x, puis d'angle omega autour de z
    x, y, z = xp, yp * cos(i), yp * sin(i)
    return (cos(o) * x - sin(o) * y, sin(o) * x + cos(o) * y, z)


def fmt(q):
    return f"({q[0]:.3f},{q[1]:.3f})"


def morceaux(points, devant):
    """Suites de points consécutifs (cycliques) devant ou derrière."""
    n = len(points)
    garde = [(p[2] > 0) == devant for p in points]
    if all(garde):
        return [points + [points[0]]]
    debut = next(k for k in range(n) if not garde[k])
    res, cour = [], []
    for k in range(debut, debut + n + 1):
        if garde[k % n]:
            cour.append(points[k % n])
        elif cour:
            # prolonger d'un point de part et d'autre pour fermer les jonctions
            res.append([points[(k - len(cour) - 1) % n]] + cour + [points[k % n]])
            cour = []
    return res


def trace(points, style, devant):
    lignes = []
    for m in morceaux(points, devant):
        lignes.append(f"  \\draw[{style}] " + " -- ".join(fmt(q) for q in m) + ";")
    return lignes


def courbe(f, n=240):
    return [vue(f(360 * k / n)) for k in range(n)]


def terre():
    lignes = [
        "  % La Terre",
        f"  \\fill[thmboxbg] (0,0) circle ({RT});",
        f"  \\draw[gray!70] (0,0) circle ({RT});",
    ]
    equateur = courbe(lambda u: orbite(0, u, RT, 0))
    lignes += trace(equateur, "gray!70, thin", True)
    # méridien de Greenwich, partie visible
    meridien = courbe(lambda u: orbite(0, u, RT, 90))
    lignes += trace(meridien, "gray!45, thin", True)
    return lignes


def axe_polaire():
    n = vue((0, 0, RT * 1.6))
    s = vue((0, 0, -RT * 1.6))
    pn, ps = vue((0, 0, RT)), vue((0, 0, -RT))
    return [
        "  % Axe des pôles (parties hors du globe)",
        f"  \\draw[gray!70, thin] {fmt(pn)} -- {fmt(n)} node[etiq, above] {{N}};",
    ], [
        f"  \\draw[gray!70, thin] {fmt(s)} -- {fmt(ps)};",
    ]


def six_plans():
    lignes = ["% Généré par figures/gps/generer-orbites.py : ne pas modifier à la main.",
              "\\begin{tikzpicture}"]
    orbites = [courbe(lambda u, o=o: orbite(o, u)) for o in range(0, 360, 60)]
    axe_n, axe_s = axe_polaire()
    lignes += ["  % Moitiés arrière des orbites"] + axe_s
    for pts, c in zip(orbites, COULEURS):
        lignes += trace(pts, f"{c}, thin, opacity=0.55", False)
    lignes += terre()
    lignes += ["  % Moitiés avant des orbites"]
    for pts, c in zip(orbites, COULEURS):
        lignes += trace(pts, f"{c}, thick", True)
    lignes += axe_n
    lignes.append("\\end{tikzpicture}")
    return "\n".join(lignes) + "\n"


def un_plan():
    omega = 45.0
    phases = [20, 110, 200, 290]          # quatre satellites, à 90 degrés
    lignes = ["% Généré par figures/gps/generer-orbites.py : ne pas modifier à la main.",
              "\\begin{tikzpicture}"]
    pts = courbe(lambda u: orbite(omega, u))
    plan_eq = courbe(lambda u: orbite(0, u, A * 1.1, 0))
    axe_n, axe_s = axe_polaire()
    # plan de l'équateur (disque pâle) et ligne des nœuds
    lignes.append("  % Plan de l'équateur")
    lignes.append("  \\fill[gray!12] " + " -- ".join(fmt(q) for q in plan_eq) + " -- cycle;")
    lignes.append("  \\draw[gray!45, thin] " + " -- ".join(fmt(q) for q in plan_eq) + " -- cycle;")
    n1, n2 = vue(orbite(omega, 0)), vue(orbite(omega, 180))
    lignes.append(f"  \\draw[gray!60, dashed, thin] {fmt(n2)} -- {fmt(n1)};")
    lignes += axe_s
    lignes += trace(pts, "sectioncolor, thin, opacity=0.55", False)
    sats = [vue(orbite(omega, u)) for u in phases]
    for q in sats:
        if q[2] <= 0:
            lignes.append(f"  \\node[pt, opacity=0.55] at {fmt(q)} {{}};")
    lignes += terre()
    lignes += trace(pts, "sectioncolor, thick", True)
    for q in sats:
        if q[2] > 0:
            lignes.append(f"  \\node[pt, minimum size=4pt] at {fmt(q)} {{}};")
    # angle d'inclinaison au nœud ascendant
    o = radians(omega)
    noeud = orbite(omega, 0)
    e1 = (-sin(o), cos(o), 0.0)           # tangente à l'équateur
    e2 = (0.0, 0.0, 1.0)
    r = 0.75
    arc = [vue(tuple(noeud[j] + r * (cos(radians(t)) * e1[j] + sin(radians(t)) * e2[j])
                     for j in range(3))) for t in range(0, int(INCL) + 1, 5)]
    lignes.append("  % Inclinaison de 55 degrés au nœud ascendant")
    bout = tuple(noeud[j] + 1.3 * r * e1[j] for j in range(3))
    lignes.append(f"  \\draw[gray!60, thin] {fmt(vue(noeud))} -- {fmt(vue(bout))};")
    lignes.append("  \\draw[firebrick3, thick, -{Stealth[length=1.4mm]}] "
                  + " -- ".join(fmt(q) for q in arc) + ";")
    milieu = tuple(noeud[j] + 1.05 * r * (cos(radians(INCL / 2)) * e1[j]
                   + sin(radians(INCL / 2)) * e2[j]) for j in range(3))
    lignes.append(f"  \\node[etiq, firebrick3, right] at {fmt(vue(milieu))} {{$\\ang{{55}}$}};")
    lignes.append(f"  \\node[etiq, gray!60!black, below left] at {fmt(vue(orbite(0, AZIMUT - 80, A * 1.1, 0)))} {{plan de l'équateur}};")
    lignes += axe_n
    lignes.append("\\end{tikzpicture}")
    return "\n".join(lignes) + "\n"


if __name__ == "__main__":
    (TIKZ / "fig-gps-six-plans.tikz").write_text(six_plans(), encoding="utf-8")
    (TIKZ / "fig-gps-un-plan.tikz").write_text(un_plan(), encoding="utf-8")
    print("Figures écrites dans", TIKZ)
