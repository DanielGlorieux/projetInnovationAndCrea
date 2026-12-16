# 🚀 GUIDE RAPIDE D'UTILISATION - Kanban Excel

## Ouverture du fichier
1. Double-cliquer sur `Classeur1.xlsx`
2. Le Dashboard s'affiche en premier

---

## 📊 COMPRENDRE LE DASHBOARD

### Section "MÉTRIQUES CLÉS"
- **Total Tâches**: Nombre total de tâches dans le système
- **Tâches Urgentes**: Nombre de tâches marquées urgentes
- **Tâches Terminées**: Nombre de tâches complétées
- **Tâches En Cours**: Nombre de tâches en développement

### Section "DISTRIBUTION PAR STATUT"
Affiche combien de tâches sont dans chaque colonne Kanban:
- Backlog
- À faire
- En cours
- En revue
- Tests
- Terminé

### Section "⚠️ ALERTES WIP"
**Très important!** Surveille les limites Work In Progress.

Si vous voyez **⚠️ DÉPASSEMENT**:
- ❌ Ne PAS démarrer de nouvelles tâches dans cette colonne
- ✅ Concentrez-vous sur finaliser les tâches en cours
- ✅ Cherchez les blocages

Si vous voyez **✓ OK**:
- ✅ Vous respectez les limites
- Continuez ainsi!

### Section "⏰ TÂCHES EN RETARD"
Liste les tâches dont la date fin prévue est dépassée
- Identifiant de la tâche
- Titre
- Nombre de jours de retard

**Action**: Priorisez ces tâches!

### Section "🔥 TÂCHES URGENTES"
Liste filtrée des tâches marquées comme urgentes
- À traiter en priorité

### Graphiques
1. **Barres**: Distribution par statut → repérer les goulots
2. **Camembert**: Répartition Court/Moyen/Long
3. **Barres horizontales**: Urgences et retards

---

## ✏️ AJOUTER UNE NOUVELLE TÂCHE

1. Aller dans la feuille **"Tâches"**
2. Se placer sur une nouvelle ligne vide
3. Remplir les colonnes:

   **A - Type**: Choisir `Court`, `Moyen`, ou `Long`
   **B - Urgent**: `VRAI` ou `FAUX`
   **C - Identifiant**: 
   - Court: C1, C2, C3... (ou C1U si urgent)
   - Moyen: M1, M2, M3... (ou M1U si urgent)
   - Long: L1, L2, L3... (ou L1U si urgent)
   
   **D - Titre**: Description claire de la tâche
   **E - Date Création**: Date du jour (format: JJ/MM/AAAA)
   **R - Date Fin Prévue**: Date création + durée estimée
   **S - Statut Actuel**: Commencer par `Backlog`

4. Le Dashboard se met à jour automatiquement!

---

## 🔄 DÉPLACER UNE TÂCHE DANS LE FLUX KANBAN

Méthode simple:
1. Aller dans feuille **"Tâches"**
2. Localiser la tâche
3. Modifier la colonne **"Statut Actuel"** (colonne S)
4. Choisir: Backlog, À faire, En cours, En revue, Tests, ou Terminé

Méthode détaillée (optionnelle):
1. Remplir aussi les colonnes "Entrée" et "Sortie" pour traçabilité
2. Exemple: Si tâche passe en "En cours"
   - Colonne "Entrée En cours": Date du jour
   - Quand terminée, colonne "Sortie En cours": Date de fin

---

## ⚠️ COMPRENDRE LES LIMITES WIP

**WIP = Work In Progress** (Travail en cours)

Limites définies:
- **À faire**: Maximum 8 tâches
- **En cours**: Maximum 4 tâches (1 par ingénieur)
- **En revue**: Maximum 3 tâches
- **Tests**: Maximum 2 tâches

**Pourquoi c'est important?**
- Évite la surcharge
- Favorise la finalisation
- Identifie les blocages rapidement
- Améliore la qualité

**Que faire si limite dépassée?**
1. Ne PAS démarrer de nouvelles tâches
2. Faire avancer celles en cours
3. Demander de l'aide si bloqué
4. Organiser une réunion d'équipe

