# -*- coding: utf-8 -*-
"""Pro forma Beone House : site Starter + réseaux sociaux X et Instagram (130 000 XAF).
Mise en page reprise du devis ETS LA GRÂCE. Usage : python3 tmp/pdfs/build_beone_proforma.py
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_RIGHT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                Table, TableStyle, PageBreak, KeepTogether, Flowable)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "output", "pdf", "Beone_House_Proforma_Dovasite.pdf")
LOGO = os.path.join(ROOT, "tmp", "pdfs", "dovasite_logo_reference.png")

for name, f in [("Arial", "LiberationSans-Regular.ttf"), ("Arial-Bold", "LiberationSans-Bold.ttf")]:
    pdfmetrics.registerFont(TTFont(name, "/usr/share/fonts/truetype/liberation/" + f))

GREEN = HexColor("#396A24")
DARK = HexColor("#17251C")
LIGHT = HexColor("#F3F7ED")
BORDER = HexColor("#D5DBD0")
GREY = HexColor("#5F6660")
TEXT = HexColor("#1E2420")

W, H = A4
M = 54
TOTAL_PAGES = 2

S = {
    "kicker": ParagraphStyle("k", fontName="Arial-Bold", fontSize=8.5, textColor=GREEN, leading=11, spaceAfter=10),
    "h1": ParagraphStyle("h1", fontName="Arial-Bold", fontSize=25, textColor=TEXT, leading=29, spaceAfter=6),
    "sub": ParagraphStyle("sub", fontName="Arial", fontSize=9, textColor=GREY, leading=12, spaceAfter=12),
    "h2": ParagraphStyle("h2", fontName="Arial-Bold", fontSize=11, textColor=TEXT, leading=14, spaceBefore=8, spaceAfter=4),
    "body": ParagraphStyle("b", fontName="Arial", fontSize=9.3, textColor=TEXT, leading=13.6),
    "small": ParagraphStyle("s", fontName="Arial", fontSize=8.6, textColor=GREY, leading=12),
    "tiny": ParagraphStyle("t", fontName="Arial", fontSize=7.6, textColor=GREY, leading=10.4),
    "cell": ParagraphStyle("c", fontName="Arial", fontSize=8.8, textColor=TEXT, leading=12),
    "cellb": ParagraphStyle("cb", fontName="Arial-Bold", fontSize=8.8, textColor=TEXT, leading=12),
    "th": ParagraphStyle("th", fontName="Arial-Bold", fontSize=7.8, textColor=white, leading=10),
    "label": ParagraphStyle("l", fontName="Arial-Bold", fontSize=8.4, textColor=TEXT, leading=11),
    "totl": ParagraphStyle("tl", fontName="Arial-Bold", fontSize=11, textColor=TEXT, leading=14),
    "totr": ParagraphStyle("tr", fontName="Arial-Bold", fontSize=18, textColor=GREEN, leading=22, alignment=TA_RIGHT),
}


def P(t, s="body"):
    return Paragraph(t, S[s])


def decor(c, doc):
    c.saveState()
    c.drawImage(LOGO, M, H - 50, width=72, height=72 * 732 / 2149, mask="auto")
    c.setFont("Arial", 7.5)
    c.setFillColor(GREY)
    c.drawString(M + 100, H - 44, "Filiale de RAVKEN LLC")
    c.drawRightString(W - M - 60, H - 44, "PRO FORMA / BEONE HOUSE")
    c.setStrokeColor(BORDER)
    c.setLineWidth(0.6)
    c.line(M, 50, W - M, 50)
    c.drawString(M, 36, "contact@dovasite.com")
    c.drawCentredString(W / 2, 36, "dovasite.com")
    c.drawRightString(W - M - 60, 36, "PRO FORMA / %02d - %02d" % (doc.page, TOTAL_PAGES))
    c.restoreState()


def grid(rows, widths, header=True, zebra=True, bold_last=False):
    data = []
    for i, r in enumerate(rows):
        st = "th" if (header and i == 0) else ("cellb" if bold_last and i == len(rows) - 1 else "cell")
        data.append([P(x, st) if isinstance(x, str) else x for x in r])
    t = Table(data, colWidths=widths)
    cmds = [("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("BOX", (0, 0), (-1, -1), 0.6, BORDER), ("INNERGRID", (0, 0), (-1, -1), 0.6, BORDER)]
    if header:
        cmds.append(("BACKGROUND", (0, 0), (-1, 0), DARK))
    if zebra:
        for i in range(1 if header else 0, len(rows)):
            if (i - (1 if header else 0)) % 2 == 1:
                cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(cmds))
    return t


def box(flow, bg=LIGHT, pad=12):
    t = Table([[flow]], colWidths=[W - 2 * M])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg), ("LEFTPADDING", (0, 0), (-1, -1), pad),
                           ("RIGHTPADDING", (0, 0), (-1, -1), pad), ("TOPPADDING", (0, 0), (-1, -1), pad),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), pad)]))
    return t


def field(label, h=26, width=None):
    width = width or (W - 2 * M)
    t = Table([[P(label, "label")], [""]], colWidths=[width], rowHeights=[None, h])
    t.setStyle(TableStyle([("BACKGROUND", (0, 1), (0, 1), LIGHT), ("BOX", (0, 1), (0, 1), 0.6, BORDER),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (0, 0), 5)]))
    return t


def two_fields(l1, l2, h=26):
    half = (W - 2 * M - 18) / 2
    t = Table([[field(l1, h, half), "", field(l2, h, half)]], colWidths=[half, 18, half])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t


CW = W - 2 * M


class CheckBox(Flowable):
    def wrap(self, aw, ah):
        return 10, 10

    def draw(self):
        self.canv.setStrokeColor(DARK)
        self.canv.setLineWidth(0.8)
        self.canv.rect(0, 0, 9, 9)
story = []

# ---------------- Page 1 ----------------
story += [
    P("FACTURE PRO FORMA - VERSION PRÉPARATOIRE", "kicker"),
    P("Beone House", "h1"),
    P("Site Starter + réseaux sociaux X et Instagram | Devise : XAF / FCFA | Établie le 21 décembre 2026 | "
      "Validité : 30 jours", "sub"),
    box(P("Émetteur : RAVKEN LLC - Dovasite<br/>Ravel Kenne Meli, CEO • EIN : 36-5078890<br/>"
          "4300 Ridgecrest Dr SE, Suite L, Rio Rancho, NM 87124, USA<br/>"
          "contact@dovasite.com • dovasite.com<br/>+237 656877350 • +1 315 227 2903")),
    Spacer(1, 12),
    P("Client : Beone House<br/>Meubles d’intérieur, décoration intérieure et design | Douala Grand Mall, Cameroun.<br/>"
      "Adresse précise, représentant, e-mail et numéro WhatsApp : à confirmer."),
    Spacer(1, 12),
    grid([
        ["DÉSIGNATION", "QTÉ", "PRIX UNITAIRE", "MONTANT"],
        ["<b>Site vitrine Starter</b> en français : une page, jusqu’à six sections (présentation, offre, sélection "
         "de meubles, savoir-faire, showroom, contact), demandes sur WhatsApp. Détail en page 2.",
         "1 forfait", "60 000", "60 000 XAF"],
        ["<b>Création et gestion des réseaux sociaux X (Twitter) et Instagram</b> : création ou configuration des "
         "deux comptes, puis animation formule Essentiel (5 créations par semaine). Premier mois. Détail en page 2.",
         "1 mois", "70 000", "70 000 XAF"],
    ], [CW * 0.55, CW * 0.12, CW * 0.15, CW * 0.18]),
    Spacer(1, 12),
]
tot = Table([[P("TOTAL DE LA PRESTATION", "totl"), P("130 000 XAF", "totr")]], colWidths=[CW * 0.6, CW * 0.4])
tot.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), LIGHT), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                         ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                         ("TOPPADDING", (0, 0), (-1, -1), 12), ("BOTTOMPADDING", (0, 0), (-1, -1), 12)]))
story += [
    tot, Spacer(1, 10),
    P("Fiscalité : taxes applicables ou régime à confirmer avant émission pour paiement, sans modification "
      "unilatérale du total convenu.", "small"),
    Spacer(1, 6),
    P("Échéances : 100 000 XAF au lancement, puis 30 000 XAF après réception du site (page 2). Les mois suivants "
      "d’animation, le domaine et l’hébergement à partir de la deuxième année sont hors total initial. Budget "
      "publicitaire, vidéos motion design et prises de vue non compris.", "small"),
    Spacer(1, 10),
    P("Document préparatoire non acquitté, ne constituant pas une facture définitive. Aucun paiement n’est constaté.",
      "tiny"),
    PageBreak(),
]

# ---------------- Page 2 ----------------
story += [
    P("PÉRIMÈTRE, CONDITIONS ET PAIEMENT", "kicker"),
    P("Un site en deux semaines.<br/>Vos comptes animés dès le lancement.", "h1"),
    P("Les coordonnées de paiement seront communiquées avant le premier règlement.", "sub"),
    grid([
        ["ÉCHÉANCE", "DÉTAIL", "MONTANT"],
        ["Au lancement", "Acompte site 50 % (30 000) + premier mois réseaux sociaux (70 000)", "100 000 XAF"],
        ["Après réception du site", "Solde site 50 %", "30 000 XAF"],
        ["TOTAL", "", "130 000 XAF"],
    ], [CW * 0.27, CW * 0.52, CW * 0.21], bold_last=True),
    P("Site vitrine Starter (60 000 XAF)", "h2"),
    P("Une page en français, jusqu’à six sections, adaptée au mobile et à l’ordinateur, boutons WhatsApp, "
      "localisation du showroom au Douala Grand Mall et référencement de base (titres, descriptions, images). "
      "Sélection de meubles à partir des photos et informations fournies ; volume arrêté avant intégration. "
      "Pas de panier ni de paiement en ligne. Délai prévisionnel : deux semaines après accord, acompte et contenus. "
      "Deux séries de retours regroupés ; réception confirmée par écrit."),
    P("Réseaux sociaux X et Instagram (70 000 XAF, premier mois)", "h2"),
    P("Création ou configuration des comptes X et Instagram au nom de Beone House : nom, description, coordonnées, "
      "photo de profil, liens et sécurisation des accès ; le Client fournit les codes de vérification. Animation "
      "formule Essentiel : par semaine, 1 visuel, 1 carrousel et 3 vidéos courtes, communs aux deux comptes puis "
      "adaptés, à partir des médias fournis. Sans engagement : chaque mois suivant, 70 000 XAF payés en début de "
      "mois, après confirmation. Tournage, motion design, modération continue et publicité non inclus."),
    P("Hébergement, domaine et maintenance", "h2"),
    P("Hébergement offert la première année à compter de la mise en ligne, puis 50 000 XAF/an. Le Client achète et "
      "renouvelle son nom de domaine et fournit un accès délégué ou modifie les DNS. Un mois de maintenance offert "
      "après réception ; ensuite facultative à 10 000 XAF/mois, uniquement sur souscription."),
    Spacer(1, 6),
    P("Les modalités détaillées et les responsabilités sont celles des documents de commande convenus entre les "
      "parties. Aucun classement Google, nombre d’abonnés ni volume de ventes n’est garanti.", "tiny"),
]

doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=80, bottomMargin=66,
                      title="Pro forma Beone House - Dovasite", author="RAVKEN LLC - Dovasite")
doc.addPageTemplates([PageTemplate(id="p", frames=[Frame(M, 66, W - 2 * M, H - 146, id="f",
                                                       leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)],
                                   onPage=decor)])
doc.build(story)
print(OUT)
