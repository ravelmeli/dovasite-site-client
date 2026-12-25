"""Versions provisoires publiables : les lignes à compléter sont retirées ou remplacées tant que infos.json est vide."""
import json,sys,re,pages as g
B='Carrefour Printemps, Marché B, Bafoussam'
X=[('{RAISON}, siège : {SIEGE}, RCCM : {RCCM}, NIU : {NIU}.','{RAISON}, '+B+'.'),('{RAISON}, siège : {SIEGE}. Pour','{RAISON}, '+B+'. Pour'),('Durée de validité du prix annoncé : {VALIDITE}','Nous vous précisons aussi jusqu\'à quand ce prix est valable.'),
('Garantie commerciale du matériel : {GARANTIE}\nCette garantie',"Si un matériel bénéficie d'une garantie commerciale, nous vous en indiquons la durée avant l'achat. Cette garantie"),('Zones livrées : {ZONES}\nPour une autre ville, demandez-nous sur','La livraison dépend de votre localisation. Indiquez-nous votre ville sur'),('nous vous dirons si une expédition est possible','nous vous dirons si une livraison est possible'),
('{FRAIS}\nIls dépendent notamment','Les frais vous sont confirmés sur WhatsApp. Ils dépendent notamment'),('Délai habituel : {DELAI}\nLe délai précis','Le délai dépend du produit et de votre localisation. Il'),('{PAIEMENT}','Nous vous indiquons les moyens de paiement acceptés sur WhatsApp, avant la confirmation de votre commande.'),('Acompte ou paiement complet à la commande : {ACOMPTE}\n','Nous vous précisons si un acompte est demandé. ')]
def lire():
    r=[];u=set()
    for s,(t,v,x) in g.P.items():
        for a,b in X:
            if a in x:x=x.replace(a,b);u.add(a)
        x='\n'.join(l for l in x.split('\n') if not (l.startswith('- ') and any('{'+k+'}' in l and not g.I[k] for k in g.I)))
        h=g.rend(x);assert 'pl-manque' not in h and '{' not in re.sub('<!--.*?-->','',h),(s,re.findall('.{40}pl-manque.{60}',h));r.append({'slug':s,'titre':t,'vers':v,'html':h})
    assert len(u)==len(X),[a for a,_ in X if a not in u];return r
if __name__=='__main__':json.dump(lire(),open(sys.argv[1]+'/prov.json','w'),ensure_ascii=False)
