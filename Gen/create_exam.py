from fpdf import FPDF

output_path = r"C:\Users\danie\Desktop\ProjetInno\Gen\Examen_AI.pdf"

pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=10)

# PAGE 1 - EXAM QUESTIONS
pdf.add_page()
pdf.set_font("Helvetica", "B", 18)
pdf.cell(0, 12, "EXAMEN DE CONTROLE DE CONNAISSANCE", new_x="LMARGIN", new_y="NEXT", align="C")

pdf.set_font("Helvetica", "", 12)
pdf.cell(0, 8, "Intelligence Artificielle Generative", new_x="LMARGIN", new_y="NEXT", align="C")
pdf.set_font("Helvetica", "", 10)
pdf.cell(0, 6, "Duree: 30 minutes | Total: 10 questions", new_x="LMARGIN", new_y="NEXT", align="C")
pdf.ln(4)

# Questions
questions = [
    ("Q1", "Qu'est-ce que l'Intelligence Artificielle Generative?", 
     ["a) Un systeme qui cree uniquement des images", 
      "b) Un type d'IA capable de generer du contenu nouveau (texte, images, musique)", 
      "c) Un algorithme qui reconnait des patterns", 
      "d) Un type de machine learning supervise uniquement"]),
    
    ("Q2", "Quel est l'algorithme cle derriere ChatGPT et GPT-4?",
     ["a) Random Forest",
      "b) K-Means Clustering",
      "c) Transformer avec attention (Attention Mechanism)",
      "d) Support Vector Machine"]),
    
    ("Q3", "Qu'est-ce qu'un 'prompt' en contexte d'IA Generative?",
     ["a) Une instruction donnee a un modele d'IA pour generer une reponse",
      "b) Un type de donnees brutes",
      "c) Une technique de cryptage",
      "d) Un format de fichier audio"]),
    
    ("Q4", "Quel est le principal defi de l'hallucination dans les modeles de langage?",
     ["a) Les modeles generent du contenu confiant mais faux",
      "b) Les modeles refusent de repondre",
      "c) Les modeles ralentissent",
      "d) Les modeles necessitent plus de memoire"]),
    
    ("Q5", "Qu'est-ce que le 'fine-tuning' dans les modeles d'IA?",
     ["a) Supprimer des couches du reseau de neurones",
      "b) Adapter un modele pre-entraine pour une tache specifique",
      "c) Augmenter la resolution des images",
      "d) Reduire le nombre de parametres"]),
    
    ("Q6", "Quel est l'avantage principal des modeles Transformers?",
     ["a) Ils sont plus petits en taille",
      "b) Ils peuvent traiter les donnees sequentiellement",
      "c) Ils peuvent traiter les donnees en parallele avec un mecanisme d'attention",
      "d) Ils ne necessitent pas de donnees d'entraInement"]),
    
    ("Q7", "Qu'est-ce que l'apprentissage par renforcement (RL)?",
     ["a) Un type d'apprentissage supervise",
      "b) Un agent apprend en interagissant avec un environnement et recoit des recompenses",
      "c) Un apprentissage sans etiquettes",
      "d) Une technique de compression de donnees"]),
    
    ("Q8", "Quel est le role du 'temperature' dans la generation de texte?",
     ["a) La vitesse de traitement",
      "b) Controle la creativite des reponses (haute = plus creatif, basse = plus coherent)",
      "c) La taille du modele",
      "d) La qualite de l'entraInement"]),
    
    ("Q9", "Qu'est-ce qu'un 'embedding'?",
     ["a) Une technique de compression video",
      "b) Une representation vectorielle de donnees dans un espace continu",
      "c) Un type de base de donnees",
      "d) Un protocole de communication"]),
    
    ("Q10", "Quels sont les principaux defis ethiques de l'IA Generative?",
     ["a) Seulement la performance computationnelle",
      "b) Le biais dans les donnees, la desinformation, les droits d'auteur, la vie privee",
      "c) Uniquement les couts energetiques",
      "d) Il n'y a pas de defis ethiques"]),
]

pdf.set_font("Helvetica", "", 9)
for label, question, options in questions:
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 6, f"{label}. {question}", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 9)
    for opt in options:
        pdf.cell(0, 4, opt, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

# PAGE 2 - CORRECTIONS
pdf.add_page()
pdf.set_font("Helvetica", "B", 16)
pdf.cell(0, 12, "CORRIGES - REPONSES ET EXPLICATIONS", new_x="LMARGIN", new_y="NEXT", align="C")
pdf.ln(4)

answers = [
    ("Q1", "Qu'est-ce que l'Intelligence Artificielle Generative?", "B",
     "L'IA Generative est capable de creer du contenu nouveau et original dans divers formats (texte, images, audio), contrairement aux systemes traditionnels qui analysent ou classent."),
    
    ("Q2", "Quel est l'algorithme cle derriere ChatGPT et GPT-4?", "C",
     "Les Transformers avec mecanisme d'attention sont l'architecture cle qui permet aux modeles modernes de traiter et generer du texte efficacement en parallele."),
    
    ("Q3", "Qu'est-ce qu'un 'prompt'?", "A",
     "Un prompt est l'instruction ou question donnee a un modele pour guider sa generation de reponse. C'est le moyen principal d'interagir avec les IA generatives."),
    
    ("Q4", "Quel est le principal defi de l'hallucination?", "A",
     "L'hallucination est l'une des limitations majeures ou le modele genere des informations confiantes mais factuellement incorrectes ou inventees."),
    
    ("Q5", "Qu'est-ce que le 'fine-tuning'?", "B",
     "Le fine-tuning permet d'adapter un modele pre-entraine (transfert learning) pour ameliorer ses performances sur des taches specifiques."),
    
    ("Q6", "Quel est l'avantage principal des Transformers?", "C",
     "Les Transformers revolutionnent l'IA en permettant le traitement parallele des donnees avec attention, contrairement aux RNNs sequentiels."),
    
    ("Q7", "Qu'est-ce que l'apprentissage par renforcement?", "B",
     "Le RL est fondamental pour entraIner des systemes autonomes a prendre de meilleures decisions par essai-erreur avec des signaux de recompense/penalite."),
    
    ("Q8", "Quel est le role du 'temperature'?", "B",
     "La temperature ajuste le compromis entre coherence (basse temperature) et diversite creative (haute temperature) dans la generation de texte."),
    
    ("Q9", "Qu'est-ce qu'un 'embedding'?", "B",
     "Les embeddings transforment les donnees discretes en representations continues dans un espace vectoriel, essentiels pour les modeles de deep learning."),
    
    ("Q10", "Quels sont les principaux defis ethiques?", "B",
     "Les defis ethiques incluent le biais algorithmique, la generation de fausses informations, les violations de copyright et les risques de confidentialite/vie privee."),
]

pdf.set_font("Helvetica", "", 8.5)
for label, question, answer, explanation in answers:
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.cell(0, 6, f"{label}. {question}", new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, f"Reponse: {answer}", new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_font("Helvetica", "", 8.5)
    # Use multi_cell for explanation text wrapping
    pdf.multi_cell(0, 4, f"Explication: {explanation}")
    pdf.ln(1)

pdf.output(output_path)
print(f"✓ Exam PDF created successfully: {output_path}")
