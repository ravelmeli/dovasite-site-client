# Inventaire du dossier Site client

Relevé local du 21 décembre 2026. Les chemins sont relatifs à la racine de Site client. La présence ne prouve ni signature ni approbation. Les anciennes variantes sont conservées ; lire la pièce que l’utilisateur désigne.

## Livrables PDF

| Fichier | Pages |
|---|---:|
| `output/pdf/Beone_House_Proposition_commerciale_Dovasite.pdf` | 8 |
| `output/pdf/Beone_House_Proposition_resume_une_page_Dovasite.pdf` | 1 |
| `output/pdf/Beone_House_Questionnaire_creation_site_Dovasite.pdf` | 6 |
| `output/pdf/BIM_ART_CONSTRUCTION_Proforma_Dovasite.pdf` | 5 |
| `output/pdf/BTP_Devis_site_internet_reseaux_sociaux_Dovasite.pdf` | 8 |
| `output/pdf/CAMEIX_Proposition_commerciale_Dovasite.pdf` | 7 |
| `output/pdf/CAMEIX_Proposition_resume_une_page_Dovasite.pdf` | 1 |
| `output/pdf/CAMEIX_Questionnaire_rendez_vous_Dovasite.pdf` | 3 |
| `output/pdf/Contrat_cadre_sous_traitance_IMAGE_HOUSE_RAVKEN_LLC_Dovasite.pdf` | 8 |
| `output/pdf/Contrat_prestations_RAVKEN_LLC_Dovasite.pdf` | 8 |
| `output/pdf/Dovasite_Catalogue_complet_prestations.pdf` | 19 |
| `output/pdf/Dovasite_Catalogue_prestations.pdf` | 8 |
| `output/pdf/Dovasite_Catalogue_prestations_detaille.pdf` | 26 |
| `output/pdf/Dovasite_Guide_rendez_vous_Yves_Kake.pdf` | 9 |
| `output/pdf/Dovasite_Media_Buying_Solutions_et_Tarifs.pdf` | 2 |
| `output/pdf/Dovasite_Motion_design_Tarifs_et_FAQ.pdf` | 9 |
| `output/pdf/Dovasite_Prestations_version_courte.pdf` | 2 |
| `output/pdf/Eco_Forage_Solaire_Devis_Dovasite.pdf` | 4 |
| `output/pdf/Ets_Inox_Concept_Proforma_Dovasite.pdf` | 3 |
| `output/pdf/ETS_LA_GRACE_Devis_site_vitrine_Dovasite.pdf` | 4 |
| `output/pdf/GSV_Business_Solutions_Devis_site_reseaux_sociaux_Dovasite.pdf` | 8 |
| `output/pdf/GSV_Business_Solutions_Presentation_projet_Dovasite.pdf` | 13 |
| `output/pdf/GSV_Business_Solutions_Proposition_reseaux_sociaux_Dovasite.pdf` | 10 |
| `output/pdf/GSV_Business_Solutions_Questionnaire_site_Dovasite.pdf` | 11 |
| `output/pdf/Guigui_Love_Devis_site_reseaux_sociaux_Dovasite.pdf` | 9 |
| `output/pdf/Guigui_Love_Presentation_projet_Dovasite.pdf` | 14 |
| `output/pdf/Guigui_Love_Proposition_reseaux_sociaux_Dovasite.pdf` | 9 |
| `output/pdf/Guigui_Love_Questionnaire_site_Dovasite.pdf` | 13 |
| `output/pdf/Hotel_Proposition_reseaux_sociaux_Dovasite.pdf` | 9 |
| `output/pdf/LOG_BTP_Presentation_RAVKEN_LLC_Dovasite.pdf` | 11 |
| `output/pdf/LOG_BTP_Presentation_site_Dovasite.pdf` | 11 |
| `output/pdf/LOG_BTP_Presentation_site_RAVKEN_LLC.pdf` | 9 |
| `output/pdf/LOG_BTP_Presentation_site_RAVKEN_LLC_V2.pdf` | 11 |
| `output/pdf/LOG_BTP_Proposition_reseaux_sociaux_Dovasite.pdf` | 8 |
| `output/pdf/LOG_BTP_Questionnaire_cadrage_RAVKEN_LLC_Dovasite.pdf` | 14 |
| `output/pdf/MMC_Questionnaire_site_reservation_ecommerce_Dovasite.pdf` | 13 |
| `output/pdf/Modele_contrat_prestations_numeriques_RAVKEN_LLC_Dovasite.pdf` | 19 |
| `output/pdf/Modele_contrat_simplifie_RAVKEN_LLC_Dovasite.pdf` | 8 |
| `output/pdf/Modeles_fiches_operationnelles_collaboration_RAVKEN_LLC.pdf` | 2 |
| `output/pdf/Projet_contrat_prospecteur_independant_RAVKEN_LLC.pdf` | 28 |
| `output/pdf/Pythagore_BTP_Opportunites_site_internet_Dovasite.pdf` | 7 |
| `output/pdf/RAVKEN_LLC_Clause_manquements_apres_vente.pdf` | 2 |
| `output/pdf/SIMA_SARL_Devis_videos_site_une_page_Dovasite.pdf` | 1 |
| `output/pdf/SIMA_SARL_Proposition_projet_et_questions_Dovasite.pdf` | 10 |

## Autres références

