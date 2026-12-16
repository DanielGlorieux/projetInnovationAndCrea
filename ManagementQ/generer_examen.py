#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Générateur d'examen - Management de la Qualité et Lean Management
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import datetime

def create_exam():
    """Crée le PDF de l'examen avec correction"""
    
    filename = "Examen_Management_Qualite_Lean.pdf"
    doc = SimpleDocTemplate(filename, pagesize=A4,
                            rightMargin=2*cm, leftMargin=2*cm,
                            topMargin=2*cm, bottomMargin=2*cm)
    
    # Conteneur pour les éléments
    elements = []
    
    # Styles
    styles = getSampleStyleSheet()
    
    # Style personnalisé pour le titre
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#1a5490'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    question_style = ParagraphStyle(
        'Question',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=8,
        spaceBefore=8,
        fontName='Helvetica-Bold'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=6,
        alignment=TA_JUSTIFY
    )
    
    # En-tête de l'examen
    elements.append(Paragraph("EXAMEN - MANAGEMENT DE LA QUALITÉ ET LEAN MANAGEMENT", title_style))
    elements.append(Paragraph("Institut 2IE - S8 IA & Informatique", normal_style))
    elements.append(Paragraph(f"Date : {datetime.datetime.now().strftime('%d/%m/%Y')}", normal_style))
    elements.append(Paragraph("Durée : 3 heures", normal_style))
    elements.append(Paragraph("Documents non autorisés - Calculatrice autorisée", normal_style))
    elements.append(Spacer(1, 0.5*cm))
    
    # Instructions
    consignes = """<b>CONSIGNES :</b><br/>
    • Répondez à toutes les questions de manière structurée et précise<br/>
    • Pour les QCM, entourez la ou les bonnes réponses<br/>
    • Pour les exercices, détaillez vos démarches et justifiez vos choix<br/>
    • La qualité de la rédaction et la clarté des réponses seront prises en compte<br/>
    • Barème total : 100 points
    """
    elements.append(Paragraph(consignes, normal_style))
    elements.append(Spacer(1, 0.5*cm))
    
    # PARTIE 1 : QCM
    elements.append(Paragraph("PARTIE 1 : QUESTIONS À CHOIX MULTIPLES (30 points)", subtitle_style))
    elements.append(Paragraph("Certaines questions peuvent avoir plusieurs bonnes réponses.", normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # QCM 1
    elements.append(Paragraph("<b>Question 1 (3 points)</b> - Selon le cours, la qualité dans le contexte moderne englobe :", question_style))
    elements.append(Paragraph("a) Uniquement l'absence d'erreurs dans le produit final", normal_style))
    elements.append(Paragraph("b) La fiabilité, la performance, la sécurité et l'expérience utilisateur", normal_style))
    elements.append(Paragraph("c) Seulement la conformité aux spécifications techniques", normal_style))
    elements.append(Paragraph("d) La capacité à satisfaire durablement les besoins du client", normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # QCM 2
    elements.append(Paragraph("<b>Question 2 (3 points)</b> - L'ISO (Organisation internationale de normalisation) :", question_style))
    elements.append(Paragraph("a) Fabrique des produits conformes aux normes de qualité", normal_style))
    elements.append(Paragraph("b) Définit des référentiels communs pour la qualité, la sécurité et l'environnement", normal_style))
    elements.append(Paragraph("c) Est un organisme de certification obligatoire pour toutes les entreprises", normal_style))
    elements.append(Paragraph("d) Permet aux entreprises du monde entier de travailler avec des méthodes comparables", normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # QCM 3
    elements.append(Paragraph("<b>Question 3 (3 points)</b> - Parmi les sept principes de la norme ISO 9001, on retrouve :", question_style))
    elements.append(Paragraph("a) L'orientation client comme principe fondamental", normal_style))
    elements.append(Paragraph("b) La maximisation des profits à court terme", normal_style))
    elements.append(Paragraph("c) L'approche processus et l'amélioration continue", normal_style))
    elements.append(Paragraph("d) La réduction systématique des effectifs", normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # QCM 4
    elements.append(Paragraph("<b>Question 4 (4 points)</b> - Les 8 gaspillages (MUDAS) du Lean Management incluent :", question_style))
    elements.append(Paragraph("a) La surproduction et les stocks excessifs", normal_style))
    elements.append(Paragraph("b) Les déplacements inutiles et les temps d'attente", normal_style))
    elements.append(Paragraph("c) Les compétences sous-utilisées et les défauts", normal_style))
    elements.append(Paragraph("d) Toutes les réponses ci-dessus", normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # QCM 5
    elements.append(Paragraph("<b>Question 5 (4 points)</b> - La Value Stream Mapping (VSM) permet de :", question_style))
    elements.append(Paragraph("a) Calculer uniquement le temps de production d'un produit", normal_style))
    elements.append(Paragraph("b) Visualiser l'ensemble du flux de valeur et identifier les gaspillages", normal_style))
    elements.append(Paragraph("c) Mesurer uniquement la satisfaction client", normal_style))
    elements.append(Paragraph("d) Distinguer les activités à valeur ajoutée de celles sans valeur ajoutée", normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # QCM 6
    elements.append(Paragraph("<b>Question 6 (3 points)</b> - Le Takt Time représente :", question_style))
    elements.append(Paragraph("a) Le temps total de production d'un lot complet", normal_style))
    elements.append(Paragraph("b) Le rythme de production imposé par la demande du client", normal_style))
    elements.append(Paragraph("c) Le temps de cycle moyen d'une machine", normal_style))
    elements.append(Paragraph("d) Le délai entre la commande et la livraison finale", normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # QCM 7
    elements.append(Paragraph("<b>Question 7 (4 points)</b> - Le principe du Jidoka (autonomation) consiste à :", question_style))
    elements.append(Paragraph("a) Automatiser complètement tous les processus de production", normal_style))
    elements.append(Paragraph("b) Arrêter immédiatement le processus lorsqu'un problème est détecté", normal_style))
    elements.append(Paragraph("c) Continuer la production même en cas d'anomalie pour respecter les délais", normal_style))
    elements.append(Paragraph("d) Intégrer la qualité dans le processus en identifiant et corrigeant les causes à la source", normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # QCM 8
    elements.append(Paragraph("<b>Question 8 (3 points)</b> - Le Just-In-Time (JIT) vise à :", question_style))
    elements.append(Paragraph("a) Produire en grande quantité pour réduire les coûts unitaires", normal_style))
    elements.append(Paragraph("b) Produire uniquement ce qui est nécessaire, quand c'est nécessaire", normal_style))
    elements.append(Paragraph("c) Augmenter les stocks de sécurité pour éviter les ruptures", normal_style))
    elements.append(Paragraph("d) Rendre les problèmes plus visibles en travaillant avec peu de stock", normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # QCM 9
    elements.append(Paragraph("<b>Question 9 (3 points)</b> - L'évolution du concept de qualité s'est faite :", question_style))
    elements.append(Paragraph("a) De la qualité par contrôle vers la qualité par prévention", normal_style))
    elements.append(Paragraph("b) Uniquement par l'ajout de contrôleurs qualité", normal_style))
    elements.append(Paragraph("c) Vers une responsabilisation de toute l'organisation", normal_style))
    elements.append(Paragraph("d) En réduisant le nombre de tests effectués", normal_style))
    elements.append(Spacer(1, 0.5*cm))
    
    # PARTIE 2 : QUESTIONS OUVERTES
    elements.append(PageBreak())
    elements.append(Paragraph("PARTIE 2 : QUESTIONS OUVERTES (25 points)", subtitle_style))
    elements.append(Spacer(1, 0.3*cm))
    
    elements.append(Paragraph("<b>Question 10 (8 points)</b> - Expliquez comment les principes du Lean Management peuvent s'appliquer concrètement à un projet de développement d'une application mobile basée sur l'intelligence artificielle. Donnez au moins 3 exemples précis de gaspillages possibles et comment les éliminer.", question_style))
    elements.append(Spacer(1, 2*cm))
    
    elements.append(Paragraph("<b>Question 11 (9 points)</b> - Décrivez le concept de Heijunka et expliquez son importance dans la gestion d'une équipe de développement logiciel. Quels sont les risques d'une charge de travail non équilibrée ?", question_style))
    elements.append(Spacer(1, 2*cm))
    
    elements.append(Paragraph("<b>Question 12 (8 points)</b> - Comparez et mettez en relation le management de la qualité et le Lean Management. En quoi ces deux approches sont-elles complémentaires dans le contexte des projets numériques ?", question_style))
    elements.append(Spacer(1, 2*cm))
    
    # PARTIE 3 : EXERCICES PRATIQUES
    elements.append(PageBreak())
    elements.append(Paragraph("PARTIE 3 : EXERCICES PRATIQUES (45 points)", subtitle_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # EXERCICE 1 : PARETO
    elements.append(Paragraph("<b>EXERCICE 1 : DIAGRAMME DE PARETO (15 points)</b>", question_style))
    elements.append(Spacer(1, 0.2*cm))
    
    contexte_pareto = """<b>Contexte :</b> Une startup développe une plateforme SaaS de gestion de projets. 
    L'équipe support a recensé les types de bugs remontés par les utilisateurs durant le dernier mois :"""
    elements.append(Paragraph(contexte_pareto, normal_style))
    elements.append(Spacer(1, 0.2*cm))
    
    # Tableau des données
    data_pareto = [
        ['Type de bug', 'Nombre d\'occurrences'],
        ['Erreurs de synchronisation', '45'],
        ['Problèmes d\'affichage mobile', '32'],
        ['Lenteurs lors du chargement', '28'],
        ['Bugs de notification', '18'],
        ['Erreurs d\'exportation de données', '12'],
        ['Problèmes de connexion', '8'],
        ['Autres bugs mineurs', '7']
    ]
    
    table_pareto = Table(data_pareto, colWidths=[10*cm, 5*cm])
    table_pareto.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    elements.append(table_pareto)
    elements.append(Spacer(1, 0.4*cm))
    
    questions_pareto = """<b>Travail demandé :</b><br/>
    a) Calculez le pourcentage que représente chaque type de bug (3 points)<br/>
    b) Calculez les pourcentages cumulés (3 points)<br/>
    c) Tracez le diagramme de Pareto (barres + courbe cumulative) (5 points)<br/>
    d) Identifiez les bugs prioritaires selon la loi des 80/20 et justifiez les actions correctives à mettre en place (4 points)
    """
    elements.append(Paragraph(questions_pareto, normal_style))
    elements.append(Spacer(1, 0.5*cm))
    
    # EXERCICE 2 : ISHIKAWA
    elements.append(PageBreak())
    elements.append(Paragraph("<b>EXERCICE 2 : DIAGRAMME D'ISHIKAWA (15 points)</b>", question_style))
    elements.append(Spacer(1, 0.2*cm))
    
    contexte_ishikawa = """<b>Contexte :</b> Une entreprise de e-commerce constate que le taux de conversion de son site web 
    a chuté de 30% en un mois. Les clients ajoutent des produits au panier mais n'achètent pas. 
    La direction souhaite comprendre les causes de ce problème."""
    elements.append(Paragraph(contexte_ishikawa, normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    questions_ishikawa = """<b>Travail demandé :</b><br/>
    a) Construisez un diagramme d'Ishikawa (5M : Main d'œuvre, Matériel, Méthode, Milieu, Matière première) 
    pour analyser les causes possibles de la baisse du taux de conversion (10 points)<br/>
    <i>Vous devez identifier au moins 2 à 3 causes par catégorie en lien avec le contexte digital</i><br/><br/>
    b) Proposez 3 actions correctives prioritaires en les justifiant (5 points)
    """
    elements.append(Paragraph(questions_ishikawa, normal_style))
    elements.append(Spacer(1, 0.5*cm))
    
    # EXERCICE 3 : AMDEC
    elements.append(PageBreak())
    elements.append(Paragraph("<b>EXERCICE 3 : ANALYSE AMDEC (15 points)</b>", question_style))
    elements.append(Spacer(1, 0.2*cm))
    
    contexte_amdec = """<b>Contexte :</b> Votre équipe développe un système de reconnaissance faciale par IA 
    pour contrôler l'accès à un bâtiment sécurisé. Vous devez réaliser une analyse AMDEC (Analyse des Modes 
    de Défaillance, de leurs Effets et de leur Criticité) pour anticiper les risques."""
    elements.append(Paragraph(contexte_amdec, normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    rappel_amdec = """<b>Rappel :</b> Criticité (C) = Gravité (G) × Fréquence (F) × Détection (D)<br/>
    Échelle de 1 à 5 pour chaque critère (1 = faible, 5 = élevé)"""
    elements.append(Paragraph(rappel_amdec, normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    questions_amdec = """<b>Travail demandé :</b><br/>
    a) Identifiez 4 modes de défaillance possibles du système (exemples : erreur de reconnaissance, 
    faille de sécurité, panne matérielle, etc.) (4 points)<br/><br/>
    b) Pour chaque défaillance, complétez le tableau AMDEC ci-dessous en évaluant G, F, D et en calculant C (8 points)<br/><br/>
    c) Classez les défaillances par ordre de criticité et proposez des actions préventives pour les 2 risques les plus critiques (3 points)
    """
    elements.append(Paragraph(questions_amdec, normal_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # Tableau AMDEC vide
    data_amdec = [
        ['Mode de\ndéfaillance', 'Effet', 'Cause', 'G\n(1-5)', 'F\n(1-5)', 'D\n(1-5)', 'C\n(G×F×D)'],
        ['', '', '', '', '', '', ''],
        ['', '', '', '', '', '', ''],
        ['', '', '', '', '', '', ''],
        ['', '', '', '', '', '', '']
    ]
    
    table_amdec = Table(data_amdec, colWidths=[3*cm, 3*cm, 3*cm, 1.2*cm, 1.2*cm, 1.2*cm, 1.5*cm])
    table_amdec.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey])
    ]))
    
    elements.append(table_amdec)
    elements.append(Spacer(1, 0.5*cm))
    
    # FIN DE L'EXAMEN
    elements.append(Spacer(1, 1*cm))
    elements.append(Paragraph("<b>--- FIN DE L'EXAMEN ---</b>", ParagraphStyle('Center', parent=normal_style, alignment=TA_CENTER)))
    elements.append(Paragraph("Vérifiez que vous avez répondu à toutes les questions", ParagraphStyle('Center', parent=normal_style, alignment=TA_CENTER)))
    
    # CORRECTION
    elements.append(PageBreak())
    elements.append(Paragraph("CORRECTION DE L'EXAMEN", title_style))
    elements.append(Spacer(1, 0.5*cm))
    
    # CORRECTION PARTIE 1 : QCM
    elements.append(Paragraph("PARTIE 1 : QCM - CORRECTION (30 points)", subtitle_style))
    elements.append(Spacer(1, 0.3*cm))
    
    corrections_qcm = [
        ("Question 1 (3 pts)", "Réponses : <b>b) et d)</b><br/>La qualité englobe bien la fiabilité, performance, sécurité et expérience utilisateur (b), et correspond à la capacité à satisfaire durablement les besoins du client (d). Ce n'est pas uniquement l'absence d'erreurs."),
        
        ("Question 2 (3 pts)", "Réponses : <b>b) et d)</b><br/>L'ISO définit des référentiels communs (b) et permet aux entreprises de travailler avec des méthodes comparables (d). L'ISO ne fabrique pas de produits (a) et n'est pas une certification obligatoire (c)."),
        
        ("Question 3 (3 pts)", "Réponses : <b>a) et c)</b><br/>Parmi les 7 principes ISO 9001 : orientation client (a) et approche processus avec amélioration continue (c) sont fondamentaux. La maximisation des profits (b) et réduction d'effectifs (d) ne sont pas des principes ISO 9001."),
        
        ("Question 4 (4 pts)", "Réponse : <b>d) Toutes les réponses ci-dessus</b><br/>Les 8 MUDAS incluent effectivement : surproduction, stocks, transport, attentes, sur-traitement, mouvements, défauts et compétences sous-utilisées."),
        
        ("Question 5 (4 pts)", "Réponses : <b>b) et d)</b><br/>La VSM permet de visualiser le flux de valeur complet et identifier les gaspillages (b), et de distinguer activités à VA de celles sans VA (d). Ce n'est pas uniquement un calcul de temps (a) ou de satisfaction (c)."),
        
        ("Question 6 (3 pts)", "Réponse : <b>b) Le rythme de production imposé par la demande du client</b><br/>Takt Time = Temps disponible / Demande client. C'est le rythme auquel il faut produire pour satisfaire la demande."),
        
        ("Question 7 (4 pts)", "Réponses : <b>b) et d)</b><br/>Le Jidoka arrête le processus en cas de problème (b) et intègre la qualité à la source (d). Ce n'est ni une automatisation complète (a) ni une continuation malgré les erreurs (c)."),
        
        ("Question 8 (3 pts)", "Réponses : <b>b) et d)</b><br/>JIT = produire ce qui est nécessaire, quand c'est nécessaire (b), et rend les problèmes visibles en travaillant avec peu de stock (d). C'est l'opposé de la production de masse (a) et des stocks élevés (c)."),
        
        ("Question 9 (3 pts)", "Réponses : <b>a) et c)</b><br/>L'évolution s'est faite du contrôle vers la prévention (a), avec une responsabilisation de toute l'organisation (c). Ce n'est ni l'ajout de contrôleurs (b) ni la réduction de tests (d).")
    ]
    
    for q, rep in corrections_qcm:
        elements.append(Paragraph(f"<b>{q}</b>", question_style))
        elements.append(Paragraph(rep, normal_style))
        elements.append(Spacer(1, 0.3*cm))
    
    # CORRECTION PARTIE 2
    elements.append(PageBreak())
    elements.append(Paragraph("PARTIE 2 : QUESTIONS OUVERTES - CORRECTION (25 points)", subtitle_style))
    elements.append(Spacer(1, 0.3*cm))
    
    elements.append(Paragraph("<b>Question 10 (8 points)</b> - Lean Management et projet IA mobile", question_style))
    correction_q10 = """<b>Éléments de réponse attendus :</b><br/><br/>
    <b>Exemples de gaspillages dans un projet d'app mobile IA :</b><br/>
    1. <b>Surproduction :</b> Développer des fonctionnalités non demandées par les utilisateurs (ex: options complexes peu utilisées)
       → <i>Solution :</i> Approche MVP, développement itératif basé sur feedback utilisateurs<br/><br/>
    
    2. <b>Attentes :</b> Temps d'attente pour validation, revue de code, ou retours des tests
       → <i>Solution :</i> CI/CD, automatisation des tests, daily stand-ups<br/><br/>
    
    3. <b>Sur-traitement :</b> Documentation excessive, réunions trop longues, sur-ingénierie du code
       → <i>Solution :</i> Documentation "just enough", réunions time-boxées, YAGNI principle<br/><br/>
    
    4. <b>Défauts :</b> Bugs dans le modèle IA, erreurs de prédiction, crashs applicatifs
       → <i>Solution :</i> Tests automatisés, monitoring en production, validation croisée des modèles<br/><br/>
    
    5. <b>Compétences sous-utilisées :</b> Développeurs juniors non formés sur l'IA, experts IA sur tâches basiques
       → <i>Solution :</i> Formation continue, attribution des tâches selon compétences<br/><br/>
    
    <b>Barème :</b> 2 pts par gaspillage bien identifié avec solution pertinente (minimum 3 attendus)
    """
    elements.append(Paragraph(correction_q10, normal_style))
    elements.append(Spacer(1, 0.4*cm))
    
    elements.append(Paragraph("<b>Question 11 (9 points)</b> - Heijunka et équipe de développement", question_style))
    correction_q11 = """<b>Éléments de réponse attendus :</b><br/><br/>
    <b>Concept de Heijunka :</b><br/>
    Le Heijunka vise à lisser et équilibrer la charge de travail dans le temps pour éviter les pics d'activité 
    suivis de périodes creuses. Il s'agit de répartir de manière homogène les tâches sur une période donnée.<br/><br/>
    
    <b>Application au développement logiciel :</b><br/>
    • Planification progressive avec des sprints de charge équilibrée<br/>
    • Éviter les rushes de fin de sprint suivis de périodes de sous-charge<br/>
    • Priorisation continue du backlog pour maintenir un flux stable<br/>
    • Cadence soutenable de livraison<br/><br/>
    
    <b>Risques d'une charge non équilibrée :</b><br/>
    1. <b>Qualité dégradée :</b> En période de surcharge, risque accru d'erreurs, dette technique<br/>
    2. <b>Stress et burnout :</b> Équipes épuisées, turnover élevé, démotivation<br/>
    3. <b>Délais non tenus :</b> Retards répétés, promesses non tenues envers les clients<br/>
    4. <b>Gaspillages :</b> Rework, bugs en production, perte de temps en corrections<br/>
    5. <b>Inefficacité :</b> Période creuse = ressources sous-utilisées, coûts fixes maintenus<br/><br/>
    
    <b>Barème :</b> Définition Heijunka (3 pts) + Application (3 pts) + Risques (3 pts)
    """
    elements.append(Paragraph(correction_q11, normal_style))
    elements.append(Spacer(1, 0.4*cm))
    
    elements.append(PageBreak())
    elements.append(Paragraph("<b>Question 12 (8 points)</b> - Complémentarité Qualité et Lean", question_style))
    correction_q12 = """<b>Éléments de réponse attendus :</b><br/><br/>
    <b>Management de la Qualité :</b><br/>
    • Focus sur la maîtrise des processus et la réduction des erreurs<br/>
    • Approche structurée et normative (ISO 9001)<br/>
    • Garantir la conformité, la fiabilité et la sécurité<br/>
    • Documentation, traçabilité, audit<br/><br/>
    
    <b>Lean Management :</b><br/>
    • Focus sur l'élimination des gaspillages et la fluidité<br/>
    • Approche d'amélioration continue (Kaizen)<br/>
    • Création de valeur pour le client<br/>
    • Rapidité, efficacité, flexibilité<br/><br/>
    
    <b>Complémentarité dans les projets numériques :</b><br/>
    1. <b>Objectif commun :</b> Performance durable et satisfaction client<br/>
    2. <b>Qualité :</b> "Faire les choses bien" → fiabilité, sécurité<br/>
       <b>Lean :</b> "Faire bien les bonnes choses" → pertinence, efficacité<br/>
    3. <b>Qualité :</b> Prévenir les défauts (Jidoka, tests, normes)<br/>
       <b>Lean :</b> Éliminer le superflu (VSM, JIT, MUDAS)<br/>
    4. <b>Qualité :</b> Structure et rigueur des processus<br/>
       <b>Lean :</b> Fluidité et amélioration continue<br/><br/>
    
    <b>En projet numérique/IA :</b><br/>
    • Qualité = Code fiable, modèles validés, sécurité des données, conformité RGPD<br/>
    • Lean = Livraison rapide, itérations courtes, feedback continu, élimination features inutiles<br/>
    • Les deux ensemble = Solutions technologiques efficaces, utiles et durables<br/><br/>
    
    <b>Barème :</b> Définition de chaque approche (2+2 pts) + Complémentarité argumentée (4 pts)
    """
    elements.append(Paragraph(correction_q12, normal_style))
    elements.append(Spacer(1, 0.5*cm))
    
    # CORRECTION PARTIE 3
    elements.append(PageBreak())
    elements.append(Paragraph("PARTIE 3 : EXERCICES PRATIQUES - CORRECTION (45 points)", subtitle_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # CORRECTION PARETO
    elements.append(Paragraph("<b>EXERCICE 1 : DIAGRAMME DE PARETO - CORRECTION (15 points)</b>", question_style))
    elements.append(Spacer(1, 0.2*cm))
    
    # Tableau corrigé
    data_pareto_corr = [
        ['Type de bug', 'Occurrences', '%', '% cumulé'],
        ['Erreurs de synchronisation', '45', '30%', '30%'],
        ['Problèmes affichage mobile', '32', '21,3%', '51,3%'],
        ['Lenteurs chargement', '28', '18,7%', '70%'],
        ['Bugs de notification', '18', '12%', '82%'],
        ['Erreurs exportation données', '12', '8%', '90%'],
        ['Problèmes de connexion', '8', '5,3%', '95,3%'],
        ['Autres bugs mineurs', '7', '4,7%', '100%'],
        ['<b>TOTAL</b>', '<b>150</b>', '<b>100%</b>', '']
    ]
    
    table_pareto_corr = Table(data_pareto_corr, colWidths=[7*cm, 3*cm, 2.5*cm, 2.5*cm])
    table_pareto_corr.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -2), colors.beige),
        ('BACKGROUND', (0, -1), (-1, -1), colors.lightgrey),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    elements.append(table_pareto_corr)
    elements.append(Spacer(1, 0.3*cm))
    
    correction_pareto = """<b>Calculs :</b><br/>
    Total = 150 bugs<br/>
    Pourcentages : (Occurrences / 150) × 100<br/>
    Ex: Erreurs sync = (45/150) × 100 = 30%<br/><br/>
    
    <b>Analyse selon loi 80/20 :</b><br/>
    Les <b>3 premiers types de bugs</b> (synchronisation, affichage mobile, lenteurs) représentent 
    <b>70% des problèmes</b> avec seulement 105 occurrences sur 150.<br/><br/>
    
    Les <b>4 premiers types</b> atteignent <b>82%</b> des bugs → application du principe de Pareto.<br/><br/>
    
    <b>Actions correctives prioritaires :</b><br/>
    1. <b>Erreurs synchronisation (30%) :</b> Revoir l'architecture de sync, implémenter retry logic, 
    améliorer gestion conflits, tests de charge<br/>
    2. <b>Affichage mobile (21,3%) :</b> Tests responsive systématiques, revue UI/UX mobile, 
    compatibilité multi-devices<br/>
    3. <b>Lenteurs (18,7%) :</b> Optimisation performance, lazy loading, cache, profiling du code, 
    CDN pour assets<br/><br/>
    
    En traitant ces 3 catégories prioritaires, on résout 70% des bugs signalés.<br/><br/>
    
    <b>Barème :</b> Calculs corrects (6 pts) + Diagramme (5 pts) + Analyse et actions (4 pts)
    """
    elements.append(Paragraph(correction_pareto, normal_style))
    elements.append(Spacer(1, 0.5*cm))
    
    # CORRECTION ISHIKAWA
    elements.append(PageBreak())
    elements.append(Paragraph("<b>EXERCICE 2 : ISHIKAWA - CORRECTION (15 points)</b>", question_style))
    elements.append(Spacer(1, 0.2*cm))
    
    correction_ishikawa = """<b>Problème :</b> Baisse de 30% du taux de conversion (clients n'achètent pas)<br/><br/>
    
    <b>Diagramme d'Ishikawa - Analyse 5M :</b><br/><br/>
    
    <b>1. MAIN D'ŒUVRE (Personnel) :</b><br/>
    • Service client peu réactif, temps de réponse long aux questions<br/>
    • Équipe support insuffisamment formée sur les nouveaux produits<br/>
    • Manque de vendeurs disponibles pour chat en ligne<br/><br/>
    
    <b>2. MATÉRIEL (Technologie) :</b><br/>
    • Site web lent, temps de chargement élevé<br/>
    • Bugs sur le tunnel de paiement (plantages, erreurs)<br/>
    • Interface mobile non optimisée, difficultés de navigation<br/>
    • Incompatibilité avec certains navigateurs ou appareils<br/><br/>
    
    <b>3. MÉTHODE (Processus) :</b><br/>
    • Processus de checkout trop long (trop d'étapes)<br/>
    • Obligation de créer un compte avant achat<br/>
    • Manque de moyens de paiement variés<br/>
    • Formulaires trop complexes, trop de champs obligatoires<br/>
    • Politique de retour peu claire ou trop restrictive<br/><br/>
    
    <b>4. MILIEU (Environnement) :</b><br/>
    • Concurrent a lancé une promotion agressive<br/>
    • Changement de comportement des consommateurs (période creuse)<br/>
    • Mauvaises reviews récentes sur Trustpilot<br/>
    • Problème de réputation suite à incident (données, livraison)<br/><br/>
    
    <b>5. MATIÈRE (Produit/Contenu) :</b><br/>
    • Photos produits de mauvaise qualité<br/>
    • Descriptions incomplètes ou peu claires<br/>
    • Prix perçus comme trop élevés vs concurrence<br/>
    • Stock affiché non à jour (produits indisponibles)<br/>
    • Frais de livraison trop élevés découverts au dernier moment<br/><br/>
    
    <b>Actions correctives prioritaires :</b><br/>
    1. <b>Optimiser le tunnel de paiement :</b> Réduire à 3 étapes max, permettre achat sans compte (guest checkout), 
    paiement en un clic pour clients connus<br/>
    2. <b>Améliorer les performances techniques :</b> Audit performance web, optimisation vitesse chargement, 
    correction bugs paiement, tests multi-navigateurs<br/>
    3. <b>Transparence des coûts :</b> Afficher frais de livraison dès le panier, proposer livraison gratuite 
    au-delà d'un montant, clarifier politique de retour<br/><br/>
    
    <b>Barème :</b> Diagramme 5M avec causes pertinentes (10 pts) + 3 actions justifiées (5 pts)
    """
    elements.append(Paragraph(correction_ishikawa, normal_style))
    elements.append(Spacer(1, 0.5*cm))
    
    # CORRECTION AMDEC
    elements.append(PageBreak())
    elements.append(Paragraph("<b>EXERCICE 3 : AMDEC - CORRECTION (15 points)</b>", question_style))
    elements.append(Spacer(1, 0.2*cm))
    
    # Tableau AMDEC corrigé
    data_amdec_corr = [
        ['Mode de\ndéfaillance', 'Effet', 'Cause', 'G', 'F', 'D', 'C'],
        ['Fausse\nreconnaissance\n(faux positif)', 'Accès non\nautorisé,\nfaille\nsécurité', 'Modèle IA mal\nentraîné,\nqualité image\nfaible', '5', '3', '3', '45'],
        ['Non\nreconnaissance\n(faux négatif)', 'Personne\nautorisée\nbloquée,\nfrustration', 'Changement\nphysique\n(barbe, lunettes),\néclairage', '2', '4', '2', '16'],
        ['Panne\ncaméra', 'Système\nindisponible,\naccès\nimpossible', 'Défaillance\nmatérielle,\nproblème\nréseau', '4', '2', '2', '16'],
        ['Attaque par\nphotographie\nou vidéo', 'Usurpation\nd\'identité,\nintrusion', 'Absence\ndétection\nvivacité,\nfaille\nalgorithme', '5', '2', '4', '40']
    ]
    
    table_amdec_corr = Table(data_amdec_corr, colWidths=[3*cm, 2.8*cm, 3*cm, 1*cm, 1*cm, 1*cm, 1.3*cm])
    table_amdec_corr.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.beige, colors.white, colors.beige, colors.white])
    ]))
    
    elements.append(table_amdec_corr)
    elements.append(Spacer(1, 0.3*cm))
    
    correction_amdec = """<b>Analyse de criticité :</b><br/><br/>
    
    <b>Classement par criticité décroissante :</b><br/>
    1. <b>Fausse reconnaissance (C=45)</b> : Risque critique de sécurité<br/>
    2. <b>Attaque par photo/vidéo (C=40)</b> : Risque élevé d'usurpation<br/>
    3. <b>Non reconnaissance (C=16)</b> : Impact modéré sur expérience utilisateur<br/>
    4. <b>Panne caméra (C=16)</b> : Impact modéré sur disponibilité<br/><br/>
    
    <b>Actions préventives prioritaires :</b><br/><br/>
    
    <b>1. Pour la fausse reconnaissance (C=45) :</b><br/>
    • <b>Entraînement robuste du modèle :</b> Dataset large et diversifié, validation croisée rigoureuse<br/>
    • <b>Seuil de confiance élevé :</b> N'accepter que les reconnaissances avec score >95%<br/>
    • <b>Double authentification :</b> Reconnaissance faciale + badge/code PIN<br/>
    • <b>Journalisation complète :</b> Log toutes les tentatives avec images pour audit<br/>
    • <b>Tests de pénétration :</b> Simuler des attaques pour valider la robustesse<br/><br/>
    
    <b>2. Pour l'attaque par photo/vidéo (C=40) :</b><br/>
    • <b>Détection de vivacité (liveness) :</b> Demander clignement yeux, mouvement tête, analyse 3D<br/>
    • <b>Analyse de texture :</b> Détecter écran, papier vs peau réelle<br/>
    • <b>Capteur infrarouge :</b> Vérifier température corporelle<br/>
    • <b>Analyse temporelle :</b> Micro-mouvements du visage détectés en temps réel<br/>
    • <b>Alertes en cas de tentatives répétées :</b> Verrouillage et notification sécurité<br/><br/>
    
    <b>Note :</b> Les réponses peuvent varier selon les défaillances identifiées, l'essentiel étant la cohérence 
    de l'analyse et la pertinence des actions proposées.<br/><br/>
    
    <b>Barème :</b> Identification 4 défaillances (4 pts) + Tableau AMDEC complet (8 pts) + 
    Classement et actions (3 pts)
    """
    elements.append(Paragraph(correction_amdec, normal_style))
    elements.append(Spacer(1, 0.5*cm))
    
    # FIN CORRECTION
    elements.append(Spacer(1, 1*cm))
    elements.append(Paragraph("--- FIN DE LA CORRECTION ---", ParagraphStyle('Center', parent=normal_style, alignment=TA_CENTER, fontSize=12, fontName='Helvetica-Bold')))
    
    # Génération du PDF
    doc.build(elements)
    print(f"✅ Examen généré avec succès : {filename}")
    return filename

if __name__ == "__main__":
    try:
        create_exam()
    except Exception as e:
        print(f"❌ Erreur lors de la génération : {str(e)}")
        import traceback
        traceback.print_exc()
