# KANBAN - Équipe IA Prédiction Stock
## Documentation du Projet Excel

### 📋 RÉSUMÉ DU PROJET

Ce classeur Excel implémente un système complet de gestion Kanban pour une équipe de 4 ingénieurs IA travaillant sur un modèle de prédiction de stock pour une entreprise d'e-commerce.

---

## 🗂️ STRUCTURE DU FICHIER

### 1. Feuille "Equipe"
**Objectif**: Gérer les informations de l'équipe

**Colonnes**:
- Nom
- Prénom
- Email
- Date d'arrivée dans l'entreprise

**Fonctionnalités**:
- Tableau triable sur tous les critères
- 4 ingénieurs IA répertoriés

---

### 2. Feuille "Categories"
**Objectif**: Définir les catégories de tâches selon leur durée

**Catégories définies**:
- **Court**: < 3 jours
- **Moyen**: 3 à 5 jours  
- **Long**: > 5 jours

---

### 3. Feuille "Tâches"
**Objectif**: Suivi détaillé de toutes les tâches en cours

**Colonnes principales**:

1. **Type de tâche**: Court, Moyen, Long
2. **Urgence**: Vrai/Faux
3. **Identifiant**: 
   - Format: C1, C2 (Court), M1, M2 (Moyen), L1, L2 (Long)
   - Suffixe "U" si urgent (ex: C1U, M2U)
4. **Titre**: Description de la tâche
5. **Date de création**
6. **Colonnes Kanban** (Entrée/Sortie pour chaque étape):
   - Backlog
   - À faire
   - En cours
   - En revue
   - Tests
   - Terminé
7. **Date Fin Prévue**: Date création + durée estimée
8. **Statut Actuel**: Position actuelle dans le flux Kanban
9. **En Retard?**: Détection automatique (formule)

**Exemples de tâches créées**:
- C1U: Corriger bug affichage dashboard (Urgent)
- M1U: Optimiser l'algorithme de prédiction (Urgent)
- L1: Développer modèle ML deep learning
- L2U: Refactoring pipeline de données (Urgent)
- Et 4 autres tâches...

**Mise en forme conditionnelle**:
- Tâches urgentes colorées en rouge
- Tâches en retard mises en évidence

---

### 4. Feuille "Limites WIP"
**Objectif**: Définir les limites Work In Progress pour chaque colonne Kanban

**Limites définies** (pour équipe de 4 personnes):

| Colonne Kanban | Limite WIP | Description |
|---------------|------------|-------------|
| Backlog | - | Pas de limite |
| À faire | 8 | 2 tâches max par personne |
| En cours | 4 | 1 tâche par ingénieur |
| En revue | 3 | Éviter les goulots |
| Tests | 2 | Capacité testing limitée |
| Terminé | - | Pas de limite |

**Justification**:
- Équipe de 4 ingénieurs
- Limiter le multitasking
- Identifier rapidement les goulots d'étranglement
- Favoriser la finalisation des tâches

---

### 5. Feuille "Dashboard"
**Objectif**: Vue d'ensemble et indicateurs clés de performance

#### 📊 SECTIONS DU DASHBOARD

**A. Métriques Clés**
- Total des tâches
- Tâches urgentes
- Tâches terminées
- Tâches en cours

**B. Distribution par Statut**
- Nombre de tâches dans chaque colonne Kanban
- Mise à jour automatique

**C. Alertes WIP** ⚠️
- Surveillance des limites WIP par colonne
- Indication visuelle:
  - ✓ OK si limite respectée
  - ⚠️ DÉPASSEMENT si limite dépassée
- Mise en forme conditionnelle rouge en cas de dépassement

**D. Tâches en Retard** ⏰
- Liste des tâches dont la date fin prévue est dépassée
- Calcul automatique du nombre de jours de retard
- Affichage uniquement des tâches non terminées
- Mise en forme rouge

**E. Tâches Urgentes** 🔥
- Liste filtrée des tâches marquées urgentes
- Identifiant, titre et statut
- Mise en forme orange

**F. Statistiques Équipe** 👥
- Nombre d'ingénieurs
- Tâches par personne (moyenne)

