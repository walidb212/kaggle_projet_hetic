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
3. `notebooks/03_analyse.ipynb` : à venir

## Résultats

À venir.

## Limites

À venir.
