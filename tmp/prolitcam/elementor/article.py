"""Remet accents et apostrophes dans l'article 8001. Le contrôle garantit qu'aucun autre mot ne change."""
import re,unicodedata
MOTS='''élevage élevages éleveur éleveurs ménages activité intéressante grâce démonstration réussir adaptée adaptés étape conseillé rusticité recherchées développent qualité santé vivacité propreté état préparer ventilé humidité saleté conçu être aéré protégé prédateurs idéalement surélevés matériaux placés également prévoir séparé mâles équilibrée résiste régulière régulier composée concentrés compléments améliorer amélioré éviter système ingrédients âge maîtriser portées année résultats périodes après surveillés près vérifier mère protéger touché hygiène négligée fréquentes souillée prévention stratégie régulièrement immédiatement diarrhées réagir vétérinaire gérer réussi données quantités distribuées décès éventuels méthode organisé limité coûts contrôler sérieuse démarrer découvrez débutants appétit'''.split()
nu=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
M={nu(m):m for m in MOTS}
def mot(m):
    w=m[0];x=M.get(w.lower());return w if not x else (x[0].upper()+x[1:] if w[0].isupper() else x)
def corrige(t):
    parts=re.split(r'(<[^>]+>)',t)
    for i,p in enumerate(parts):
        if p.startswith('<'):continue
        p=re.sub(r"\b([LlDdNnCcSsJj]|[Qq]u) (?=[aeiouyhéêâ])",r"\1'",p)
        p=re.sub(r"[A-Za-zÀ-ÿ]+",mot,p)
        p=re.sub(r"(?<!\bil )(?<!\bIl )\ba\b","à",p)
        parts[i]=p
    o=''.join(parts);assert nu(o).replace("'",' ')==nu(t).replace("'",' ');return o
