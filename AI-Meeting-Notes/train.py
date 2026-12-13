from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import json
from pathlib import Path
corpus=[
"on valide la date|décision prise de lancer le produit|nous avons décidé le report|le plan est validé|on retient la solution|la direction confirme le choix|nous approuvons cette proposition|il est décidé de reporter|on a retenu cette option|nous validons le budget|nous confirmons la livraison",
"je vais envoyer le dossier demain|je prépare les maquettes|je m'occupe de tester la page|je dois vérifier les chiffres|Sarah doit relancer le client|Paul va corriger ce problème|à faire avant vendredi|action à réaliser|je prends en charge la migration|nous devons appeler le prestataire|je vous envoie le devis|je ferai la recette lundi|on doit préparer le rapport",
"le risque de retard augmente|la livraison est bloquée|un problème empêche le paiement|il manque les accès|le fournisseur est en retard|le serveur est indisponible|la date risque de glisser|nous sommes bloqués|point bloquant sur les tests|le budget est dépassé|incident en production|on attend toujours une confirmation|un bug bloque le déploiement",
"bonjour merci tout le monde|à demain|comment allez vous|bonne journée|on commence la réunion|merci pour le point|tout va bien|la semaine dernière nous avons fait un point|c'est intéressant|oui d'accord|le dossier est prêt|merci de votre présence"]
X=[];y=[]
for n,group in enumerate(corpus):
 for text in group.split('|'): X.append(text);y.append(n)
v=TfidfVectorizer(strip_accents='unicode');m=LogisticRegression(C=8).fit(v.fit_transform(X),y)
data=dict(words=v.get_feature_names_out().tolist(),idf=v.idf_.tolist(),weights=m.coef_.tolist(),bias=m.intercept_.tolist())
Path('Analyse.html').write_text(Path('template.html').read_text().replace('MODEL_DATA',json.dumps(data)))
