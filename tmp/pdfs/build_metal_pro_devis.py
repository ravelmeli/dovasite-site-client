# -*- coding: utf-8 -*-
"""Devis ETS METAL PRO : pack Starter 59 000 XAF + vidéo motion design de 30 s offerte.
Styles repris de build_beone_proforma.py. Usage : python3 tmp/pdfs/build_metal_pro_devis.py
"""
import os
ICI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(ICI, "build_beone_proforma.py"), encoding="utf-8").read().split("# ---------------- Page 1")[0]
src = (src.replace("Beone_House_Proforma_Dovasite.pdf", "ETS_METAL_PRO_Devis_site_Starter_Dovasite.pdf")
          .replace("PRO FORMA / BEONE HOUSE", "DEVIS / ETS METAL PRO").replace("PRO FORMA / %02d", "DEVIS / %02d")
          .replace("TOTAL_PAGES = 2", "TOTAL_PAGES = 3").replace("W - M - 60", "W - M"))
exec(compile(src.replace("__file__", repr(os.path.join(ICI, "x.py"))), "styles", "exec"))

# ---------------- Page 1 : offre ----------------
story += [
    P("DEVIS / CRÉATION DE SITE INTERNET", "kicker"),
    P("ETS METAL PRO", "h1"),
    P("Pack Starter | Français | Devise : XAF / FCFA | Établi le 29 décembre 2026 | Validité : 30 jours", "sub"),
    box(P("Prestataire : RAVKEN LLC - Dovasite<br/>Ravel Kenne Meli, CEO • EIN : 36-5078890<br/>"
          "4300 Ridgecrest Dr SE, Suite L, Rio Rancho, NM 87124, USA<br/>"
          "contact@dovasite.com • dovasite.com<br/>+237 656 877 350 • +1 315 227 2903")),
    Spacer(1, 12),
    P("<b>Client : ETS METAL PRO</b>"),
    Spacer(1, 6),
    two_fields("Représentant et qualité", "Téléphone / WhatsApp"),
    Spacer(1, 6),
    two_fields("Ville et adresse", "E-mail"),
    Spacer(1, 14),
    grid([
        ["DÉSIGNATION", "QTÉ", "MONTANT"],
        ["<b>Création d’un site internet, pack Starter</b> : une page en français, jusqu’à 6 sections, bouton WhatsApp, "
         "1 adresse e-mail professionnelle et 15 jours de support. Détail en page 2.", "1 forfait", "59 000 XAF"],
        ["<b>Vidéo publicitaire motion design de 30 secondes</b> : un format, textes animés, musique et voix off. "
         "Détail en page 2.", "1 vidéo", "<b>OFFERT : 0 XAF</b>"],
    ], [CW * 0.62, CW * 0.14, CW * 0.24]),
    Spacer(1, 12),
]
tot = Table([[P("TOTAL À PAYER", "totl"), P("59 000 XAF", "totr")]], colWidths=[CW * 0.6, CW * 0.4])
tot.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), LIGHT), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")] +
                        [(k, (0, 0), (-1, -1), 12) for k in ("LEFTPADDING", "RIGHTPADDING", "TOPPADDING", "BOTTOMPADDING")]))
story += [
    tot, Spacer(1, 10),
    P("La vidéo est entièrement offerte : elle ne s’ajoute pas au prix du site. Le nom de domaine et l’hébergement ne "
      "sont pas compris dans ce total (page 3). Ce devis ne comprend aucun abonnement mensuel.", "small"),
    Spacer(1, 6),
    P("Fiscalité : traitement applicable à confirmer avant facturation, sans modification unilatérale du total convenu. "
      "Aucun paiement n’est constaté par ce devis.", "tiny"),
    PageBreak(),
]