- `modele-audit.pdf` : modèle visuel d’audit et de prospection.
- `maquette-cro.pdf` et `maquette-cro.zip` : ressources de maquette ; consulter à la demande.
- `Pack_Prospection_2026.xlsx` : classeur de prospection ; onglets : 🏠 DASHBOARD, 📊 VUE DENSEMBLE, 📋 FICHES COMPLÈTES, 💡 UPSELLS MASTER, 🏆 SCORE & RANKING, INFOS. Les lignes de contacts ne sont pas copiées dans la compétence.
- `LLC/` : pièces de constitution et documents fiscaux ; leurs données ne sont pas copiées dans la compétence.

## Générateurs existants

Scripts sous `tmp/pdfs/`. Lire le script avant de le lancer : plusieurs variantes historiques écrivent au même emplacement. Les scripts peuvent dépendre d’autres sources, du logo local `dovasite_logo_reference.png` et de la police Arial. Le PDF existant et le dernier accord client priment sur un ancien générateur.

- `tmp/pdfs/adapt_guigui.py`
- `tmp/pdfs/adapt_hotel.py`
- `tmp/pdfs/build_beone_proposal.py`
- `tmp/pdfs/build_beone_questionnaire.py`
- `tmp/pdfs/build_beone_summary.py`
- `tmp/pdfs/build_bim_proforma.py`
- `tmp/pdfs/build_btp_quote.py`
- `tmp/pdfs/build_btp_quote_monthly.py`
- `tmp/pdfs/build_cameix_documents.py`
- `tmp/pdfs/build_cameix_summary.py`
- `tmp/pdfs/build_clause_manquements.py`
- `tmp/pdfs/build_client_contract.py`
- `tmp/pdfs/build_client_contract_simple.py`
- `tmp/pdfs/build_client_contract_v2.py`
- `tmp/pdfs/build_collaboration_forms.py`
- `tmp/pdfs/build_collaboration_without_forms.py`
- `tmp/pdfs/build_contract.py`
- `tmp/pdfs/build_contract_all_services.py`
- `tmp/pdfs/build_contract_before_v4.py`
- `tmp/pdfs/build_contract_before_v5.py`
- `tmp/pdfs/build_contract_before_v6.py`
- `tmp/pdfs/build_contract_before_v7.py`
- `tmp/pdfs/build_contract_cadre.py`
- `tmp/pdfs/build_contract_cadre_collaboration.py`
- `tmp/pdfs/build_contract_cadre_generated.py`
- `tmp/pdfs/build_contract_refined.py`
- `tmp/pdfs/build_contract_revised_2026.py`
- `tmp/pdfs/build_contract_separate.py`
- `tmp/pdfs/build_eco_forage_quote.py`
- `tmp/pdfs/build_gsv.py`
- `tmp/pdfs/build_gsv_questionnaire.py`
- `tmp/pdfs/build_gsv_quote.py`
- `tmp/pdfs/build_gsv_quote_generated.py`
- `tmp/pdfs/build_gsv_quote_monthly.py`
- `tmp/pdfs/build_gsv_social.py`
- `tmp/pdfs/build_gsv_updated.py`
- `tmp/pdfs/build_guigui_proposal.py`
- `tmp/pdfs/build_guigui_questionnaire.py`
- `tmp/pdfs/build_guigui_quote.py`
- `tmp/pdfs/build_guigui_quote_generated.py`
- `tmp/pdfs/build_guigui_web.py`
- `tmp/pdfs/build_hotel_proposal.py`
- `tmp/pdfs/build_image_house.py`
- `tmp/pdfs/build_inox_proforma.py`
- `tmp/pdfs/build_la_grace_quote.py`
- `tmp/pdfs/build_log_btp.py`
- `tmp/pdfs/build_log_btp_dovasite.py`
- `tmp/pdfs/build_log_btp_final.py`
- `tmp/pdfs/build_log_btp_v2.py`
- `tmp/pdfs/build_meeting_kake.py`
- `tmp/pdfs/build_mmc_questionnaire.py`
- `tmp/pdfs/build_motion_offer.py`
- `tmp/pdfs/build_motion_offer_updated.py`
- `tmp/pdfs/build_pythagore.py`
- `tmp/pdfs/build_pythagore_seo.py`
- `tmp/pdfs/build_questionnaire.py`
- `tmp/pdfs/build_services.py`
- `tmp/pdfs/build_services_complete.py`
- `tmp/pdfs/build_services_complete_generated.py`
- `tmp/pdfs/build_services_detailed.py`
- `tmp/pdfs/build_services_restyled.py`
- `tmp/pdfs/build_services_short.py`
- `tmp/pdfs/build_sima_onepage_quote.py`
- `tmp/pdfs/build_sima_proposal.py`
- `tmp/pdfs/build_social_proposal.py`
- `tmp/pdfs/finalize_collaboration_cadre.py`
- `tmp/pdfs/refine_contract_final.py`
- `tmp/pdfs/restyle_services.py`
- `tmp/pdfs/separate_collaboration_forms.py`
- `tmp/pdfs/update_btp_monthly_packs.py`
- `tmp/pdfs/update_client_contract_v2.py`
- `tmp/pdfs/update_collaboration_2026.py`
- `tmp/pdfs/update_contract_all_services.py`
- `tmp/pdfs/update_gsv.py`
- `tmp/pdfs/update_gsv_monthly_packs.py`
- `tmp/pdfs/update_motion_offer.py`
- `tmp/pdfs/update_pythagore_seo.py`
