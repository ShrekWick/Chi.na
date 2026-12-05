#region Import

from Bio import Entrez, SeqIO
from Bio.SeqRecord import SeqRecord
import os

#endregion Import

#region Funktion

"""Suche nach tatC"""
def finde_tatC(record):

#& Sucht in der Feature-Liste nach tatC
 
    for feature in record.features:
        if feature.type not in ("gene", "CDS"):
            continue
        if "tatC" in feature.qualifiers.get("gene", []):
            return feature

#? Fallback über den Produktnamen (falls "gene" fehlt)

        if any("tatc" in p.lower() for p in feature.qualifiers.get("product", [])):
            return feature
    return None

#endregion Funktion

#region Basiseingaben

Entrez.email = "chingiz.najaf@stud.uni-hannover.de"
#! Email eingeben

BASIS = r"C:\Users\nchin\OneDrive\Desktop\Chi.na\Biopython"
#! Addresse von der Datei hier eingeben

EINGABE_DATEI = os.path.join(BASIS, "organismen.txt")
GBFF_ORDNER   = os.path.join(BASIS, "genbank_dateien")
FASTA_DATEI   = os.path.join(BASIS, "tatC_sequenzen.fasta")
#? "os.path." -> benutzt bei Eingabe der Addresse

os.makedirs(GBFF_ORDNER, exist_ok=True)   
#& Ordner anlegen (falls noch nicht da)

#endregion Basiseingaben

#region Einlesen

organisms = {}
with open(EINGABE_DATEI) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        name, _, gi = line.partition(":")
        organisms[name.strip()] = gi.strip()   

#? gi = ID; name = Bakterienname; _ = Leerzeichen

#endregion Einlesen

#region Speichern und bearbeiten
future_FASTA = []
have_tatC = []

for name, gi in organisms.items():

    #? Organismen ohne ID skippen
    if gi == "-" or not gi:
        print(f"{name}: keine ID -> uebersprungen")
        continue

    #? Daten holen und als .gbff speichern
    stream = Entrez.efetch(db="nucleotide", id=gi, rettype="gb", retmode="text")
    
    gbff_pfad = os.path.join(GBFF_ORDNER, name.replace(" ", "_") + ".gbff")
    with open(gbff_pfad, "w", encoding="utf-8") as out:
        out.write(stream.read())     
    stream.close()
    print(f"{name}: gespeichert -> {gbff_pfad}")

    #? In gespeicherten Datei nach tatC suchen und die entsprechende Sequenz speichern
    record = SeqIO.read(gbff_pfad, "genbank")
 
    feature = finde_tatC(record)
    if feature is None:
        print(f"{name}: kein tatC gefunden")
        continue

    tatC_seq = feature.extract(record.seq)
    future_FASTA.append(SeqRecord(tatC_seq, 
                                  id= name, 
                                  description=f"tatC" ))
    have_tatC.append(name)
    print(f"{name}: tatC gefunden")


#endregion Speichern und bearbeiten

#region Rückmeldung

SeqIO.write(future_FASTA, FASTA_DATEI, "fasta")
print("\nFertig. Mit tatC:", ", ".join(have_tatC))
print("FASTA gespeichert unter:", FASTA_DATEI)

#endregion Rückmeldung