import openpyxl
from openpyxl.styles import PatternFill, Font, Border, Side, Alignment
from openpyxl.formatting.rule import FormulaRule
from datetime import datetime

# Charger le fichier
wb = openpyxl.load_workbook('Classeur1.xlsx')
ws_taches = wb['Tâches']
ws_dash = wb['Dashboard']

print("=== Amélioration du Dashboard ===")

# Trouver la colonne Date Fin Prévue et Statut
date_fin_col = None
statut_col = None
ident_col = 3
titre_col = 4

for col in range(1, 50):
    header = ws_taches.cell(1, col).value
    if header and 'Date Fin Prévue' in str(header):
        date_fin_col = col
    if header and 'Statut Actuel' in str(header):
        statut_col = col

print(f"Date Fin Prévue: colonne {date_fin_col}")
print(f"Statut Actuel: colonne {statut_col}")

if date_fin_col and statut_col:
    # Ajouter colonne "En Retard?" dans la feuille Tâches
    retard_col = statut_col + 1
    ws_taches.cell(1, retard_col).value = 'En Retard?'
    ws_taches.cell(1, retard_col).font = Font(bold=True, color="FFFFFF")
    ws_taches.cell(1, retard_col).fill = PatternFill(start_color="C00000", end_color="C00000", fill_type="solid")
    
    # Formule: En retard si Date Fin Prévue < Aujourd'hui ET Statut != Terminé
    date_fin_letter = openpyxl.utils.get_column_letter(date_fin_col)
    statut_letter = openpyxl.utils.get_column_letter(statut_col)
    
    for row in range(2, 100):
        if ws_taches.cell(row, ident_col).value:  # Si tâche existe
            formula = f'=IF(AND({date_fin_letter}{row}<TODAY(),{statut_letter}{row}<>"Terminé"),"⚠️ RETARD","")'
            ws_taches.cell(row, retard_col).value = formula
    
    # Mise en forme conditionnelle pour cellules en retard
    red_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
    red_font = Font(color="9C0006", bold=True)
    
    retard_letter = openpyxl.utils.get_column_letter(retard_col)
    ws_taches.conditional_formatting.add(
        f'{retard_letter}2:{retard_letter}100',
        FormulaRule(formula=[f'{retard_letter}2<>""'], fill=red_fill, font=red_font)
    )
    
    print("✓ Colonne 'En Retard?' ajoutée à la feuille Tâches")
    
    # Améliorer la section Tâches en Retard du Dashboard
    row_start = 11
    ws_dash.cell(row_start, 4).value = 'Identifiant'
    ws_dash.cell(row_start, 5).value = 'Titre'
    ws_dash.cell(row_start, 6).value = 'Jours de retard'
    
    for col in [4, 5, 6]:
        ws_dash.cell(row_start, col).font = Font(bold=True)
        ws_dash.cell(row_start, col).fill = PatternFill(start_color="D9D9D9", end_color="D9D9D9", fill_type="solid")
    
    # Lister les 5 premières tâches en retard
    current_row = row_start + 1
    for task_row in range(2, 20):  # Vérifier les premières tâches
        # Formule pour afficher uniquement si en retard
        ident_letter = openpyxl.utils.get_column_letter(ident_col)
        titre_letter = openpyxl.utils.get_column_letter(titre_col)
        
        # Identifiant
        ws_dash.cell(current_row, 4).value = f'=IF(Tâches!{retard_letter}{task_row}<>"",Tâches!{ident_letter}{task_row},"")'
        # Titre
        ws_dash.cell(current_row, 5).value = f'=IF(Tâches!{retard_letter}{task_row}<>"",Tâches!{titre_letter}{task_row},"")'
        # Jours de retard
        ws_dash.cell(current_row, 6).value = f'=IF(Tâches!{retard_letter}{task_row}<>"",TODAY()-Tâches!{date_fin_letter}{task_row},"")'
        
        # Colorer en rouge si retard
        ws_dash.conditional_formatting.add(
            f'D{current_row}:F{current_row}',
            FormulaRule(formula=[f'D{current_row}<>""'], fill=red_fill)
        )
        
        current_row += 1
        if current_row > row_start + 5:  # Max 5 tâches affichées
            break
    
    print("✓ Section 'Tâches en Retard' du Dashboard améliorée")
    
    # Améliorer la section Tâches Urgentes
    urgent_row_start = 17
    current_row = urgent_row_start + 1
    
    for task_row in range(2, 20):
        # Afficher uniquement si urgente
        ws_dash.cell(current_row, 1).value = f'=IF(Tâches!B{task_row}=TRUE,Tâches!{ident_letter}{task_row},"")'
        ws_dash.cell(current_row, 2).value = f'=IF(Tâches!B{task_row}=TRUE,Tâches!{titre_letter}{task_row},"")'
        ws_dash.cell(current_row, 3).value = f'=IF(Tâches!B{task_row}=TRUE,Tâches!{statut_letter}{task_row},"")'
        
        # Colorer en orange si urgente
        orange_fill = PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid")
        ws_dash.conditional_formatting.add(
            f'A{current_row}:C{current_row}',
            FormulaRule(formula=[f'A{current_row}<>""'], fill=orange_fill)
        )
        
        current_row += 1
        if current_row > urgent_row_start + 5:
            break
    
    print("✓ Section 'Tâches Urgentes' du Dashboard améliorée")

# Ajouter un indicateur visuel général
ws_dash.merge_cells('A22:G22')
ws_dash['A22'] = '💡 Le dashboard se met à jour automatiquement en fonction des données de la feuille Tâches'
ws_dash['A22'].font = Font(italic=True, size=10)
ws_dash['A22'].fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
ws_dash['A22'].alignment = Alignment(horizontal='center')

# Ajouter une section synthèse équipe
ws_dash.merge_cells('A24:C24')
ws_dash['A24'] = '👥 ÉQUIPE'
ws_dash['A24'].font = Font(size=14, bold=True, color="FFFFFF")
ws_dash['A24'].fill = PatternFill(start_color="5B9BD5", end_color="5B9BD5", fill_type="solid")

ws_dash.cell(25, 1).value = 'Nombre d\'ingénieurs'
ws_dash.cell(25, 2).value = '=COUNTA(Equipe!A2:A10)'
ws_dash.cell(25, 1).font = Font(bold=True)

ws_dash.cell(26, 1).value = 'Tâches par personne (moy.)'
ws_dash.cell(26, 2).value = '=ROUND(B4/B25,1)'
ws_dash.cell(26, 1).font = Font(bold=True)

# Sauvegarder
wb.save('Classeur1.xlsx')
print("\n✅ Dashboard amélioré avec succès!")
print("\nFonctionnalités ajoutées:")
print("- Détection automatique des tâches en retard")
print("- Affichage dynamique des tâches urgentes")
print("- Calcul du nombre de jours de retard")
print("- Mise en forme conditionnelle avancée")
print("- Statistiques d'équipe")
