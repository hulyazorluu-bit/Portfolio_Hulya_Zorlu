# AI Meeting Notes

## Premier essai dans Chrome

Ouvrir Analyse.html par double-clic. La réunion Écho est fictive. Pour essayer votre propre texte, coller une transcription française, une phrase par ligne, puis cliquer sur Analyser. Préférer « Prénom : Je vais… ». Un fichier audio exige la version Python ci-dessous.

Tester la différence entre « Lou : On doit relancer le prestataire » et « Lou : Je vais relancer le prestataire ». Le premier cas laisse le responsable vide. Comparer les sources, corriger la synthèse séparément, vérifier les dates et confirmer la relecture. Le résumé ne se réécrit pas après une correction de ligne. Pour le PDF, choisir Enregistrer au format PDF dans le dialogue d’impression. Le CSV propose des tickets à importer manuellement dans Jira. Mapper Summary, Issue Type et Description selon la configuration du projet et contrôler les doublons. Aucun ticket n’est envoyé automatiquement. Une nouvelle analyse remplace les corrections.

## Comment ça marche

Le prototype local utilise 49 exemples synthétiques dans train.py (voir corpus pour le détail). Scikit-learn donne un poids aux mots avec TF-IDF puis ajuste une régression logistique multiclasse. Les poids sont embarqués dans le HTML. JavaScript classe les interventions et des règles repèrent les engagements, noms et dates. Le résumé est extractif. On peut inspecter une ligne en ouvrant sa source. Un texte sans mot connu ou ambigu peut nécessiter un classement manuel. Les phrases complexes, dates relatives et négations sont des limites. Le modèle ne comprend pas toute la conversation.

## Version audio optionnelle

Dans le dossier Meeting, avec Python 3.12 et un accès internet, utiliser le Terminal sur Mac.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python test_app.py
read -s "OPENAI_API_KEY?Clé OpenAI : "
export OPENAI_API_KEY
python app.py
```

La commande read est prévue pour zsh. La clé reste dans le terminal. Arrêter avec Ctrl+C puis exécuter unset OPENAI_API_KEY. Ne jamais mettre une clé dans le code ou le dépôt. Utiliser uniquement des données fictives ou autorisées. Le traitement envoie l’audio et le texte à OpenAI après confirmation, peut être facturé et exige un accès aux modèles. Vérifier la transcription et ajouter les noms avant l’analyse. Whisper ne distingue pas ici les intervenants. Les fichiers temporaires et exports peuvent subsister sur l’ordinateur.

Whisper-1 transcrit. Le modèle de langage gpt-4.1-mini extrait un résumé et des éléments structurés par un schéma Pydantic. Les citations absentes de la transcription sont laissées vides et bloquent l’export. La présence d'un nom dans la citation ne suffit pas à prouver son attribution. La personne qui relit reste responsable du contrôle. Le modèle de langage et le classifieur local constituent deux parcours distincts.

## Reproduire et évaluer

python train.py reconstruit Analyse.html à partir de template.html. python test_app.py teste le consentement, les exports et une réponse API simulée. Aucun appel audio ou LLM réel n’a été validé. Pour mesurer la qualité, réserver de nouvelles réunions annotées indépendamment. Compter les actions attendues, retrouvées et inventées. Calculer précision et rappel, puis vérifier séparément responsables et dates. Aucun gain de temps réel n’a été mesuré.

## Présentation du projet

« En réunion, on entend souvent “on doit relancer le prestataire”. Qui s’en charge ? J’ai voulu distinguer une tâche à attribuer d’un engagement explicite. J’ai cadré un prototype avec l’aide de l’IA, avec un extrait source pour chaque action et une validation avant export. » À adapter après vos essais en distinguant vos choix, le code produit avec assistance et les tests que vous avez réellement effectués.