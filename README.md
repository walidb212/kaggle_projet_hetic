# Analyse des ventes Olist (e-commerce brésilien)

Mini projet du module Python pour l'analyse de données.

## Questions étudiées

1. Comment le chiffre d'affaires et le nombre de commandes évoluent-ils mois par mois ? Y a-t-il un pic au Black Friday ?
2. Quelles catégories de produits rapportent le plus de chiffre d'affaires ?
3. Un retard de livraison fait-il baisser la note de l'avis client ?
4. Quels États ont les délais de livraison les plus longs ?
5. Les frais de port pèsent-ils plus lourd sur certaines catégories ?

## Les données

- Source : [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) sur Kaggle
- Licence : CC BY-NC-SA 4.0
- Environ 100 000 commandes passées entre 2016 et 2018, réparties dans 9 fichiers CSV liés par des identifiants (commandes, produits, clients, vendeurs, paiements, avis)

Les fichiers font plus de 50 Mo au total, ils ne sont donc pas dans Git. Pour les récupérer :

```
python src/download_data.py
```

## Installation

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/download_data.py
```

## Ordre d'exécution

1. `notebooks/01_exploration.ipynb` : premier contact avec les données
2. `notebooks/02_nettoyage.ipynb` : nettoyage et jointures, crée `data/processed/commandes_propres.csv` et `articles_propres.csv`
3. `notebooks/03_analyse.ipynb` : réponses aux questions, les graphiques sont enregistrés dans `figures/`

## Résultats

1. **CA par mois** : le CA passe de 112 000 R$ en janvier 2017 à environ 950 000 R$ par mois en 2018. Le pic est en novembre 2017 avec le Black Friday : le 24 novembre fait 150 000 R$, 6 fois un jour normal.
2. **Catégories** : health_beauty, watches_gifts et bed_bath_table font le plus de CA. Les 10 premières catégories font 62 % du CA.
3. **Retard et note** : à l'heure la note moyenne est 4,29/5, en retard elle tombe à 2,57. 46 % des commandes en retard ont 1 étoile.
4. **Délais par État** : 7 jours (médiane) à São Paulo, 24-25 jours dans les États du nord (RR, AM, AP).
5. **Frais de port** : ils font 21 % du prix payé en moyenne, mais 36 % pour electronics et 5 % pour computers. Le port pèse plus sur les produits pas chers.

![CA par mois](figures/01_ca_par_mois.png)

![Note selon le retard](figures/04_note_selon_retard.png)

![Délai par État](figures/05_delai_par_etat.png)

## Limites

- Seules les commandes livrées sont étudiées, les annulations ne le sont pas.
- La note dépend sûrement d'autres choses que le retard (produit, vendeur) : on voit un lien, pas une cause.
- Certains États ont très peu de commandes, leur délai médian est moins fiable.
- Les données s'arrêtent en août 2018.
