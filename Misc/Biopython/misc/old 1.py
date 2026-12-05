import Bio
from Bio import Entrez
import re

#region Take the names out of the document and create a list

doc = open(r"C:\Users\nchin\OneDrive\Desktop\Chi.na\Biopython\organismen.txt")
#! add the address of the txt. document with the organism names in "" after the "r"
long_name = doc.read().strip()

separate_names = long_name.split(", ")

#endregion



#region Setting up the data from NCBI

down_seq = {}
original_document = {}
Entrez.email = "chingiz.najaf@stud.uni-hannover.de"
#! your email in ""

count = 0
for type_download in separate_names:
    raw = Entrez.esearch(db="nucleotide",\
            term = f"{type_download}[Organism] AND (tatC[Gene Name] OR tatC[Product]) AND (complete genome[Title] OR whole genome[Title]) NOT plasmid",\
            retmax="5")
    data = Entrez.read(raw)

    #only save the first result from the webpage
    id = data["IdList"][0]
    stream = Entrez.efetch(db="nucleotide", id=id, rettype="gb")
    full_text = stream.read()
    print(full_text)
    if count:
        break
    count +=1 
    #saves the full FASTA document in case we decide that the bacteria does have tatC
    original_document[type_download] = full_text

    # ^ #only take the sequence from FASTA (deletes the first line)
    # ^ sequence_list = full_text.split("\n")[1:]
    # ^ sequence = "".join(sequence_list)
    # ^ down_seq[type_download] = sequence





#endregion



#region Gather the names of the organisms with tatC

#? tatC = ""

#! define tatC (the . signify any character in RegEx, use it for unknown base)

#? have_tatC = ""
#? future_FASTA = []
#? #all the names of organisms with tatC are saved in single string divided by ", "
#? count = 0

#looks for tatC in the complete sequence

#? for type_search in separate_names:
#?     if re.search(tatC, down_seq[type_search]):
#?         if not count: 
#?             have_tatC += f"{type_search}"
#?         elif count:
#?             have_tatC += f", {type_search}"
#?         count += 1
#?         future_FASTA.append(type_search)

#saves the names of the organisms with tatC




#endregion



#region Export the list of names as a FASTA document


#? our_FASTA_doc = open(r"")
#! add the address of the FASTA document where you will store the genomes in "" after the "r"
#? for type_tatC in future_FASTA:
#?     our_FASTA_doc.write(original_document[type_tatC] + "\n" + "\n")

#? our_FASTA_doc.close()

#endregion