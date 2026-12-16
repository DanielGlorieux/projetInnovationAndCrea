import openpyxl
from openpyxl.chart import BarChart, PieChart, Reference, Series
from openpyxl.chart.label import DataLabelList

# Charger le fichier
wb = openpyxl.load_workbook('Classeur1.xlsx')
ws_dash = wb['Dashboard']

print("=== Ajout des graphiques au Dashboard ===")

# Graphique 1: Distribution par statut (Graphique à barres)
print("Création du graphique distribution par statut...")
chart1 = BarChart()
chart1.type = "col"
chart1.style = 10
chart1.title = "Distribution des tâches par statut"
chart1.y_axis.title = 'Nombre de tâches'
chart1.x_axis.title = 'Statut'

# Données pour le graphique (colonnes A et B, lignes 10-15)
data = Reference(ws_dash, min_col=2, min_row=9, max_row=15)
cats = Reference(ws_dash, min_col=1, min_row=10, max_row=15)

chart1.add_data(data, titles_from_data=True)
chart1.set_categories(cats)
chart1.height = 10
chart1.width = 20

# Positionner le graphique
ws_dash.add_chart(chart1, "I3")
print("✓ Graphique distribution ajouté")

# Graphique 2: Répartition Court/Moyen/Long (Camembert)
print("Création du graphique répartition par type...")

# Préparer les données pour le graphique
ws_dash.cell(24, 5).value = "Type"
ws_dash.cell(24, 6).value = "Nombre"
ws_dash.cell(24, 5).font = openpyxl.styles.Font(bold=True)
ws_dash.cell(24, 6).font = openpyxl.styles.Font(bold=True)

ws_dash.cell(25, 5).value = "Court"
ws_dash.cell(25, 6).value = '=COUNTIF(Tâches!A:A,"Court")'

ws_dash.cell(26, 5).value = "Moyen"
ws_dash.cell(26, 6).value = '=COUNTIF(Tâches!A:A,"Moyen")'

ws_dash.cell(27, 5).value = "Long"
ws_dash.cell(27, 6).value = '=COUNTIF(Tâches!A:A,"Long")'

# Créer le graphique camembert
chart2 = PieChart()
chart2.title = "Répartition par durée"
chart2.style = 10

data = Reference(ws_dash, min_col=6, min_row=24, max_row=27)
cats = Reference(ws_dash, min_col=5, min_row=25, max_row=27)

chart2.add_data(data, titles_from_data=True)
chart2.set_categories(cats)

# Afficher les pourcentages
chart2.dataLabels = DataLabelList()
chart2.dataLabels.showPercent = True

chart2.height = 10
chart2.width = 15

ws_dash.add_chart(chart2, "I17")
print("✓ Graphique répartition par type ajouté")

# Graphique 3: Indicateur urgence
print("Ajout d'indicateurs visuels...")

ws_dash.cell(24, 8).value = "État"
ws_dash.cell(24, 9).value = "Valeur"
ws_dash.cell(24, 8).font = openpyxl.styles.Font(bold=True)
ws_dash.cell(24, 9).font = openpyxl.styles.Font(bold=True)

ws_dash.cell(25, 8).value = "Tâches urgentes"
ws_dash.cell(25, 9).value = '=COUNTIF(Tâches!B:B,TRUE)'

ws_dash.cell(26, 8).value = "Tâches en retard"
ws_dash.cell(26, 9).value = '=COUNTIF(Tâches!T:T,"⚠️ RETARD")'

# Créer graphique barres horizontales pour urgence
chart3 = BarChart()
chart3.type = "bar"
chart3.style = 12
chart3.title = "Urgence et Retards"

data = Reference(ws_dash, min_col=9, min_row=24, max_row=26)
cats = Reference(ws_dash, min_col=8, min_row=25, max_row=26)

chart3.add_data(data, titles_from_data=True)
chart3.set_categories(cats)
chart3.height = 8
chart3.width = 15

ws_dash.add_chart(chart3, "P3")
print("✓ Graphique urgence/retards ajouté")

# Ajouter légende en haut du dashboard
ws_dash.merge_cells('I1:P1')
ws_dash['I1'] = '📊 VISUALISATIONS'
ws_dash['I1'].font = openpyxl.styles.Font(size=16, bold=True, color="FFFFFF")
ws_dash['I1'].fill = openpyxl.styles.PatternFill(start_color="44546A", end_color="44546A", fill_type="solid")
ws_dash['I1'].alignment = openpyxl.styles.Alignment(horizontal='center')

# Sauvegarder
wb.save('Classeur1.xlsx')
print("\n✅ Graphiques ajoutés avec succès!")
print("\nGraphiques créés:")
print("1. Distribution des tâches par statut Kanban (Barres)")
print("2. Répartition par durée Court/Moyen/Long (Camembert)")
print("3. Indicateurs Urgence et Retards (Barres horizontales)")
