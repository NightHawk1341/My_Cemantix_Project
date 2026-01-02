import torch
import random


def read_vectors(filename):
    vocabulary = []
    vectors = []
    with open(filename, encoding="utf8") as f:
        N, dim = f.readline().split()
        N = int(N)
        dim = int(dim)
        for line in f:
            word, *vector = line.strip().split()
            assert(len(vector) == dim)
            vocabulary.append(word)
            vectors.append([float(f) for f in vector])
    return vocabulary, torch.tensor(vectors, dtype=torch.float)

def cosine(u, v):
        norm_u = 0
        norm_v = 0
        for i in range (len(u)):
            norm_u += (u[i]**2)
        for i in range (len(v)):
            norm_v += (v[i]**2)
        norm_u = norm_u**0.5
        norm_v = norm_v**0.5
        dot_norm = 0
        for i in range (len(u)):
            dot_norm += u[i]*v[i]
        return dot_norm/(norm_u*norm_v)

 # This function computes the cosine similarity between two vectors u and v

def most_similar(vocabulary, embeddings, vec, k=10):
# calcul de similarité entre le vector donnée et les embeddings
    # vec.unsqueeze(0) transforme vec de taille (d,) en (1,d)
    # pour la compatibilité avec embeddings de taille (|V|, d)
    # dim=1 indique que la similarité est calculée par ligne
    similarities = torch.cosine_similarity(vec.unsqueeze(0), embeddings, dim=1)
    
    cosine_similarites = []
    for i in range(len(vocabulary)):
            cosine_similarites.append((vocabulary[i], similarities[i].item()))

    # tri descendant de cosine_similarites
    sorted_similarities = sorted(cosine_similarites, key=lambda x: x[1], reverse=True)

    # séléction de k mots les plus proches
    return sorted_similarities[:k]

def solve_analogy(vocabulary, word2i, embeddings, w1, w2, w3, k=10):
# On calcule le vecteur cible à partir de w1, w2, w3
    vec_target = embeddings[word2i[w1]] - embeddings[word2i[w2]] + embeddings[word2i[w3]]
# On trouve les mots les plus similaires au vecteur cible
    anal_similar = most_similar(vocabulary, embeddings, vec_target, k)
    
# On retire w1, w2, w3 des résultats
    excluded = {w1, w2, w3}
    result = []
    for word, score in anal_similar:
        if word not in excluded:
            result.append((word, score))
        if len(result) == k:
            break
            
    return result

def test_cosine():
    print("Testing cosine similarity function")
    for i in range(10):
        u = torch.rand(100)
        v = torch.rand(100)
        cos = cosine(u, v)
        torch_cos = torch.cosine_similarity(u, v, dim=0)
        print(f"cos(u,v) = {cos}  (expected: {torch_cos}),  {torch.isclose(cos,torch_cos)}")
    print()

    """
    Notre vérsion de Jeu Cemantix
    Le joueur doit deviner un mot secret en proposant des mots.
    Il peut demander des indices.
    """
def cemantix(word2i, vocabulary, embeddings):

    # On évite les mots trop courts, les tokens spéciaux, et on privilégie les mots fréquents.
    candidats = []
    for word in vocabulary:
        # Règles pour les mots candidats :
        # Le mot ne doit pas être trop court ou trop long.
        # Le mot ne doit pas comprendre les tokens spéciaux (ex. < ou contient des chiffres).
        
        # Le mot doit comprendre uniquement des lettres (ou - / ' pour les mots composés)
        if (5 <= len(word) <= 10 and
            word[0].islower() and
            not word.startswith('<') and
            all(c.isalpha() or c in "'-" for c in word)):
            candidats.append(word)

    # S'il n’y a pas de bons candidats, on prend tout
    if not candidats:
        candidats = vocabulary[:]

    secret_word = random.choice(candidats)
    secret_vec = embeddings[word2i[secret_word]]

    print("Bienvenue dans le jeu Cemantix !")
    print("Trouvez le mot secret !")
    print("Tapez un mot ou « !indice » pour obtenir un indice.")

    essais = 0
    indice_level = 10   # premier indice = 10e mot le plus proche

    while True:
        proposition = input("→ ").strip()
        essais += 1

        # Gestion des indices
        if proposition == "!indice":
            if indice_level < 1:
                print("Plus d’indices disponibles !\n")
            else:
                top = most_similar(vocabulary, embeddings, secret_vec, k=indice_level)
                indice_word = top[indice_level-1][0]
                print(f"Indice : un mot proche est « {indice_word} » "
                      f"(n°{indice_level} parmi les plus similaires)\n")
                indice_level -= 1
            continue

        #Si l'utilisateur propose un mot inexistant
        if proposition not in word2i:
            print(f"« {proposition} » n’est pas dans le vocabulaire.\n")
            continue

        # Affichage du résultat si le mot est trouvé
        if proposition == secret_word:
            print(f"FÉLICITATIONS ! Le mot était « {secret_word} »")
            print(f"Vous l’avez trouvé en {essais} essai{'s' if essais > 1 else ''} !\n")
            break

        # Calcul de la similarité entre le mot proposé et le mot secret
        prop_vec = embeddings[word2i[proposition]]
        similarite = torch.cosine_similarity(secret_vec.unsqueeze(0),
                                             prop_vec.unsqueeze(0), dim=1).item()

        # On récupère le classement complet (ou au moins jusqu’au mot proposé)
        tous = most_similar(vocabulary, embeddings, secret_vec, k=len(vocabulary))
        rang = next(i + 1 for i, (w, _) in enumerate(tous) if w == proposition)

        print(f"{similarite:.4f}, il s’agit du {rang}e mot le plus similaire au mot caché\n")

if __name__ == "__main__":

    filename="/Users/nikitaduzenko/Downloads/TP_Syntax/vecs50.txt" # TODO: à modifier pour donner le chemin vers le fichier vec50 (+)
    vocabulary, embeddings = read_vectors(filename)
    word2i = {word : i for i, word in enumerate(vocabulary)}

    k = 20

    # décommenter pour tester la fonction cosine
    test_cosine()
    cemantix(word2i, vocabulary, embeddings)
    while True:
        query = input("Entrez une reqûete (1 ou 3 mots): ")
        
        query = query.split()
        if len(query) == 1:
            word = query[0]
            if word not in word2i:
                print(f"Mot inconnu: {word} ...")
                continue
            m = most_similar(vocabulary, embeddings, embeddings[word2i[word]], k=k)
            print()
            print(f"Most similar words to '{word}'")
            for w, s in m:
                print("\t", w, s)
            print()

        elif len(query) == 3:
            unknown = False
            for w in query:
                if w not in word2i:
                    print(f"{w}: mot inconnu")
                    unknown = True
            if unknown:
                continue
            w1, w2, w3 = query
            m = solve_analogy(vocabulary, word2i, embeddings, w1, w2, w3, k=k)
            print()
            print(f"{w1} - {w2} + {w3} =")
            for w, s in m:
                print("\t", w, s)
            print()
        else:
            print("")
