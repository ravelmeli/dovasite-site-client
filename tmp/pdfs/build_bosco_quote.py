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
                                Table, TableStyle, PageBreak, KeepTogether, Flowable)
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
TOTAL_PAGES = 7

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


class CheckBox(Flowable):
    def wrap(self, aw, ah):
        return 10, 10

    def draw(self):
        self.canv.setStrokeColor(DARK)
        self.canv.setLineWidth(0.8)
        self.canv.rect(0, 0, 9, 9)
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
        ["<b>Option multilingue :</b> français et anglais validés, traduction automatique dans la langue du "
         "téléphone du visiteur (plus de 100 langues), WhatsApp international, prix convertis en FCFA, EUR et USD.",
         "1 forfait", "70 000 XAF"],
        ["<b>B.</b> Assistant conversationnel IA sur le site, qualification des prospects et relais vers "
         "WhatsApp. Détail en page 3.", "1 module", "120 000 XAF"],
        ["<b>C.</b> Composant WordPress de préparation et de publication sur les réseaux sociaux, "
         "avec génération assistée par IA. Détail en page 3.", "1 module", "180 000 XAF"],
        ["<b>Optimisation de la fiche Google Business Profile</b> existante : informations, services, zones, "
         "photos, liens vers le site et WhatsApp. Détail en page 4.", "1 fiche", "20 000 XAF"],
        ["<b>Hébergement WordPress :</b> 3 domaines .com vers le même site, hébergement cloud, SSL, "
         "sauvegardes, 3 e-mails, maintenance corrective de base. Détail en page 4.", "1re année", "OFFERT : 0 XAF"],
    ], [CW * 0.62, CW * 0.15, CW * 0.23]),
    Spacer(1, 12),
]
tot = Table([[P("TOTAL À PAYER (MISE EN PLACE)", "totl"), P("640 000 XAF", "totr")]], colWidths=[CW * 0.6, CW * 0.4])
tot.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), LIGHT), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                         ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                         ("TOPPADDING", (0, 0), (-1, -1), 12), ("BOTTOMPADDING", (0, 0), (-1, -1), 12)]))
story += [
    tot, Spacer(1, 10),
    P("Équivalent indicatif : 975,67 EUR (parité fixe 1 EUR = 655,957 XAF). Le montant contractuel est exprimé en XAF. "
      "<b>Récurrent :</b> hébergement offert la première année, puis 75 000 XAF/an à partir de la deuxième année. "
      "Les coûts d’utilisation de WhatsApp Business / API, des services d’IA, des réseaux sociaux et l’abonnement "
      "éventuel de l’outil de traduction automatique restent à la charge du Client et ne sont pas inclus. <b>Options mensuelles et ponctuelles facultatives en pages 5 et 6</b>, "
      "non comprises dans ce total.", "small"),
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
    P("Jusqu’à 15 pages, dans la langue de chaque visiteur, avec formulaire de devis et contacts directs.", "sub"),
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
        ["Demande de devis", "Formulaire qualifiant : type de travaux, lieu, surface, délai, budget, devise (FCFA, EUR, USD), pièces jointes."],
        ["Contact et localisation", "Carte, coordonnées, horaires, boutons WhatsApp et appel direct."],
        ["Pages légales", "Mentions légales et politique de confidentialité, à valider par le Client."],
    ], [CW * 0.28, CW * 0.72]),
    Spacer(1, 8),
    P("Multilingue et international", "h2"),
    P("Français et anglais sur l’ensemble des pages ; traduction anglaise réalisée par Dovasite et validée par le "
      "Client sous 5 jours ouvrés. Plus de 100 autres langues en traduction automatique non relue : le site "
      "s’affiche directement dans la langue du téléphone du visiteur, avec sélecteur manuel. Prix indicatifs « à partir de » saisis en FCFA par BOSCO et affichés dans la devise du "
      "visiteur : EUR à parité fixe, USD au taux mis à jour chaque jour, avec la mention « conversion indicative ». "
      "Un seul numéro WhatsApp au format international, message prérempli dans la langue de la page."),
    P("Intégration, SEO et réseaux", "h2"),
    P("Site adapté aux ordinateurs, tablettes et téléphones ; vitesse, titres, descriptions, balisage, plan du site, "
      "liens vers les réseaux sociaux et mots-clés BTP liés aux métiers et zones réellement desservies. Prise en main "
      "de WordPress d’une heure à distance. Aucun classement ni volume de demandes n’est garanti."),
    Spacer(1, 3),
    P("Pas de boutique, de paiement en ligne ni d’espace client. Photos de chantiers réels ou identifiées comme "
      "illustrations ; références et chiffres confirmés avant publication.", "small"),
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
        ["Assistant IA", "Fenêtre de discussion sur le site, dans la langue du visiteur : questions fréquentes, présentation des services."],
        ["Qualification", "Type de chantier, localisation, surface, délai, budget et devise ; coordonnées recueillies avec consentement."],
        ["Suivi des prospects", "Demandes enregistrées dans WordPress (consultables et exportables) et notifiées à une adresse e-mail."],
        ["Relais WhatsApp", "Bouton « Continuer sur WhatsApp » avec le résumé de la demande prérempli, vers le numéro de BOSCO."],
    ], [CW * 0.25, CW * 0.75]),
    Spacer(1, 4),
    P("Base de connaissances établie à partir des questions fréquentes fournies par BOSCO ; l’assistant ne donne que "
      "les prix indicatifs validés, jamais de prix ni de délai ferme. Limitation anti-abus et plafond de dépense IA "
      "mensuel. Les réponses automatiques à l’intérieur de WhatsApp ne sont pas incluses.", "small"),
    P("C. Publication sur les réseaux sociaux depuis WordPress (180 000 XAF)", "h2"),
    grid([
        ["FONCTION", "CE QUI EST MIS EN PLACE"],
        ["Création", "Publication préparée à partir d’un article ou d’une réalisation, avec ajout d’images et de hashtags."],
        ["Assistance IA", "Proposition de texte marketing adapté à chaque réseau, toujours modifiable avant envoi."],
        ["Diffusion", "Prévisualisation, programmation, publication après validation humaine, historique et alerte en cas d’échec."],
        ["Réseaux", "Page Facebook et compte Instagram professionnel de BOSCO."],
        ["Évolution", "Structure conçue pour accueillir de nouveaux réseaux et fonctions, chiffrés à la demande."],
    ], [CW * 0.25, CW * 0.75]),
    Spacer(1, 4),
    P("Le Client fournit les accès administrateur à ses pages et comptes. Les règles et autorisations des plateformes "
      "peuvent limiter certaines fonctions ; aucune portée ni performance n’est garantie. La création de contenus "
      "réguliers, la gestion des comptes et la publicité sont proposées en option (page 5).", "small"),
    Spacer(1, 6),
    box(P("<b>Coûts externes non inclus</b> (comme précisé par le Client) : utilisation de WhatsApp Business / API, "
          "services d’IA (consommation des modèles), abonnement de traduction automatique, budget publicitaire et éventuels outils tiers. Ils sont réglés directement par le "
          "Client, avec une estimation communiquée avant activation.", "small")),
    PageBreak(),
]

