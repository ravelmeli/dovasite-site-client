import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';

export type Language = 'FR' | 'EN';

interface LanguageContextType {
  lang: Language;
  setLang: (lang: Language) => void;
  t: (key: string) => string;
}

const LanguageContext = createContext<LanguageContextType | undefined>(undefined);

export const translations: Record<Language, Record<string, string>> = {
  FR: {
    // Top Bar & Header
    'top.hub': 'Hub USA : 3479 Holmead place NW, Washington DC 20010',
    'top.whatsapp': 'WhatsApp Direct',
    'nav.guide': 'Guide Adresse USA',
    'nav.services': 'Services',
    'nav.calculator': 'Calculateur Tarif',
    'nav.tracking': 'Suivi Colis',
    'nav.pricing': 'Tarifs & Plans',
    'nav.contact': 'Contact',
    'nav.notify': 'Notifier un Colis',
    'nav.quote': 'Devis Express',
    'nav.menu': 'Menu & Coordonnées',

    // Hero
    'hero.badge': 'USA AT YOUR DOOR STEP · LES ÉTATS-UNIS À VOTRE PORTE',
    'hero.title_pre': 'Liaison express & sécurisée entre les ',
    'hero.title_usa': 'États-Unis',
    'hero.title_mid': ' et le ',
    'hero.title_cmr': 'Cameroun',
    'hero.subtitle': 'Nous assurons la liaison entre les États-Unis et le Cameroun avec rapidité, sécurité et fiabilité. Fret aérien express (5-7 jours), stockage & consolidation gratuite, et achats assistés sur les plus grands sites américains.',
    'hero.cta_guide': 'Voir le Guide d\'Adresse USA',
    'hero.cta_notify': 'Notifier un Colis Envoyé',
    'hero.stat_air': '5 - 7 Jours',
    'hero.stat_air_sub': 'Fret aérien express',
    'hero.stat_hub': 'Washington DC',
    'hero.stat_hub_sub': 'Hub de réception US',
    'hero.stat_secure': '100% Sécurisé',
    'hero.stat_secure_sub': 'Dédouanement géré',
    'hero.stat_assisted': 'Achats Assistés',
    'hero.stat_assisted_sub': 'Amazon, eBay, Apple',

    // Feature Cards
    'feat.air.title': 'Fret Aérien Express',
    'feat.air.timing': '5 à 7 jours ouvrés',
    'feat.air.desc': 'Liaison directe régulière entre Washington DC et les aéroports de Douala & Yaoundé. Idéal pour colis urgents, ordinateurs, smartphones et documents.',
    'feat.air.f1': 'Départs chaque semaine',
    'feat.air.f2': 'Dédouanement complet inclus',
    'feat.air.f3': 'Tarif compétitif au kilo',
    'feat.air.link': 'Simuler fret aérien',

    'feat.consol.title': 'Stockage & Consolidation',
    'feat.consol.timing': 'Jusqu\'à 30 jours gratuits',
    'feat.consol.desc': 'Achetez sur plusieurs boutiques américaines à votre rythme et nous regroupons tous vos colis dans un seul carton à Washington DC.',
    'feat.consol.f1': 'Stockage gratuit jusqu\'à 30 jours',
    'feat.consol.f2': 'Optimisation du poids volumétrique',
    'feat.consol.f3': 'Photos de contrôle avant expédition',
    'feat.consol.link': 'Utiliser notre adresse USA',

    'feat.shop.title': 'Achats Assistés USA',
    'feat.shop.timing': 'Personal Shopper en ligne',
    'feat.shop.desc': 'Commandez sur les boutiques en ligne américaines (Amazon, Apple, Walmart, eBay, Best Buy, Sephora) même sans moyen de paiement aux USA.',
    'feat.shop.f1': 'Paiement en FCFA accepté',
    'feat.shop.f2': 'Inspection et test des produits',
    'feat.shop.f3': 'Regroupement de commandes',
    'feat.shop.link': 'Demander un achat assisté',

    // Address Guide
    'guide.badge': 'Guide d\'Expédition Pas-à-Pas',
    'guide.title': 'Comment adresser vos colis aux USA pour une livraison au Cameroun',
    'guide.subtitle': 'Faites vos achats sur Amazon, eBay, Walmart, Shein, Apple ou recevez des paquets de vos proches. Remplissez l\'adresse de livraison américaine exactement comme ci-dessous.',
    'guide.box_title': 'Personnalisez vos informations pour générer votre gabarit prêt à copier',
    'guide.box_desc': 'Indiquez votre nom et numéro camerounais pour créer automatiquement l\'étiquette exacte à coller dans votre commande.',
    'guide.copy_all': 'Copier l\'adresse complète',
    'guide.copied_all': 'Adresse complète copiée !',
    'guide.lbl_name': 'Votre Nom & Prénom (Destinataire Cameroun)',
    'guide.lbl_phone': 'Votre Téléphone Cameroun (WhatsApp)',
    'guide.lbl_city': 'Ville de Réception au Cameroun',
    'guide.step1_label': '1. Nom (Société)',
    'guide.step1_instr': 'Au niveau du nom vous devez obligatoirement mettre le nom de notre société.',
    'guide.step2_label': '2. Prénom (Destinataire final)',
    'guide.step2_instr': 'Mettez votre nom et prénom ou celui de la personne qui retirera le colis au Cameroun.',
    'guide.step3_label': '3. Adresse principale',
    'guide.step3_instr': 'Adresse physique certifiée de notre entrepôt logistique à Washington DC.',
    'guide.step4_label': '4. Complément d\'adresse (Indispensable)',
    'guide.step4_instr': 'Votre numéro camerounais suivi de la ville de destination (ex: DLA pour Douala, YDE pour Yaoundé).',
    'guide.step5_label': '5. Code postal et Ville',
    'guide.step5_instr': 'Ville : Washington DC | Code postal : 20010',
    'guide.step6_label': '6. Région / État (State)',
    'guide.step6_instr': 'Sélectionnez District of Columbia ou écrivez DC.',
    'guide.step7_label': '7. Téléphone service client USA',
    'guide.step7_instr': 'Numéro de contact de notre hub américain pour le livreur (FedEx, UPS, USPS, Amazon).',
    'guide.copy_field': 'Copier',
    'guide.copied_field': 'Copié',
    'guide.mock_title': 'Exemple de Remplissage sur un Site',
    'guide.mock_notice': 'Étape finale essentielle : Après avoir passé votre commande ou expédié votre colis, informez-nous immédiatement avec le numéro de suivi pour un traitement rapide et sécurisé.',
    'guide.btn_notify': 'Notifier un Colis Expédié',
    'guide.btn_whatsapp': 'Aide WhatsApp',

    // About Section
    'about.badge': 'À Propos de GSV Business Solutions',
    'about.title': 'Le pont logistique de confiance entre l\'Amérique et l\'Afrique centrale.',
    'about.desc': 'Fondée pour répondre aux besoins concrets de la diaspora et des entrepreneurs camerounais, GSV Business Solutions simplifie l\'expédition transatlantique. Fini les colis bloqués ou les formalités opaques : notre équipe prend en charge vos commandes dès leur arrivée à notre centre de Washington DC jusqu’à leur livraison sécurisée au Cameroun.',
    'about.v1_title': 'Livraison Sécurisée',
    'about.v1_desc': 'Vos colis entre de bonnes mains avec vérification à chaque scan.',
    'about.v2_title': 'Rapidité Garantie',
    'about.v2_desc': 'Rotations aériennes régulières chaque semaine sans temps mort.',
    'about.v3_title': 'Adresse US Permanente',
    'about.v3_desc': '3479 Holmead place NW, Washington DC 20010 accessible à tous.',
    'about.v4_title': 'Dédouanement Transparent',
    'about.v4_desc': 'Formalités douanières gérées professionnellement sans surprise.',
    'about.cta_use': 'Utiliser notre adresse américaine',
    'about.cta_call': 'Appeler Washington : +1 202 528-5958',
    'about.card_agency': 'Agence Cameroun · Douala & Yaoundé',
    'about.card_text': 'Réception soignée et remise en main propre à votre domicile ou dans nos agences relais.',
    'about.badge_title': 'Liaison Certifiée',
    'about.badge_desc': 'Washington DC · Douala · Yaoundé sans intermédiaire douteux.',

    // Counters
    'count.c1_val': '5 à 7',
    'count.c1_unit': 'Jours',
    'count.c1_label': 'Délai Fret Aérien Express',
    'count.c1_sub': 'Washington DC → Douala / Yaoundé',
    'count.c2_val': '+2 500',
    'count.c2_unit': 'Colis',
    'count.c2_label': 'Expéditions Réussies',
    'count.c2_sub': 'Livrés avec soin à nos clients',
    'count.c3_val': '100%',
    'count.c3_unit': 'Garanti',
    'count.c3_label': 'Dédouanement Inclus',
    'count.c3_sub': 'Aucune mauvaise surprise à l\'arrivée',
    'count.c4_val': '7j/7',
    'count.c4_unit': 'Support',
    'count.c4_label': 'Assistance Client WhatsApp',
    'count.c4_sub': 'Équipe basée à Washington & Douala',

    // Services
    'services.badge': 'Nos Solutions Logistiques',
    'services.title': 'Des services taillés pour vos expéditions USA → Cameroun',
    'services.desc': 'Que vous soyez un particulier souhaitant commander un smartphone ou une entreprise important des volumes réguliers, nous avons la formule idéale.',
    'services.btn_address': 'Voir l\'adresse à utiliser',
    'services.btn_quote': 'Devis pour ce service',

    // Calculator
    'calc.badge': 'Tarification Transparente',
    'calc.title': 'Simulateur de Coût d\'Envoi USA → Cameroun',
    'calc.desc': 'Estimez instantanément vos frais d\'expédition en dollars US ($) et en FCFA. Dédouanement et suivi inclus.',
    'calc.box_title': 'Paramètres de votre colis',
    'calc.step1': '1. Mode d\'expédition',
    'calc.mode_air': 'Fret Aérien Express',
    'calc.mode_air_time': '5 à 7 jours ouvrés · Départs chaque semaine',
    'calc.step2': '2. Nature des articles',
    'calc.type_general': 'Vêtements & Colis Standard',
    'calc.type_elec': 'High-Tech (Laptops, Phones)',
    'calc.type_cosm': 'Cosmétiques & Parfums',
    'calc.type_auto': 'Pièces mécaniques / Auto',
    'calc.step3_weight': '3. Poids estimatif',
    'calc.step4_city': '4. Ville de réception',
    'calc.city_dla': 'Douala (Agence principale)',
    'calc.city_yde': 'Yaoundé (Agence centrale)',
    'calc.city_other': 'Autre ville (Bafoussam, Kribi, Garoua...)',
    'calc.home_delivery': 'Livraison directe à domicile / bureau (+15 $)',
    'calc.res_kicker': 'Devis Instantané',
    'calc.res_title': 'Estimation Totale',
    'calc.res_note': 'Taux indicatif : 1 USD = 620 FCFA · Dédouanement standard inclus',
    'calc.sum_mode': 'Mode de transport :',
    'calc.sum_weight': 'Quantité / Poids :',
    'calc.sum_dest': 'Destination finale :',
    'calc.sum_hub': 'Hub d\'expédition :',
    'calc.g1': 'Prise en charge sécurisée dès réception à Washington DC',
    'calc.g2': 'Suivi de l\'envoi par WhatsApp & notification SMS',
    'calc.g3': 'Dédouanement géré par notre équipe à Douala / Yaoundé',
    'calc.btn_book': 'Confirmer ou Réserver ce Devis',
    'calc.book_note': 'Aucun paiement préalable requis en ligne. Règlement à la pesée ou à la livraison.',

    // Tracking
    'track.badge': 'Suivi sur WhatsApp',
    'track.title': 'Où est mon colis ?',
    'track.desc': 'Écrivez votre référence. L\'équipe GSV vous répond sur WhatsApp et vous dit où est votre colis.',
    'track.placeholder': 'Votre référence ou numéro de suivi',
    'track.btn_search': 'Demander',
    'track.samples': 'Exemples récents :',
    'track.not_found_title': 'Numéro de suivi introuvable',
    'track.not_found_desc': 'Si votre colis vient tout juste d’arriver à notre entrepôt américain de Washington DC, le scan initial peut prendre jusqu’à 4 heures.',
    'track.btn_wa_check': 'Vérifier sur WhatsApp (+1 202 528-5958)',
    'track.recipient': 'Destinataire :',
    'track.sender': 'Expéditeur :',
    'track.eta': 'Livraison estimée',
    'track.current_status': 'Statut actuel',

    // Why Choose Us
    'why.badge': 'Nos Engagements de Confiance',
    'why.title': 'Pourquoi choisir GSV Business Solutions ?',
    'why.desc': 'Expédier un colis des États-Unis vers l\'Afrique ne doit plus être une source d\'angoisse. Nous combinons rigueur américaine et proximité locale camerounaise pour une tranquillité totale.',
    'why.mission_title': 'Notre Mission',
    'why.mission_text': 'Vous offrir le meilleur service de livraison USA → Cameroun.',
    'why.btn_start': 'Commencer maintenant',
    'why.hub_tag': 'Centre Logistique Washington DC',
    'why.hub_sub': 'Pesée électronique certifiée, tri minutieux et conditionnement sous scellés sécurisés.',

    // Pricing
    'price.badge': 'Grille Tarifaire Claire',
    'price.title': 'Tarifs transparents sans frais cachés',
    'price.desc': 'Tous nos prix incluent la réception à notre entrepôt de Washington DC, le transport international et les formalités de dédouanement au Cameroun.',
    'price.b2b_note': 'Besoin d\'un tarif spécifique pour un envoi professionnel ou un gros volume aérien ?',
    'price.b2b_link': 'Contactez directement notre service commercial à Washington.',

    // Brands
    'brands.title': 'Achetez sur vos boutiques américaines préférées et faites-vous livrer au Cameroun',

    // Testimonials
    'test.badge': 'Retours d\'Expérience',
    'test.title': 'Ce que disent nos clients entre les USA et le Cameroun',
    'test.verified': 'Livraison vérifiée',

    // FAQ
    'faq.badge': 'Foire Aux Questions',
    'faq.title': 'Tout savoir sur nos expéditions USA → Cameroun',
    'faq.desc': 'Les réponses aux questions les plus fréquentes sur nos procédures, délais et tarifs.',

    // Contact
    'contact.badge': 'Contact & Devis Gratuit',
    'contact.title': 'Besoin d\'un renseignement ou d\'un devis sur-mesure ?',
    'contact.desc': 'Remplissez notre formulaire ou contactez directement notre équipe commerciale à Washington DC et à Douala. Nous répondons en moins de 2 heures.',
    'contact.hub_title': 'Entrepôt Principal (USA)',
    'contact.hub_hours': 'Réception continue des livraisons FedEx, UPS, USPS, Amazon, DHL du Lundi au Samedi.',
    'contact.phone_title': 'Téléphone & WhatsApp',
    'contact.email_title': 'Courrier Électronique',
    'contact.wa_card_title': 'Réponse instantanée par WhatsApp',
    'contact.wa_card_btn': 'Discuter',
    'contact.form_title': 'Demander un devis détaillé',
    'contact.form_sub': 'Recevez une proposition complète avec tarif exact, délai et instructions d\'enlèvement.',
    'contact.name': 'Nom complet *',
    'contact.phone': 'Téléphone / WhatsApp *',
    'contact.email': 'Email',
    'contact.service': 'Service souhaité *',
    'contact.dest': 'Ville d\'arrivée au Cameroun *',
    'contact.weight': 'Poids / Nombre de colis',
    'contact.msg': 'Détails de la demande (Liens d\'articles ou description)',
    'contact.btn_submit': 'Envoyer ma demande sur WhatsApp',
    'contact.success_title': 'Votre demande est prête',
    'contact.btn_wa_fast': 'Ouvrir WhatsApp',
    'contact.btn_new': 'Nouveau devis',

    // Modals
    'modal.notify.title': 'Notifier un Colis Expédié aux USA',
    'modal.notify.subtitle': 'Avertissez notre équipe à Washington DC pour un traitement immédiat',
    'modal.notify.banner': 'Vous avez passé votre commande sur Amazon, eBay ou un site US ? Remplissez ce formulaire dès que le site vous donne le numéro de tracking.',
    'modal.notify.name': 'Nom & Prénom du destinataire *',
    'modal.notify.phone': 'Téléphone WhatsApp (+237) *',
    'modal.notify.email': 'Email de contact',
    'modal.notify.city': 'Ville de destination au Cameroun *',
    'modal.notify.carrier': 'Transporteur américain *',
    'modal.notify.tracking': 'Numéro de suivi américain (Tracking) *',
    'modal.notify.desc': 'Description du contenu du colis *',
    'modal.notify.mode': 'Mode souhaité :',
    'modal.notify.btn_submit': 'Préparer le message pour GSV',
    'modal.notify.success_title': 'Votre annonce est prête',
    'modal.notify.ref_label': 'Votre référence interne GSV est :',
    'modal.notify.success_desc': 'Envoyez maintenant ce message à GSV sur WhatsApp : c\'est lui qui prévient l\'équipe de Washington. Gardez votre référence pour demander des nouvelles.',
    'modal.notify.btn_wa_share': 'Envoyer à GSV sur WhatsApp',
    'modal.notify.btn_close': 'Fermer',

    // Footer
    'footer.mission': 'Nous assurons la liaison entre les États-Unis et le Cameroun avec rapidité, sécurité et fiabilité. Les États-Unis à votre porte grâce à notre hub logistique basé à Washington DC.',
    'footer.hub_title': 'Hub Logistique USA',
    'footer.cmr_title': 'Contacts & Agences Cameroun',
    'footer.nav_title': 'Navigation',
    'footer.rights': 'Tous droits réservés.',
    'footer.top': 'Haut de page',
    'footer.wa': 'Assistance WhatsApp',
  },
  EN: {
    // Top Bar & Header
    'top.hub': 'USA Hub: 3479 Holmead place NW, Washington DC 20010',
    'top.whatsapp': 'Direct WhatsApp',
    'nav.guide': 'USA Address Guide',
    'nav.services': 'Services',
    'nav.calculator': 'Rate Calculator',
    'nav.tracking': 'Track Package',
    'nav.pricing': 'Rates & Plans',
    'nav.contact': 'Contact',
    'nav.notify': 'Notify a Package',
    'nav.quote': 'Instant Quote',
    'nav.menu': 'Menu & Details',

    // Hero
    'hero.badge': 'USA AT YOUR DOOR STEP · UNITED STATES AT YOUR DOORSTEP',
    'hero.title_pre': 'Fast & secure connection between the ',
    'hero.title_usa': 'United States',
    'hero.title_mid': ' and ',
    'hero.title_cmr': 'Cameroon',
    'hero.subtitle': 'We connect the United States of America to Cameroon with Speed, Security and Reliability. Express air cargo (5-7 days), free storage & consolidation, and assisted purchases from major US stores.',
    'hero.cta_guide': 'View USA Address Guide',
    'hero.cta_notify': 'Notify a Shipped Package',
    'hero.stat_air': '5 - 7 Days',
    'hero.stat_air_sub': 'Express air cargo',
    'hero.stat_hub': 'Washington DC',
    'hero.stat_hub_sub': 'US receiving hub',
    'hero.stat_secure': '100% Secure',
    'hero.stat_secure_sub': 'Customs clearance included',
    'hero.stat_assisted': 'Personal Shopper',
    'hero.stat_assisted_sub': 'Amazon, eBay, Apple',

    // Feature Cards
    'feat.air.title': 'Express Air Cargo',
    'feat.air.timing': '5 to 7 business days',
    'feat.air.desc': 'Regular direct connection between Washington DC and Douala & Yaounde airports. Ideal for urgent packages, laptops, smartphones, and documents.',
    'feat.air.f1': 'Weekly scheduled departures',
    'feat.air.f2': 'Complete customs clearance included',
    'feat.air.f3': 'Competitive rate per kilogram',
    'feat.air.link': 'Calculate air freight',

    'feat.consol.title': 'Storage & Consolidation',
    'feat.consol.timing': 'Up to 30 days free',
    'feat.consol.desc': 'Shop from multiple US stores at your own pace and we combine all your packages into a single carton at our Washington DC hub.',
    'feat.consol.f1': 'Free storage up to 30 days',
    'feat.consol.f2': 'Volumetric weight optimization',
    'feat.consol.f3': 'Inspection photos before shipping',
    'feat.consol.link': 'Use our US address',

    'feat.shop.title': 'Assisted Purchases USA',
    'feat.shop.timing': 'Online Personal Shopper',
    'feat.shop.desc': 'Shop on US online stores (Amazon, Apple, Walmart, eBay, Best Buy, Sephora) even without a US bank card or US billing address.',
    'feat.shop.f1': 'Payment in FCFA accepted locally',
    'feat.shop.f2': 'Product inspection & testing',
    'feat.shop.f3': 'Free multi-store consolidation',
    'feat.shop.link': 'Request assisted purchase',

    // Address Guide
    'guide.badge': 'Step-by-Step Shipping Guide',
    'guide.title': 'How to address your packages in the US for delivery to Cameroon',
    'guide.subtitle': 'Shop on Amazon, eBay, Walmart, Shein, Apple or receive packages from loved ones. Fill out the US shipping address exactly as shown below.',
    'guide.box_title': 'Customize your information to generate your ready-to-copy template',
    'guide.box_desc': 'Enter your name and Cameroonian WhatsApp number to automatically create the exact shipping label to paste into your order.',
    'guide.copy_all': 'Copy full address',
    'guide.copied_all': 'Full address copied!',
    'guide.lbl_name': 'Your Full Name (Recipient in Cameroon)',
    'guide.lbl_phone': 'Your Cameroon Phone (WhatsApp)',
    'guide.lbl_city': 'Destination City in Cameroon',
    'guide.step1_label': '1. Company Name (Required)',
    'guide.step1_instr': 'In the company/last name field, you must write our company name.',
    'guide.step2_label': '2. First Name (Final recipient)',
    'guide.step2_instr': 'Enter your full name or the name of the person picking up the parcel in Cameroon.',
    'guide.step3_label': '3. Street Address',
    'guide.step3_instr': 'Certified physical address of our logistics warehouse in Washington DC.',
    'guide.step4_label': '4. Apt / Suite / Unit (Crucial)',
    'guide.step4_instr': 'Your Cameroon phone number followed by your destination city code (e.g., DLA for Douala, YDE for Yaounde).',
    'guide.step5_label': '5. ZIP Code & City',
    'guide.step5_instr': 'City: Washington DC | ZIP Code: 20010',
    'guide.step6_label': '6. State / Region',
    'guide.step6_instr': 'Select District of Columbia or enter DC.',
    'guide.step7_label': '7. USA Customer Service Phone',
    'guide.step7_instr': 'Our US warehouse contact phone for the courier (FedEx, UPS, USPS, Amazon).',
    'guide.copy_field': 'Copy',
    'guide.copied_field': 'Copied',
    'guide.mock_title': 'Example Form on an E-Commerce Site',
    'guide.mock_notice': 'Essential Final Step: Once your order is placed or your parcel shipped, notify us immediately with the tracking number for fast and secure processing.',
    'guide.btn_notify': 'Notify Shipped Package',
    'guide.btn_whatsapp': 'WhatsApp Help',

    // About Section
    'about.badge': 'About GSV Business Solutions',
    'about.title': 'The trusted logistics bridge between America and Central Africa.',
    'about.desc': 'Founded to meet the everyday needs of the diaspora and Cameroonian entrepreneurs, GSV Business Solutions streamlines transatlantic freight. No more lost parcels or obscure customs barriers: our team handles your shipments from the moment they arrive at our Washington DC hub until safe handover in Cameroon.',
    'about.v1_title': 'Secure Delivery',
    'about.v1_desc': 'Your packages are in safe hands with scan checks at every milestone.',
    'about.v2_title': 'Guaranteed Speed',
    'about.v2_desc': 'Weekly scheduled flight departures with no unnecessary delays.',
    'about.v3_title': 'Permanent US Address',
    'about.v3_desc': '3479 Holmead place NW, Washington DC 20010 accessible to everyone.',
    'about.v4_title': 'Transparent Clearance',
    'about.v4_desc': 'Professional customs brokerage with zero unexpected arrival fees.',
    'about.cta_use': 'Use our US address',
    'about.cta_call': 'Call Washington: +1 202 528-5958',
    'about.card_agency': 'Cameroon Hub · Douala & Yaounde',
    'about.card_text': 'Careful parcel handling and hand-delivery to your home or at our local pickup branches.',
    'about.badge_title': 'Certified Route',
    'about.badge_desc': 'Washington DC · Douala · Yaounde with direct chain of custody.',

    // Counters
    'count.c1_val': '5 to 7',
    'count.c1_unit': 'Days',
    'count.c1_label': 'Express Air Freight Transit',
    'count.c1_sub': 'Washington DC → Douala / Yaounde',
    'count.c2_val': '+2,500',
    'count.c2_unit': 'Packages',
    'count.c2_label': 'Successful Deliveries',
    'count.c2_sub': 'Delivered with utmost care',
    'count.c3_val': '100%',
    'count.c3_unit': 'Guaranteed',
    'count.c3_label': 'Customs Clearance Included',
    'count.c3_sub': 'No unexpected fees upon arrival',
    'count.c4_val': '24/7',
    'count.c4_unit': 'Support',
    'count.c4_label': 'WhatsApp Customer Care',
    'count.c4_sub': 'Teams in Washington & Douala',

    // Services
    'services.badge': 'Our Logistics Solutions',
    'services.title': 'Tailored shipping solutions for USA → Cameroon',
    'services.desc': 'Whether you are an individual ordering the latest smartphone or a company importing regular cargo, we have the ideal package.',
    'services.btn_address': 'View address to use',
    'services.btn_quote': 'Quote for this service',

    // Calculator
    'calc.badge': 'Transparent Pricing',
    'calc.title': 'USA → Cameroon Shipping Cost Simulator',
    'calc.desc': 'Estimate your shipping fees instantly in US Dollars ($) and FCFA. Customs clearance and tracking included.',
    'calc.box_title': 'Your Parcel Parameters',
    'calc.step1': '1. Shipping Mode',
    'calc.mode_air': 'Express Air Cargo',
    'calc.mode_air_time': '5 to 7 business days · Weekly departures',
    'calc.step2': '2. Item Category',
    'calc.type_general': 'Apparel & Standard Parcels',
    'calc.type_elec': 'High-Tech (Laptops, Phones)',
    'calc.type_cosm': 'Cosmetics & Perfumes',
    'calc.type_auto': 'Auto Parts & Mechanical',
    'calc.step3_weight': '3. Estimated Weight',
    'calc.step4_city': '4. Receiving City in Cameroon',
    'calc.city_dla': 'Douala (Main Branch)',
    'calc.city_yde': 'Yaounde (Central Branch)',
    'calc.city_other': 'Other City (Bafoussam, Kribi, Garoua...)',
    'calc.home_delivery': 'Direct home / office delivery (+15 $)',
    'calc.res_kicker': 'Instant Estimate',
    'calc.res_title': 'Total Estimated Rate',
    'calc.res_note': 'Indicative exchange rate: 1 USD = 620 FCFA · Standard customs clearance included',
    'calc.sum_mode': 'Shipping mode:',
    'calc.sum_weight': 'Quantity / Weight:',
    'calc.sum_dest': 'Final destination:',
    'calc.sum_hub': 'Origin warehouse:',
    'calc.g1': 'Secure check-in upon arrival at Washington DC',
    'calc.g2': 'Shipment updates via WhatsApp & SMS',
    'calc.g3': 'Customs handling managed by our licensed brokers',
    'calc.btn_book': 'Confirm or Book this Quote',
    'calc.book_note': 'No upfront payment needed online. Settle at weighing or delivery.',

    // Tracking
    'track.badge': 'Tracking on WhatsApp',
    'track.title': 'Where is my parcel?',
    'track.desc': 'Enter your reference. The GSV team replies on WhatsApp and tells you where your parcel is.',
    'track.placeholder': 'Your reference or tracking number',
    'track.btn_search': 'Ask',
    'track.samples': 'Recent examples:',
    'track.not_found_title': 'Tracking number not found',
    'track.not_found_desc': 'If your parcel has just arrived at our Washington DC hub, initial check-in scan may take up to 4 hours.',
    'track.btn_wa_check': 'Check via WhatsApp (+1 202 528-5958)',
    'track.recipient': 'Recipient:',
    'track.sender': 'Sender:',
    'track.eta': 'Estimated Delivery',
    'track.current_status': 'Current Status',

    // Why Choose Us
    'why.badge': 'Our Quality Commitments',
    'why.title': 'Why Choose GSV Business Solutions?',
    'why.desc': 'Shipping a parcel from the United States to Africa should never be stressful. We combine American precision with local Cameroonian proximity for total peace of mind.',
    'why.mission_title': 'Our Mission',
    'why.mission_text': 'To deliver the finest USA → Cameroon shipping experience.',
    'why.btn_start': 'Get Started Now',
    'why.hub_tag': 'Washington DC Logistics Center',
    'why.hub_sub': 'Certified electronic weighing, meticulous sorting, and secure tamper-proof seals.',

    // Pricing
    'price.badge': 'Clear Pricing Structure',
    'price.title': 'Transparent rates with zero hidden fees',
    'price.desc': 'All our rates include check-in at our Washington DC hub, transatlantic shipping, and customs clearance in Cameroon.',
    'price.b2b_note': 'Need specialized commercial pricing for business shipments or high air-cargo volumes?',
    'price.b2b_link': 'Contact our commercial team in Washington directly.',

    // Brands
    'brands.title': 'Shop on your favorite American stores and get delivered in Cameroon',

    // Testimonials
    'test.badge': 'Client Reviews',
    'test.title': 'What our clients between the USA and Cameroon say',
    'test.verified': 'Verified Delivery',

    // FAQ
    'faq.badge': 'Frequently Asked Questions',
    'faq.title': 'Everything about our USA → Cameroon shipments',
    'faq.desc': 'Answers to the most common questions regarding procedures, turnaround times, and pricing.',

    // Contact
    'contact.badge': 'Contact & Free Quote',
    'contact.title': 'Need information or a custom shipping quote?',
    'contact.desc': 'Fill out our inquiry form or contact our customer team directly in Washington DC and Douala. We respond in under 2 hours.',
    'contact.hub_title': 'Main Warehouse (USA)',
    'contact.hub_hours': 'Continuous receiving for FedEx, UPS, USPS, Amazon, DHL Monday to Saturday.',
    'contact.phone_title': 'Phone & WhatsApp',
    'contact.email_title': 'Email Inquiries',
    'contact.wa_card_title': 'Instant reply on WhatsApp',
    'contact.wa_card_btn': 'Chat Now',
    'contact.form_title': 'Request a detailed quote',
    'contact.form_sub': 'Receive a comprehensive proposal with exact rates, transit times, and pickup instructions.',
    'contact.name': 'Full Name *',
    'contact.phone': 'Phone / WhatsApp *',
    'contact.email': 'Email',
    'contact.service': 'Requested Service *',
    'contact.dest': 'Destination City in Cameroon *',
    'contact.weight': 'Estimated Weight / Number of parcels',
    'contact.msg': 'Details (Item links or parcel contents)',
    'contact.btn_submit': 'Send my request on WhatsApp',
    'contact.success_title': 'Your request is ready',
    'contact.btn_wa_fast': 'Open WhatsApp',
    'contact.btn_new': 'New quote',

    // Modals
    'modal.notify.title': 'Notify a Package Shipped in the US',
    'modal.notify.subtitle': 'Alert our team in Washington DC for immediate check-in',
    'modal.notify.banner': 'Did you just place your order on Amazon, eBay, or a US site? Fill out this notice as soon as the retailer issues your US tracking number.',
    'modal.notify.name': 'Recipient Full Name *',
    'modal.notify.phone': 'WhatsApp Phone (+237) *',
    'modal.notify.email': 'Contact Email',
    'modal.notify.city': 'Destination City in Cameroon *',
    'modal.notify.carrier': 'US Shipping Carrier *',
    'modal.notify.tracking': 'US Tracking Number *',
    'modal.notify.desc': 'Package Contents Description *',
    'modal.notify.mode': 'Preferred shipping mode:',
    'modal.notify.btn_submit': 'Prepare the message for GSV',
    'modal.notify.success_title': 'Your notice is ready',
    'modal.notify.ref_label': 'Your GSV tracking reference is:',
    'modal.notify.success_desc': 'Now send this message to GSV on WhatsApp: it is what alerts the Washington team. Keep your reference to ask for news.',
    'modal.notify.btn_wa_share': 'Send to GSV on WhatsApp',
    'modal.notify.btn_close': 'Close',

    // Footer
    'footer.mission': 'We connect the United States of America to Cameroon with Speed, Security and Reliability. USA at your doorstep through our logistics hub in Washington DC.',
    'footer.hub_title': 'USA Logistics Hub',
    'footer.cmr_title': 'Cameroon Hubs & Contacts',
    'footer.nav_title': 'Quick Links',
    'footer.rights': 'All rights reserved.',
    'footer.top': 'Back to top',
    'footer.wa': 'WhatsApp Support',
  },
};

export const LanguageProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [lang, setLangState] = useState<Language>(() => {
    try {
      const saved = localStorage.getItem('gsv_language');
      if (saved === 'EN' || saved === 'FR') return saved;
    } catch {
      // ignore
    }
    return 'FR';
  });

  const setLang = (newLang: Language) => {
    setLangState(newLang);
    try {
      localStorage.setItem('gsv_language', newLang);
      document.documentElement.lang = newLang.toLowerCase();
    } catch {
      // ignore
    }
  };

  const t = (key: string): string => {
    const dict = translations[lang] || translations.FR;
    return dict[key] || translations.FR[key] || key;
  };

  return (
    <LanguageContext.Provider value={{ lang, setLang, t }}>
      {children}
    </LanguageContext.Provider>
  );
};

export const useLanguage = (): LanguageContextType => {
  const context = useContext(LanguageContext);
  if (!context) {
    throw new Error('useLanguage must be used within a LanguageProvider');
  }
  return context;
};
