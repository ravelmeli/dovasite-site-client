# -*- coding: utf-8 -*-
"""Devis BOSCO Construction Groupe SARL - site WordPress, chatbot, automatisation sociale.
Mise en page reprise du devis ETS LA GRÂCE. Usage : python3 tmp/pdfs/build_bosco_quote.py
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_RIGHT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                Table, TableStyle, PageBreak, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "output", "pdf", "BOSCO_Construction_Devis_site_chatbot_automatisation_Dovasite.pdf")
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
TOTAL_PAGES = 5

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
    c.drawRightString(W - M - 60, H - 44, "DEVIS / BOSCO CONSTRUCTION")
    c.setStrokeColor(BORDER)
    c.setLineWidth(0.6)
    c.line(M, 50, W - M, 50)
    c.drawString(M, 36, "contact@dovasite.com")
    c.drawCentredString(W / 2, 36, "dovasite.com")
    c.drawRightString(W - M - 60, 36, "DEVIS / %02d - %02d" % (doc.page, TOTAL_PAGES))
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
story = []

# ---------------- Page 1 : synthèse ----------------
story += [
    P("DEVIS / SITE WORDPRESS, CHATBOT ET AUTOMATISATION", "kicker"),
    P("BOSCO Construction Groupe SARL", "h1"),
    P("Site multilingue + modules A, B et C | Établi le 21 décembre 2026 | Validité : 30 jours", "sub"),
    box(P("Prestataire : RAVKEN LLC - Dovasite<br/>Ravel Kenne Meli, CEO<br/>"
          "Équipe de production basée à Ndogbong, Douala<br/>"
          "contact@dovasite.com • dovasite.com<br/>+237 656877350 • +1 315 227 2903")),
    Spacer(1, 12),
    P("Client : BOSCO Construction Groupe SARL<br/>Construction et BTP : génie civil, construction et rénovation, "
      "finitions intérieures et extérieures.<br/>Localisation communiquée : Douala, Cameroun.<br/>"
      "Contact WhatsApp : +237 652 32 18 97. Site existant : bosco-construction-groupe.com (inaccessible lors du contact)."),
    Spacer(1, 12),
    grid([
        ["DÉSIGNATION", "QTÉ", "MONTANT"],
        ["<b>A.</b> Refonte complète du site WordPress, jusqu’à 15 pages, responsive, SEO technique et local, "
         "formulaire de devis. Détail en page 2.", "1 forfait", "250 000 XAF"],
        ["<b>Option multilingue :</b> français et anglais, détection automatique de la langue et du pays, "
         "WhatsApp international et devis en FCFA, USD et EUR.", "1 forfait", "50 000 XAF"],
        ["<b>B.</b> Contact WhatsApp intégré et assistant conversationnel IA. Détail en page 3.", "1 module", "120 000 XAF"],
        ["<b>C.</b> Composant WordPress de préparation et de publication sur les réseaux sociaux, "
         "avec génération assistée par IA. Détail en page 3.", "1 module", "180 000 XAF"],
        ["<b>Hébergement WordPress :</b> 3 domaines .com vers le même site, hébergement cloud, SSL, "
         "sauvegardes, 3 e-mails, maintenance corrective de base. Détail en page 4.", "1re année", "OFFERT : 0 XAF"],
    ], [CW * 0.62, CW * 0.15, CW * 0.23]),
    Spacer(1, 12),
]
tot = Table([[P("TOTAL À PAYER (MISE EN PLACE)", "totl"), P("600 000 XAF", "totr")]], colWidths=[CW * 0.6, CW * 0.4])
tot.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), LIGHT), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                         ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                         ("TOPPADDING", (0, 0), (-1, -1), 12), ("BOTTOMPADDING", (0, 0), (-1, -1), 12)]))
story += [
    tot, Spacer(1, 10),
    P("Équivalent indicatif : 914,69 EUR (parité fixe 1 EUR = 655,957 XAF). Le montant contractuel est exprimé en XAF. "
      "<b>Récurrent :</b> hébergement offert la première année, puis 75 000 XAF/an à partir de la deuxième année. "
      "Les coûts d’utilisation de WhatsApp Business / API, des services d’IA et des réseaux sociaux restent à la "
      "charge du Client et ne sont pas inclus.", "small"),
    Spacer(1, 10),
    P("Fiscalité : traitement applicable à confirmer avant facturation, sans modification unilatérale du total convenu. "
      "Aucun paiement n’est constaté par ce devis. Les conditions détaillées sont celles du contrat de prestation "
      "identifié et accepté entre les parties, s’il est établi.", "tiny"),
    PageBreak(),
]

# ---------------- Page 2 : site ----------------
story += [
    P("A. PÉRIMÈTRE DU SITE", "kicker"),
    P("Un site WordPress pensé<br/>pour générer des demandes.", "h1"),
    P("Jusqu’à 15 pages, en français et en anglais, avec formulaire de devis et contacts directs.", "sub"),
    grid([
        ["PAGE / RUBRIQUE", "CONTENU PRÉVU"],
        ["Accueil premium", "Accroche, métiers, réalisations phares, chiffres et références confirmés, appels à l’action devis et WhatsApp."],
        ["Présentation", "Entreprise, histoire, méthode, équipe et engagements effectivement confirmés."],
        ["Services et expertises", "Page de synthèse puis trois pages métier : génie civil ; construction et rénovation ; finitions intérieures et extérieures."],
        ["Réalisations et projets", "Fiches projets filtrables (type, lieu, année). Jusqu’à 10 fiches intégrées à la mise en ligne ; ajouts ensuite par le Client."],
        ["Projets / chantiers", "Chantiers en cours ou récents, avec photos et étapes publiables."],
        ["Galerie photos et vidéos", "Médias fournis par le Client, optimisés pour le web ; vidéos via lecteur intégré."],
        ["Actualités et conseils", "Blogue structuré, catégories et modèle d’article ; jusqu’à 3 articles fournis mis en forme."],
        ["Témoignages", "Avis clients réels et autorisés, nom ou entreprise selon accord du témoin."],
        ["Demande de devis", "Formulaire qualifiant : type de travaux, lieu, surface, délai, budget, devise (FCFA, USD, EUR), pièces jointes."],
        ["Contact et localisation", "Carte, coordonnées, horaires, boutons WhatsApp et appel direct."],
        ["Pages légales", "Mentions légales et politique de confidentialité, à valider par le Client."],
    ], [CW * 0.28, CW * 0.72]),
    Spacer(1, 8),
    P("Multilingue et international", "h2"),
    P("Français et anglais sur l’ensemble des pages. Langue proposée selon le navigateur et le pays du visiteur, "
      "avec sélecteur manuel toujours disponible. Numéros WhatsApp au format international, devise choisie dans le "
      "formulaire de devis ; une éventuelle conversion affichée reste indicative. Architecture prête pour d’autres "
      "langues : 20 000 XAF par langue supplémentaire sur ce périmètre."),
    P("Intégration, SEO et réseaux", "h2"),
    P("Site adapté aux ordinateurs, tablettes et téléphones ; vitesse, titres, descriptions, balisage, plan du site, "
      "liens vers les réseaux sociaux et mots-clés BTP liés aux métiers et zones réellement desservies. Prise en main "
      "de WordPress d’une heure à distance. Aucun classement ni volume de demandes n’est garanti."),
    Spacer(1, 6),
    P("Pas de boutique, de paiement en ligne ni d’espace client. Les photos doivent représenter des chantiers réels "
      "ou être identifiées comme illustrations ; références, certifications et chiffres sont confirmés avant publication.", "small"),
    PageBreak(),
]

# ---------------- Page 3 : modules B et C ----------------
story += [
    P("B. WHATSAPP + CHATBOT IA | C. AUTOMATISATION SOCIALE", "kicker"),
    P("Qualifier les prospects<br/>et publier plus simplement.", "h1"),
    P("Deux modules intégrés au site, paramétrés avec les informations validées par BOSCO.", "sub"),
    P("B. WhatsApp et assistant conversationnel (120 000 XAF)", "h2"),
    grid([
        ["FONCTION", "CE QUI EST MIS EN PLACE"],
        ["Contact WhatsApp", "Bouton et liens contextuels sur toutes les pages, messages préremplis selon le service consulté."],
        ["Assistant IA", "Fenêtre de discussion sur le site, en français et en anglais : questions fréquentes, présentation des services."],
        ["Qualification", "Type de chantier, localisation, délai, budget et besoins ; récupération des coordonnées avec consentement."],
        ["Orientation", "Transfert vers WhatsApp ou l’équipe commerciale, avec résumé de la demande ; notification par e-mail."],
    ], [CW * 0.25, CW * 0.75]),
    Spacer(1, 4),
    P("Base de connaissances rédigée à partir des informations fournies par BOSCO ; l’assistant ne fixe ni prix ni "
      "délai ferme. L’intégration de l’API WhatsApp Business dépend de la validation du compte par Meta.", "small"),
    P("C. Publication sur les réseaux sociaux depuis WordPress (180 000 XAF)", "h2"),
    grid([
        ["FONCTION", "CE QUI EST MIS EN PLACE"],
        ["Création", "Publication préparée à partir d’un article ou d’une réalisation, avec ajout d’images et de hashtags."],
        ["Assistance IA", "Proposition de texte marketing adapté à chaque réseau, toujours modifiable avant envoi."],
        ["Diffusion", "Prévisualisation, programmation, publication automatique et historique des publications."],
        ["Réseaux", "Facebook et Instagram professionnels à la livraison ; LinkedIn ou autre réseau ajouté selon l’accès API disponible."],
        ["Évolution", "Structure conçue pour accueillir de nouveaux réseaux et fonctions, chiffrés à la demande."],
    ], [CW * 0.25, CW * 0.75]),
    Spacer(1, 4),
    P("Le Client fournit les accès administrateur à ses pages et comptes. Les règles et autorisations des plateformes "
      "peuvent limiter certaines fonctions ; aucune portée ni performance n’est garantie. La création de contenus "
      "réguliers, la gestion des comptes et la publicité ne sont pas incluses.", "small"),
    Spacer(1, 6),
    box(P("<b>Coûts externes non inclus</b> (comme précisé par le Client) : utilisation de WhatsApp Business / API, "
          "services d’IA (consommation des modèles) et éventuels outils tiers. Ils sont réglés directement par le "
          "Client, avec une estimation communiquée avant activation.", "small")),
    PageBreak(),
]

# ---------------- Page 4 : hébergement ----------------
story += [
    P("HÉBERGEMENT ET MAINTENANCE", "kicker"),
    P("Un site, trois adresses .com,<br/>la première année offerte.", "h1"),
    P("Les trois noms de domaine sont des portes d’entrée vers le même site.", "sub"),
    grid([
        ["INCLUS", "DÉTAIL"],
        ["3 noms de domaine .com", "Enregistrés au nom de BOSCO Construction Groupe SARL, selon disponibilité ; un domaine principal, deux redirections."],
        ["Hébergement cloud", "Adapté à WordPress, au multilingue et aux modules B et C."],
        ["Certificat SSL / HTTPS", "Sur les trois domaines, renouvellement automatique."],
        ["Sauvegardes", "Sauvegarde hebdomadaire et avant chaque mise à jour importante."],
        ["3 comptes e-mail professionnels", "Sur le domaine principal, configurés sur ordinateur et téléphone."],
        ["Maintenance corrective de base", "Correction des dysfonctionnements des éléments livrés, mises à jour et sécurité."],
    ], [CW * 0.33, CW * 0.67]),
    Spacer(1, 10),
    grid([
        ["PÉRIODE", "MONTANT"],
        ["Première année à compter de la mise en ligne", "Offert : 0 XAF"],
        ["À partir de la deuxième année", "75 000 XAF/an"],
    ], [CW * 0.67, CW * 0.33]),
    Spacer(1, 10),
    P("Ce qui n’est pas compris", "h2"),
    P("Nouvelles pages, nouvelles fonctions, refonte graphique, rédaction de contenus et mises à jour éditoriales : "
      "chiffrées séparément, ou couvertes par une maintenance évolutive de 10 000 XAF/mois si le Client la souscrit. "
      "Le renouvellement de l’an 2 est proposé avant échéance ; rien n’est reconduit sans accord. Le Client conserve "
      "la propriété de ses domaines, contenus et accès."),
    Spacer(1, 10),
    P("Qui sommes-nous ?", "h2"),
    P("Dovasite est une agence de création web et de communication numérique, filiale de la société RAVKEN LLC ; "
      "ce n’est pas une activité freelance individuelle. L’équipe de production est basée à Ndogbong, Douala, "
      "et accompagne le projet du cadrage à la mise en ligne."),
    PageBreak(),
]

# ---------------- Page 5 : conditions ----------------
story += [
    P("CONDITIONS ET ACCEPTATION", "kicker"),
    P("Un paiement en deux étapes.<br/>Un délai de 5 semaines.", "h1"),
    P("Les coordonnées de paiement seront communiquées avant le premier règlement.", "sub"),
    grid([
        ["ÉCHÉANCE", "PART", "MONTANT"],
        ["Au lancement", "50 %", "300 000 XAF"],
        ["Après réception", "50 %", "300 000 XAF"],
        ["TOTAL", "100 %", "600 000 XAF"],
    ], [CW * 0.55, CW * 0.18, CW * 0.27], bold_last=True),
    Spacer(1, 6),
    P("Calendrier et réception", "h2"),
    P("Délai prévisionnel : 5 semaines à compter de l’accord, de l’acompte, des accès et des contenus nécessaires "
      "(site en 3 semaines, puis modules B et C). Tout retard de fourniture ou de décision ajuste le planning. "
      "Deux séries de corrections regroupées dans le périmètre sont incluses. La réception est confirmée par écrit "
      "après vérification ; les défauts de conformité sont corrigés sans être décomptés comme retouches."),
    Spacer(1, 10),
    field("Client : adresse précise, représentant et références légales à compléter"),
    Spacer(1, 8),
    field("Moyen et coordonnées de paiement convenus"),
    Spacer(1, 8),
    two_fields("Client : nom, qualité, lieu et date", "RAVKEN LLC : lieu et date"),
    Spacer(1, 8),
    two_fields("Signature et cachet du Client", "Ravel Kenne Meli - CEO / signature", h=62),
]

doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=80, bottomMargin=66,
                      title="Devis BOSCO Construction Groupe SARL - Dovasite", author="RAVKEN LLC - Dovasite")
doc.addPageTemplates([PageTemplate(id="p", frames=[Frame(M, 66, W - 2 * M, H - 146, id="f",
                                                       leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)],
                                   onPage=decor)])
doc.build(story)
print(OUT)