#### 📈 GRAPHIQUES

**1. Distribution des tâches par statut** (Barres verticales)
- Visualisation du flux Kanban
- Identification des goulots

**2. Répartition par durée** (Camembert)
- Court / Moyen / Long
- Pourcentages affichés

**3. Urgence et Retards** (Barres horizontales)
- Nombre de tâches urgentes
- Nombre de tâches en retard

---

## ⚙️ FORMULES PRINCIPALES

### Détection des retards
```excel
=IF(AND(DateFinPrévue<TODAY(), StatutActuel<>"Terminé"), "⚠️ RETARD", "")
```

### Calcul jours de retard
```excel
=TODAY() - DateFinPrévue
```

### Comptage par statut
```excel
=COUNTIF(Tâches!Statut, "En cours")
```

### Alerte WIP
```excel
=IF(NombreTâches > LimiteWIP, "⚠️ DÉPASSEMENT", "✓ OK")
```

---

## 🎨 MISE EN FORME CONDITIONNELLE

### Feuille Tâches
1. **Tâches urgentes**: Fond rouge clair, texte rouge foncé
2. **Cellules en retard**: Fond rouge clair

### Dashboard
1. **Alertes WIP dépassées**: Fond rouge, texte gras
2. **Tâches en retard**: Fond rouge clair
3. **Tâches urgentes**: Fond orange clair

---

## 💡 UTILISATION

### Ajouter une nouvelle tâche
1. Aller dans la feuille "Tâches"
2. Ajouter une nouvelle ligne
3. Remplir: Type, Urgent, Titre, Date Création
4. L'identifiant se génère automatiquement (si formule présente)
5. Définir la Date Fin Prévue
6. Le Dashboard se met à jour automatiquement

### Mettre à jour le statut d'une tâche
1. Dans la feuille "Tâches", colonne "Statut Actuel"
2. Choisir: Backlog, À faire, En cours, En revue, Tests, ou Terminé
3. Optionnel: Remplir les dates Entrée/Sortie pour traçabilité

### Surveiller les WIP
1. Consulter le Dashboard, section "Alertes WIP"
2. Si ⚠️ DÉPASSEMENT apparaît:
   - Ne pas démarrer de nouvelles tâches dans cette colonne
   - Aider à finaliser les tâches en cours
   - Identifier les blocages

### Gérer les retards
1. Consulter le Dashboard, section "Tâches en Retard"
2. Prioriser ces tâches
3. Éventuellement ajuster les ressources

---

## 🔄 FLUX KANBAN RECOMMANDÉ

```
Backlog → À faire → En cours → En revue → Tests → Terminé
```

**Principes**:
- Une tâche = une carte
- Respecter les limites WIP
- Tirer les tâches (pull) plutôt que pousser (push)
- Prioriser la finalisation sur le démarrage

---

## 📌 POINTS CLÉS

### ✅ Décisions d'implémentation

**Date Fin Prévue**: OUI
- Permet la détection des retards
- Aide à la planification
- Calcul: Date Création + Durée estimée

**Limites WIP**: Adaptées à une équipe de 4 personnes
- En cours: 4 (1 par personne)
- En revue: 3 (éviter les goulots)
- Tests: 2 (ressource limitée)

**Colonnes Kanban**: 6 étapes
- Adaptées au développement de modèles ML
- Incluent revue et tests (qualité)

---

## 🚀 ÉVOLUTIONS POSSIBLES

1. **Suivi du temps**: Ajouter temps passé par tâche
2. **Assignation**: Colonne "Responsable"
3. **Tags**: Catégories supplémentaires (bug, feature, tech debt)
4. **Burn-down chart**: Visualisation de l'avancement
5. **Cycle time**: Mesure du temps par colonne
6. **Cumulative flow diagram**: Analyse du flux

---

## 📞 SUPPORT

Pour toute question sur l'utilisation de ce tableau Kanban, consulter:
- Cette documentation
- Les commentaires dans les cellules Excel
- Le chef d'équipe IA

---

**Version**: 1.0  
**Date**: Mars 2026  
**Équipe**: 4 Ingénieurs IA - Modèle Prédiction Stock