# ---------------- Page 4 : hébergement ----------------
story += [
    P("HÉBERGEMENT, MAINTENANCE ET FICHE GOOGLE", "kicker"),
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
      "chiffrées séparément ou couvertes par les options des pages 5 et 6 si le Client les souscrit. "
      "Le renouvellement de l’an 2 est proposé avant échéance ; rien n’est reconduit sans accord. Le Client conserve "
      "la propriété de ses domaines, contenus et accès."),
    Spacer(1, 6),
    P("Optimisation de la fiche Google (20 000 XAF)", "h2"),
    P("Fiche Google Business Profile existante : catégories, services, zones desservies, horaires, description, photos "
      "réelles, liens vers le site et WhatsApp. Accès propriétaire ou gestionnaire fourni par le Client ; aucune "
      "validation, avis ou position garantis."),
    Spacer(1, 6),
    P("Qui sommes-nous ?", "h2"),
    P("Dovasite est une agence de création web et de communication numérique, filiale de la société RAVKEN LLC ; "
      "ce n’est pas une activité freelance individuelle. L’équipe de production est basée à Ndogbong, Douala, "
      "et accompagne le projet du cadrage à la mise en ligne."),
    PageBreak(),
]


# ---------------- Page 5 : options facultatives ----------------
REC = '<br/><font name="Arial-Bold" color="#396A24" size="7.5">RECOMMANDÉ</font>'


def opt_table(rows):
    data = [[P("", "th"), P("OPTION", "th"), P("CONTENU", "th"), P("PRIX", "th")]]
    recs = []
    for i, (name, desc, price, rec) in enumerate(rows, start=1):
        data.append([CheckBox(), P("<b>%s</b>%s" % (name, REC if rec else ""), "cell"), P(desc, "cell"), P(price, "cellb")])
        if rec:
            recs.append(i)
    t = Table(data, colWidths=[CW * 0.06, CW * 0.24, CW * 0.48, CW * 0.22])
    cmds = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("BACKGROUND", (0, 0), (-1, 0), DARK),
            ("TOPPADDING", (0, 0), (-1, -1), 4.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
            ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ("BOX", (0, 0), (-1, -1), 0.6, BORDER), ("INNERGRID", (0, 0), (-1, -1), 0.6, BORDER)]
    for i in recs:
        cmds.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(cmds))
    return t