---

## 🎯 MARQUER UNE TÂCHE COMME URGENTE

1. Feuille "Tâches"
2. Colonne B "Urgent": Mettre `VRAI`
3. Modifier l'identifiant: Ajouter suffixe "U"
   - Exemple: C2 → C2U
4. La tâche apparaîtra en rouge
5. Elle sera listée dans "Tâches Urgentes" du Dashboard

---

## 📅 GÉRER LES RETARDS

Le système détecte automatiquement les retards:
- Formule: Si Date Fin Prévue < Aujourd'hui ET Statut ≠ Terminé
- Colonne "En Retard?" affiche ⚠️ RETARD

**Actions**:
1. Consulter Dashboard → "Tâches en Retard"
2. Évaluer la gravité (jours de retard)
3. Options:
   - Prioriser la tâche
   - Ajouter des ressources
   - Réviser la date fin prévue si nécessaire
   - Discuter en équipe

---

## 👥 GÉRER L'ÉQUIPE

Feuille "Equipe":
- Ajouter/modifier des membres
- Mettre à jour les emails
- Suivre l'ancienneté

Le Dashboard utilise le nombre d'ingénieurs pour calculer:
- Tâches par personne (moyenne)

---

## 📚 CONSULTER LES CATÉGORIES

Feuille "Categories":
- Rappel des durées:
  - Court: < 3 jours
  - Moyen: 3-5 jours
  - Long: > 5 jours

Utiliser ces catégories pour estimer et classer les nouvelles tâches.

---

## 🎨 CODES COULEUR

### Feuille Tâches
- **En-têtes bleus**: Colonnes principales
- **En-têtes verts**: Dates d'entrée Kanban
- **En-têtes oranges**: Dates de sortie Kanban
- **En-têtes rouges**: Date Fin Prévue, En Retard
- **Fond rouge clair**: Tâches urgentes ou en retard

### Dashboard
- **Alerte rouge**: Dépassement WIP
- **Alerte verte**: WIP OK
- **Fond orange**: Tâches urgentes

---

## 💡 BONNES PRATIQUES

1. **Mettre à jour quotidiennement**
   - Déplacer les tâches selon leur statut réel
   - Marquer les urgences
   - Vérifier les retards

2. **Respecter le flux**
   - Backlog → À faire → En cours → En revue → Tests → Terminé
   - Ne pas sauter d'étapes

3. **Limiter le WIP**
   - Finir avant de commencer
   - 1 tâche à la fois par personne idéalement

4. **Communiquer**
   - Dashboard visible en réunion
   - Discuter des blocages
   - Célébrer les tâches terminées

5. **Analyser**
   - Regarder les graphiques
   - Identifier les tendances
   - Améliorer le processus

---

## 🔧 PERSONNALISATION

Vous pouvez adapter:
- Les limites WIP (feuille "Limites WIP")
- Les catégories de durée
- Les colonnes Kanban si besoin
- Les couleurs

**Attention**: Si vous modifiez la structure, vérifiez que les formules du Dashboard fonctionnent encore!

---

## ❓ DÉPANNAGE

**Le Dashboard ne se met pas à jour?**
→ Appuyer sur F9 pour recalculer les formules

**Les graphiques sont vides?**
→ Vérifier qu'il y a des données dans la feuille "Tâches"

**Une formule affiche #REF!?**
→ Une cellule référencée a été supprimée. Restaurer ou corriger.

**Les couleurs ne s'affichent pas?**
→ Vérifier que la mise en forme conditionnelle est active (Excel → Mise en forme conditionnelle → Gérer les règles)

---

## 📞 BESOIN D'AIDE?

Consulter:
1. **README_KANBAN.md** → Documentation complète
2. **CHECKLIST.md** → Vérification de la structure
3. **RESUME_EXECUTION.txt** → Vue d'ensemble du projet

---

**Bon travail avec votre Kanban! 🚀**

L'objectif est d'améliorer la visibilité et la fluidité du travail de votre équipe IA.