# ---------------- Page 2 : contenu ----------------
story += [
    P("CE QUE VOUS RECEVEZ", "kicker"),
    P("Un site clair.<br/>Une vidéo offerte.", "h1"),
    P("Le contenu définitif est validé avec ETS METAL PRO avant la mise en ligne.", "sub"),
    grid([
        ["SECTION", "CONTENU PRÉVU"],
        ["1. Accueil", "Nom et logo, activité en une phrase et bouton WhatsApp."],
        ["2. À propos", "Présentation de l’entreprise et de sa façon de travailler."],
        ["3. Services", "Présentation des principaux services."],
        ["4. Réalisations", "Photos des travaux, fournies par l’entreprise."],
        ["5. Questions fréquentes", "Réponses courtes aux questions les plus posées par vos clients."],
        ["6. Contact", "Coordonnées, horaires, WhatsApp et liens vers les réseaux sociaux."],
    ], [CW * 0.28, CW * 0.72]),
    P("Aussi compris dans le pack Starter", "h2"),
    P("• Installation et réglage de WordPress et du thème, design adapté à l’identité de l’entreprise<br/>"
      "• Affichage adapté à l’ordinateur, à la tablette et au téléphone<br/>"
      "• Référencement (SEO) de base, certificat SSL et sécurisation de WordPress<br/>"
      "• 1 adresse e-mail professionnelle<br/>"
      "• 15 jours de support après la livraison"),
    P("Vidéo publicitaire de 30 secondes offerte", "h2"),
    P("Une vidéo motion design réalisée à partir de vos photos et vidéos : scénario court, textes animés, musique et "
      "voix off. Le texte et la langue sont validés avant la production. Livraison en MP4, dans un format au choix : "
      "vertical, carré ou horizontal. Deux séries de retours regroupés."),
    P("Non compris", "h2"),
    P("Site : pages supplémentaires, autre langue, blog, boutique et paiement en ligne. Vidéo : tournage, déplacement, "
      "formats supplémentaires et budget publicitaire. Chaque ajout fait l’objet d’un accord et d’un prix séparés. "
      "Aucun classement Google ni nombre de clients n’est garanti."),
    PageBreak(),
]

# ---------------- Page 3 : conditions ----------------
story += [
    P("CONDITIONS ET ACCEPTATION", "kicker"),
    P("Un paiement en deux étapes.<br/>Un délai de 10 jours.", "h1"),
    P("Les coordonnées de paiement seront communiquées avant le premier règlement.", "sub"),
    grid([
        ["ÉCHÉANCE", "PART", "MONTANT"],
        ["Au lancement", "50 %", "29 500 XAF"],
        ["Après réception du site et de la vidéo", "50 %", "29 500 XAF"],
        ["TOTAL", "100 %", "59 000 XAF"],
    ], [CW * 0.55, CW * 0.18, CW * 0.27], bold_last=True),
    P("Délai et réception", "h2"),
    P("Délai prévisionnel : 10 jours après l’accord, l’acompte et la réception des contenus (logo, textes, photos, "
      "coordonnées). Un retard dans l’envoi des contenus décale la livraison. Deux séries de corrections regroupées "
      "sont comprises pour le site. La réception est confirmée par écrit."),
    P("Nom de domaine et hébergement", "h2"),
    P("Ils ne font pas partie du pack Starter. Le Client achète et renouvelle son nom de domaine, qui reste à son nom. "
      "Si le Client n’a pas encore d’hébergement, son prix est convenu par écrit avant la mise en ligne. L’adresse "
      "e-mail professionnelle nécessite un nom de domaine et un hébergement actifs."),
    P("Après la livraison", "h2"),
    P("Le support de 15 jours couvre les questions d’utilisation et la correction des défauts. Aucune maintenance payante "
      "n’est activée sans l’accord du Client."),
    Spacer(1, 14),
    two_fields("Client : nom, qualité, lieu et date", "RAVKEN LLC : lieu et date"),
    Spacer(1, 10),
    two_fields("Signature du Client, « Bon pour accord »", "Ravel Kenne Meli, CEO : signature", 64),
]
doc = BaseDocTemplate(OUT, pagesize=A4, title="Devis ETS METAL PRO - Dovasite", author="RAVKEN LLC - Dovasite")
doc.addPageTemplates([PageTemplate(id="p", frames=[Frame(M, 66, W - 2 * M, H - 146, id="f", leftPadding=0, rightPadding=0,
                                                       topPadding=0, bottomPadding=0)], onPage=decor)])
doc.build(story)
print(OUT)