story += [
    P("OPTIONS MENSUELLES FACULTATIVES", "kicker"),
    P("Faire vivre le site.", "h1"),
    P("Cochez les options souhaitées. Elles ne s’ajoutent pas au total de 640 000 XAF et ne sont facturées que si "
      "elles sont cochées. Une seule formule par rubrique.", "sub"),
    P("Contenus pour les réseaux sociaux", "h2"),
    opt_table([
        ("Essentiel", "Par semaine : 1 visuel, 1 carrousel, 3 vidéos (5 créations).", "70 000 XAF/mois", False),
        ("Business", "Par semaine : 1 visuel, 2 carrousels, 4 vidéos (7 créations).", "100 000 XAF/mois", True),
        ("Visibilité", "Par semaine : 4 visuels, 4 carrousels, 6 vidéos (14 créations).", "150 000 XAF/mois", False),
    ]),
    Spacer(1, 3),
    P("Créations communes aux réseaux, adaptées et programmées via le module C, après validation du Client. "
      "Tournage, budget publicitaire et modération non inclus sauf accord écrit.", "tiny"),
    P("Articles de blog SEO", "h2"),
    opt_table([
        ("10 articles/mois", "Rédaction, mise en forme et publication sur le blog, en français et en anglais, "
         "mots-clés BTP et localités réelles.", "35 000 XAF/mois", True),
        ("20 articles/mois", "Même prestation, volume doublé.", "45 000 XAF/mois", False),
        ("30 articles/mois", "Même prestation, volume triplé.", "55 000 XAF/mois", False),
    ]),
    P("Publicité Meta Ads (Facebook et Instagram)", "h2"),
    opt_table([
        ("Campagne de test", "Configuration 5 000 XAF par campagne + commission de 25 % du budget média brut.",
         "5 000 XAF + 25 %", False),
        ("Starter", "Budget conseillé jusqu’à 100 000 XAF/mois : paramétrage, ciblage, suivi, rapport mensuel.",
         "30 000 XAF/mois", True),
        ("Business", "Budget conseillé de 100 000 à 400 000 XAF/mois : prospection, reciblage, tests A/B, "
         "deux rapports par mois.", "60 000 XAF/mois", False),
    ]),
    Spacer(1, 3),
    P("Frais de gestion seuls : le budget média et les taxes de la plateforme s’ajoutent et sont réglés par le Client. "
      "La commission de test ne se cumule pas avec un forfait mensuel. Aucun résultat garanti.", "tiny"),
    P("Maintenance et pages", "h2"),
    opt_table([
        ("Maintenance mensuelle", "Surveillance, mises à jour, sécurité, 1 h de modifications simples par mois "
         "et rapport, en plus de la maintenance corrective incluse dans l’hébergement.", "10 000 XAF/mois", True),
        ("Pack pages mensuel", "Jusqu’à 10 pages simples par mois, en français et en anglais.", "30 000 XAF/mois", False),
    ]),
    Spacer(1, 3),
    P("Options mensuelles sans engagement de durée, payables en début de mois, résiliables avant le mois suivant.", "tiny"),
    PageBreak(),
    P("OPTIONS PONCTUELLES FACULTATIVES", "kicker"),
    P("Compléter le projet à la demande.", "h1"),
    P("Facturées à la commande, uniquement si elles sont cochées ; non comprises dans le total de 640 000 XAF.", "sub"),
    P("Interventions et nouvelles pages", "h2"),
    opt_table([
        ("Intervention ponctuelle", "Modification ou intervention à la demande, sans abonnement.", "25 000 XAF/intervention", False),
        ("Page à l’unité", "Nouvelle page en français et en anglais ; prix confirmé avant réalisation selon la complexité.",
         "5 000 à 25 000 XAF/page", False),
    ]),
    P("Vidéos motion design", "h2"),
    opt_table([
        ("Vidéo 15 secondes", "Un format au choix, scénario, textes animés, musique, voix synthétique au choix.", "20 000 XAF", False),
        ("Vidéo 30 secondes", "Même contenu ; idéale pour présenter BOSCO ou une réalisation.", "35 000 XAF", True),
        ("Vidéo 60 secondes", "Même contenu, format long pour le site et les réseaux.", "60 000 XAF", False),
    ]),
    Spacer(1, 3),
    P("À partir des photos et vidéos fournies par BOSCO. Deux séries de retours ; première version indicative en "
      "3, 5 ou 7 jours ouvrés après acompte, contenus et scénario validé. Format supplémentaire : 5 000 à 10 000 XAF "
      "(≤ 30 s) ou 20 000 XAF (60 s). Voix humaine et versions supplémentaires sur devis.", "tiny"),
    P("Simulateur d’estimation", "h2"),
    opt_table([
        ("Simulateur en ligne", "Le visiteur choisit le type de travaux, la surface et le niveau de finition, et obtient "
         "une estimation indicative en FCFA, EUR ou USD, transmise avec sa demande de devis. Barème fourni par BOSCO.",
         "50 000 XAF", False),
    ]),
    Spacer(1, 3),
    P("L’estimation affichée reste indicative ; seul le devis établi par BOSCO après étude engage l’entreprise.", "tiny"),
    PageBreak(),
]

# ---------------- Page 7 : conditions ----------------
story += [
    P("CONDITIONS ET ACCEPTATION", "kicker"),
    P("Un paiement en deux étapes.<br/>Un délai de 5 semaines.", "h1"),
    P("Les coordonnées de paiement seront communiquées avant le premier règlement.", "sub"),
    grid([
        ["ÉCHÉANCE", "PART", "MONTANT"],
        ["Au lancement", "50 %", "320 000 XAF"],
        ["Après réception", "50 %", "320 000 XAF"],
        ["TOTAL", "100 %", "640 000 XAF"],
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
    field("Options facultatives retenues (pages 5 et 6)"),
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
