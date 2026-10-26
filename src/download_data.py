# Télécharge les données Olist depuis Kaggle et les met dans data/raw/
import io
import urllib.request
import zipfile

url = "https://www.kaggle.com/api/v1/datasets/download/olistbr/brazilian-ecommerce"

print("Téléchargement...")
reponse = urllib.request.urlopen(url)
archive = zipfile.ZipFile(io.BytesIO(reponse.read()))
archive.extractall("data/raw")

for fichier in archive.namelist():
    print(fichier)
print("Fichiers extraits dans data/raw")
