<script type="module">
    import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
    mermaid.initialize({ startOnLoad: true });
</script>

<style>
.rappel { background-color: #eef6ff; border-left: 5px solid #3182ce; padding: 15px 20px; margin: 20px 0; border-radius: 5px; }
.attention { background-color: #fff4df; border-left: 5px solid #e6a23c; padding: 15px 20px; margin: 20px 0; border-radius: 5px; }
.methode { background-color: #eaf7ee; border-left: 5px solid #38a169; padding: 15px 20px; margin: 20px 0; border-radius: 5px; }
.exercice { background-color: #f5f3ff; border: 1px solid #8b5cf6; border-radius: 8px; padding: 20px; margin: 30px 0; overflow-x: auto; }
.exercice h3 { background-color: #7c3aed; color: white; padding: 12px 20px; margin: -20px -20px 20px; font-size: 1.2em; font-weight: bold; border-bottom: none; }
.exercice > :last-child { margin-bottom: 0; }
.rappel, .attention, .methode, .exercice { color: #24292f; }
.mermaid { background: white; padding: 12px; text-align: center; overflow-x: auto; }
</style>

# Le langage SQL

*Terminale NSI — Bases de données*

## 1. Du modèle relationnel au SGBD

Dans le chapitre précédent, nous avons étudié le **modèle relationnel**, qui permet de structurer les données en relations et de définir les liens entre elles à l'aide de clés primaires et étrangères.

Il reste à répondre à une question : comment consulter, ajouter, modifier ou supprimer les informations contenues dans une base de données ?

Pour cela, nous utilisons un **Système de Gestion de Bases de Données (SGBD)**.

<pre class="mermaid">
flowchart LR
    A[Utilisateur ou programme] -->|Requête SQL| B[SGBD]
    B -->|Lecture ou écriture| C[(Base de données)]
    C -->|Données| B
    B -->|Résultat ou erreur| A
</pre>

<div class="rappel" markdown="1">

Un **SGBD** est un logiciel qui permet de créer, stocker, consulter et modifier une base de données. Il contribue également à garantir l'intégrité des données, à gérer les accès concurrents et à contrôler les droits d'accès.

Le **SQL** (*Structured Query Language*, langage de requêtes structurées) est un langage permettant de communiquer avec un SGBD relationnel.

</div>

Parmi les SGBD relationnels, on trouve notamment PostgreSQL, MySQL, MariaDB, Oracle Database, Microsoft SQL Server et SQLite. D'autres SGBD utilisent des modèles non relationnels, couramment regroupés sous le terme **NoSQL** (par exemple MongoDB).

La plupart des grands SGBD fonctionnent selon une architecture client-serveur. SQLite fonctionne différemment : c'est un moteur de base de données intégré à une application, sans serveur indépendant à démarrer. Nous l'utiliserons avec **[DB Browser for SQLite](https://sqlitebrowser.org/)**.

### 1.1. Les familles de requêtes

<pre class="mermaid">
flowchart TD
    SQL[Langage SQL] --> LDD[Définir la structure - LDD]
    SQL --> LMD[Manipuler les données - LMD]
    LDD --> C[CREATE TABLE]
    LDD --> D[DROP TABLE]
    LMD --> S[SELECT : consulter]
    LMD --> I[INSERT : ajouter]
    LMD --> U[UPDATE : modifier]
    LMD --> E[DELETE : supprimer]
    classDef structure fill:#eef6ff,stroke:#3182ce,color:#172554
    classDef donnees fill:#eaf7ee,stroke:#38a169,color:#14532d
    class LDD,C,D structure
    class LMD,S,I,U,E donnees
</pre>

On distingue notamment le **langage de définition des données (LDD)** et le **langage de manipulation des données (LMD)**. Certaines classifications placent les requêtes de consultation `SELECT` dans une catégorie séparée (langage d'interrogation des données).

### 1.2. Prise en main de SQLite

Pour les premières activités, nous utiliserons une petite base `bibliotheque.db`, reprenant le modèle relationnel du chapitre précédent. L'attribut `nb_pages` a été ajouté pour permettre des calculs. Les données utilisées sont des exemples pédagogiques simplifiés.

**Installation et ouverture :**

1. Lancer DB Browser for SQLite.
2. Cliquer sur **Nouvelle base de données** et créer `bibliotheque.db`. Fermer la fenêtre proposant de créer une table.
3. Dans l'onglet **Exécuter le SQL**, copier puis exécuter le script d'initialisation disponible à la fin de ce chapitre (annexe A). Cette opération est à effectuer une seule fois.
4. Cliquer sur **Enregistrer les modifications**, puis consulter les onglets **Structure de la base de données** et **Parcourir les données**.
5. Revenir dans **Exécuter le SQL** pour effectuer les requêtes du cours.

<div class="attention" markdown="1">

Dans SQLite, l'activation des contraintes de clés étrangères est propre à chaque connexion. Vérifier leur activation en exécutant `PRAGMA foreign_keys;` (le résultat attendu est `1`). Si nécessaire, en dehors d'une transaction, exécuter `PRAGMA foreign_keys = ON;` puis vérifier à nouveau. Dans DB Browser, enregistrer ou annuler les modifications en cours avant de procéder.

</div>

### 1.3. La base de données de travail

<pre class="mermaid">
erDiagram
    LIVRES ||--o{ EMPRUNTS : concerne
    USAGERS ||--o{ EMPRUNTS : effectue
    LIVRES ||--o{ AUTEUR_DE : correspond
    AUTEURS ||--o{ AUTEUR_DE : ecrit
    LIVRES {
        int id_livre PK
        string titre
        string editeur
        int annee
        string isbn
        int nb_pages
    }
    USAGERS {
        int id_usager PK
        string nom
        string prenom
        string email
    }
    EMPRUNTS {
        int id_emprunt PK
        int id_usager FK
        int id_livre FK
        date date_emprunt
    }
    AUTEURS {
        int id_auteur PK
        string nom
        string prenom
    }
    AUTEUR_DE {
        int id_auteur PK, FK
        int id_livre PK, FK
    }
</pre>

Nous utiliserons principalement les trois relations suivantes :

**livres** (extrait des attributs)

| id_livre | titre | editeur | annee | nb_pages |
|---:|---|---|---:|---:|
| 1 | Algorithmes, notions de base | Dunod | 2013 | 320 |
| 2 | Histoire des codes secrets | Le Livre de Poche | 1999 | 480 |
| 3 | La disparition | Gallimard | 1989 | 320 |
| 4 | La loi des séries | Dargaud | 1999 | 48 |
| 5 | Harry Potter à l'école des sorciers | Gallimard | 1998 | 320 |
| 6 | Harry Potter et la coupe de feu | Gallimard | 2000 | 656 |

**usagers** (extrait des attributs)

| id_usager | nom | prenom |
|---:|---|---|
| 125 | Martin | Alice |
| 845 | Durand | Bob |
| 129 | Dulac | Pierre |

**emprunts**

| id_emprunt | id_usager | id_livre | date_emprunt |
|---:|---:|---:|---|
| 1 | 125 | 3 | 2026-11-14 |
| 2 | 125 | 2 | 2026-11-14 |
| 3 | 845 | 4 | 2026-11-28 |
| 4 | 129 | 5 | 2026-12-01 |

---

## 2. Interroger une base de données : SELECT

### 2.1. Projection : choisir les colonnes

Pour obtenir les titres des livres, on écrit :

```sql
SELECT titre
FROM livres;
```

| Mot-clé | Rôle |
|---|---|
| `SELECT` | Indique les attributs à afficher. |
| `FROM` | Indique la relation interrogée. |

**Résultat (extrait)**

| titre |
|---|
| Algorithmes, notions de base |
| Histoire des codes secrets |
| La disparition |

Il est possible de sélectionner plusieurs attributs en les séparant par des virgules :

```sql
SELECT titre, annee FROM livres;
```

L'astérisque `*` permet de sélectionner toutes les colonnes :

```sql
SELECT * FROM livres;
```

<div class="rappel" markdown="1">

Une **projection** consiste à sélectionner certains attributs (colonnes) d'une relation.

Les mots-clés SQL sont traditionnellement écrits en majuscules, même si leur casse n'est généralement pas imposée. L'indentation facilite la lecture mais n'a pas le même rôle syntaxique qu'en Python. Le point-virgule délimite les instructions ; il est conseillé de l'écrire systématiquement.

</div>

### 2.2. Sélection : choisir les lignes avec WHERE

On souhaite obtenir les titres des livres publiés à partir de 1999.

```sql
SELECT titre, annee
FROM livres
WHERE annee >= 1999;
```

**Résultat :**

| titre | annee |
|---|---:|
| Algorithmes, notions de base | 2013 |
| Histoire des codes secrets | 1999 |
| La loi des séries | 1999 |
| Harry Potter et la coupe de feu | 2000 |

<pre class="mermaid">
flowchart LR
    A[Table livres : 6 lignes] --> B{"WHERE annee >= 1999"}
    B -->|Vrai| C[4 lignes conservées]
    B -->|Faux| D[2 lignes écartées]
    C --> E[SELECT titre, annee : 2 colonnes]
    classDef ok fill:#eaf7ee,stroke:#38a169,color:#14532d
    classDef no fill:#fff4df,stroke:#e6a23c,color:#78350f
    class C,E ok
    class D no
</pre>

<div class="rappel" markdown="1">

Une **sélection** consiste à ne conserver que les enregistrements (lignes) satisfaisant une condition. La clause `WHERE` permet d'exprimer cette condition. Seules les lignes pour lesquelles elle est vraie sont conservées.

Une requête `SELECT` ne modifie pas les données de la base.

</div>

### 2.3. Construire des conditions

| Opérateur SQL | Signification | Exemple |
|---|---|---|
| `=` | Égal à | `annee = 1999` |
| `<>` ou `!=` | Différent de | `editeur <> 'Dunod'` |
| `>` et `>=` | Supérieur, supérieur ou égal | `annee >= 2000` |
| `<` et `<=` | Inférieur, inférieur ou égal | `nb_pages < 100` |
| `AND` | Les deux conditions sont vraies | `annee >= 1990 AND annee <= 2000` |
| `OR` | Au moins une condition est vraie | `annee = 1999 OR annee = 2000` |
| `NOT` | Négation | `NOT (editeur = 'Dunod')` |
| `IN` | Appartenance à un ensemble de valeurs | `annee IN (1998, 1999, 2000)` |
| `BETWEEN` | Appartenance à un intervalle, bornes incluses | `annee BETWEEN 1990 AND 2000` |

**Exemple :** les livres publiés entre 1990 et 2000 inclus par Gallimard.

```sql
SELECT titre, annee
FROM livres
WHERE annee >= 1990 AND annee <= 2000
    AND editeur = 'Gallimard';
```

| titre | annee |
|---|---:|
| Harry Potter à l'école des sorciers | 1998 |
| Harry Potter et la coupe de feu | 2000 |

<div class="attention" markdown="1">

En SQL, on compare avec `=` et non `==` comme en Python (SQLite accepte aussi `==`, mais `=` est la syntaxe SQL usuelle). Les chaînes de caractères s'écrivent entre apostrophes, par exemple `'Gallimard'`. Une apostrophe à l'intérieur d'une chaîne est doublée : `'l''école'`.

Utiliser des parenthèses lorsqu'une condition mélange `AND` et `OR` pour rendre l'intention explicite.

</div>

### 2.4. Rechercher un motif : LIKE

```sql
SELECT titre FROM livres
WHERE titre LIKE '%Harry Potter%';
```

| Motif | Signification |
|---|---|
| `'Harry%'` | Commence par Harry |
| `'%Potter'` | Se termine par Potter |
| `'%Potter%'` | Contient Potter |
| `'L_'` | L suivi d'exactement un caractère |

`%` représente zéro, un ou plusieurs caractères ; `_` représente exactement un caractère.

### 2.5. Éliminer les doublons : DISTINCT

```sql
SELECT DISTINCT editeur
FROM livres;
```

| Sans DISTINCT | Avec DISTINCT |
|---|---|
| Dunod | Dunod |
| Le Livre de Poche | Le Livre de Poche |
| Gallimard | Gallimard |
| Dargaud | Dargaud |
| Gallimard | |
| Gallimard | |

`DISTINCT` élimine les lignes identiques du résultat (sur l'ensemble des colonnes sélectionnées), sans modifier la table.

### 2.6. Renommer une colonne : AS

```sql
SELECT titre AS ouvrage, annee AS publication
FROM livres;
```

`AS` crée un alias, c'est-à-dire un nom temporaire dans la requête ou dans son résultat. La structure de la table n'est pas modifiée.

<div class="exercice" markdown="1">

### Exercice 1 – Premières requêtes

Écrire puis exécuter les requêtes SQL permettant d'obtenir :

**Q1.** Toutes les informations des usagers.

**Q2.** Le titre et le nombre de pages de chaque livre.

**Q3.** Les titres des livres parus avant 2000.

**Q4.** Les livres de plus de 300 pages édités par Gallimard.

**Q5.** Les titres contenant le mot `codes`.

**Q6.** Les différentes années de publication, sans doublons.

</div>

---

## 3. Trier, limiter et effectuer des calculs

### 3.1. Trier les résultats : ORDER BY

```sql
SELECT titre, annee
FROM livres
ORDER BY annee DESC, titre ASC;
```

| titre | annee |
|---|---:|
| Algorithmes, notions de base | 2013 |
| Harry Potter et la coupe de feu | 2000 |
| Histoire des codes secrets | 1999 |
| La loi des séries | 1999 |
| Harry Potter à l'école des sorciers | 1998 |
| La disparition | 1989 |

`ASC` (ordre croissant) est utilisé par défaut ; `DESC` indique l'ordre décroissant. Ici, à année égale, les titres sont classés par ordre alphabétique selon le classement utilisé par SQLite.

<div class="attention" markdown="1">

Sans `ORDER BY`, l'ordre des résultats d'une requête SQL n'est pas garanti. Les extraits de résultats du cours sont présentés dans un ordre pratique pour la lecture.

</div>

### 3.2. Limiter le nombre de résultats : LIMIT

```sql
SELECT titre, nb_pages
FROM livres
ORDER BY nb_pages DESC, id_livre ASC
LIMIT 2;
```

| titre | nb_pages |
|---|---:|
| Harry Potter et la coupe de feu | 656 |
| Histoire des codes secrets | 480 |

### 3.3. Les fonctions d'agrégation

Une fonction d'agrégation calcule une valeur à partir de plusieurs enregistrements.

<pre class="mermaid">
flowchart LR
    A["nb_pages : 320, 480, 320, 48, 320, 656"] --> B[COUNT : 6]
    A --> C[SUM : 2144]
    A --> D[AVG : environ 357,33]
    A --> E[MIN : 48]
    A --> F[MAX : 656]
</pre>

| Fonction | Rôle | Exemple de requête | Résultat |
|---|---|---|---:|
| `COUNT(*)` | Nombre de lignes | `SELECT COUNT(*) FROM livres;` | 6 |
| `SUM()` | Somme | `SELECT SUM(nb_pages) FROM livres;` | 2144 |
| `AVG()` | Moyenne | `SELECT AVG(nb_pages) FROM livres;` | 357,33 environ |
| `MIN()` | Minimum | `SELECT MIN(nb_pages) FROM livres;` | 48 |
| `MAX()` | Maximum | `SELECT MAX(nb_pages) FROM livres;` | 656 |

On peut combiner filtrage et agrégation :

```sql
SELECT COUNT(*) AS nb_ouvrages, SUM(nb_pages) AS total_pages
FROM livres
WHERE editeur = 'Gallimard';
```

| nb_ouvrages | total_pages |
|---:|---:|
| 3 | 1296 |

`COUNT(*)` compte les lignes ; `COUNT(attribut)` compte les valeurs non `NULL` de cet attribut. Les agrégats usuels, comme `SUM` et `AVG`, ignorent les valeurs `NULL`.

### 3.4. Regrouper les résultats : GROUP BY (pour aller plus loin)

On souhaite connaître le nombre de livres publiés par chaque éditeur.

```sql
SELECT editeur, COUNT(*) AS nb_livres
FROM livres
GROUP BY editeur
ORDER BY nb_livres DESC, editeur ASC;
```

| editeur | nb_livres |
|---|---:|
| Gallimard | 3 |
| Dargaud | 1 |
| Dunod | 1 |
| Le Livre de Poche | 1 |

`GROUP BY` constitue des groupes de lignes ayant la même valeur pour les attributs indiqués. L'agrégation est calculée séparément pour chaque groupe.

<div class="exercice" markdown="1">

### Exercice 2 – Le catalogue en chiffres

**Q1.** Afficher les livres du plus ancien au plus récent.

**Q2.** Afficher le titre et le nombre de pages du livre le plus court.

**Q3.** Compter les livres publiés à partir de 1999.

**Q4.** Calculer la moyenne du nombre de pages des livres publiés par Gallimard.

**Q5.** Afficher les trois livres ayant le plus grand nombre de pages. En cas d'égalité, utiliser l'identifiant croissant.

**Q6 (bonus).** Afficher le nombre d'emprunts effectués par chaque identifiant d'usager présent dans `emprunts`.

</div>

---

## 4. Interroger plusieurs relations : les jointures

### 4.1. Pourquoi réaliser une jointure ?

La relation `emprunts` contient des identifiants et non le titre des livres ou le nom des usagers. Cette organisation évite la redondance des données. Mais comment afficher le titre du livre associé à chaque emprunt ?

**emprunts (extrait)**

| id_emprunt | id_usager | id_livre |
|---:|---:|---:|
| 1 | 125 | **3** |
| 2 | 125 | **2** |

**livres (extrait)**

| id_livre | titre |
|---:|---|
| **2** | Histoire des codes secrets |
| **3** | La disparition |

<pre class="mermaid">
flowchart LR
    subgraph E[emprunts]
        e1[Emprunt 1 : id_livre = 3]
        e2[Emprunt 2 : id_livre = 2]
    end
    subgraph L[livres]
        l1[2 : Histoire des codes secrets]
        l2[3 : La disparition]
    end
    e1 -->|3 = 3| l2
    e2 -->|2 = 2| l1
</pre>

### 4.2. Jointure de deux tables : JOIN ... ON

```sql
SELECT emprunts.id_emprunt, livres.titre, emprunts.date_emprunt
FROM emprunts
JOIN livres ON emprunts.id_livre = livres.id_livre
ORDER BY emprunts.id_emprunt;
```

| id_emprunt | titre | date_emprunt |
|---:|---|---|
| 1 | La disparition | 2026-11-14 |
| 2 | Histoire des codes secrets | 2026-11-14 |
| 3 | La loi des séries | 2026-11-28 |
| 4 | Harry Potter à l'école des sorciers | 2026-12-01 |

<div class="rappel" markdown="1">

Une **jointure** associe des enregistrements issus de plusieurs relations selon une condition de correspondance.

`JOIN` indique la table à associer et `ON` la condition de correspondance. Dans les jointures étudiées ici, cette condition porte habituellement sur une clé étrangère et la clé primaire à laquelle elle fait référence.

`JOIN` (équivalent à `INNER JOIN` ici) ne conserve que les lignes possédant une correspondance. La jointure produit un résultat temporaire ; elle ne fusionne pas définitivement les tables.

</div>

### 4.3. Jointure de trois tables

On souhaite afficher le prénom et le nom de l'usager, le titre du livre et la date d'emprunt. On utilise des alias de tables pour faciliter la lecture.

```sql
SELECT u.prenom, u.nom, l.titre, e.date_emprunt
FROM emprunts AS e
JOIN livres AS l ON e.id_livre = l.id_livre
JOIN usagers AS u ON e.id_usager = u.id_usager
ORDER BY e.id_emprunt;
```

<pre class="mermaid">
erDiagram
    USAGERS ||--o{ EMPRUNTS : "u.id_usager = e.id_usager"
    LIVRES ||--o{ EMPRUNTS : "l.id_livre = e.id_livre"
    USAGERS {
        int id_usager PK
        string prenom
        string nom
    }
    EMPRUNTS {
        int id_emprunt PK
        int id_usager FK
        int id_livre FK
        date date_emprunt
    }
    LIVRES {
        int id_livre PK
        string titre
    }
</pre>

| prenom | nom | titre | date_emprunt |
|---|---|---|---|
| Alice | Martin | La disparition | 2026-11-14 |
| Alice | Martin | Histoire des codes secrets | 2026-11-14 |
| Bob | Durand | La loi des séries | 2026-11-28 |
| Pierre | Dulac | Harry Potter à l'école des sorciers | 2026-12-01 |

<div class="methode" markdown="1">

**Comment construire une jointure ?**

1. Identifier les informations recherchées et leurs relations d'origine.
2. Repérer sur le schéma relationnel les clés qui relient ces relations.
3. Choisir la table de départ (`FROM`).
4. Ajouter successivement les tables nécessaires (`JOIN`) avec les correspondances (`ON`).
5. Choisir les attributs à afficher (`SELECT`) et les éventuels filtres (`WHERE`).

Lorsqu'un attribut existe dans plusieurs tables, préciser sa provenance (par exemple `e.id_livre`).

</div>

<div class="exercice" markdown="1">

### Exercice 3 – Qui a emprunté quoi ?

**Q1.** Afficher les titres des livres empruntés et leur date d'emprunt.

**Q2.** Afficher les noms et prénoms des usagers ayant effectué un emprunt, sans doublons.

**Q3.** Afficher les titres des livres empruntés par Alice Martin.

**Q4.** Afficher les noms des usagers ayant emprunté un livre publié par Gallimard.

**Q5.** Compter les emprunts effectués par Alice Martin.

**Q6 (bonus).** En utilisant les tables `auteurs` et `auteur_de`, afficher les titres des ouvrages écrits par J. K. Rowling.

</div>

### 4.4. Bilan : l'ordre des clauses d'une requête SELECT

```sql
SELECT attributs
FROM table1
JOIN table2 ON condition_jointure
WHERE condition
GROUP BY attributs
ORDER BY attributs ASC
LIMIT nombre;
```

Les clauses `JOIN`, `WHERE`, `GROUP BY`, `ORDER BY` et `LIMIT` sont facultatives. `DISTINCT` s'écrit juste après `SELECT` lorsqu'il est nécessaire.

Pour comprendre le résultat, on peut raisonner dans l'ordre suivant (ordre logique simplifié, pas nécessairement celui du moteur d'exécution) :

<pre class="mermaid">
flowchart TD
    A[FROM et JOIN : quelles tables et quels liens ?] --> B[WHERE : quelles lignes ?]
    B --> C[GROUP BY et agrégations : quels groupes et calculs ?]
    C --> D[SELECT : quelles colonnes ou expressions ?]
    D --> E[DISTINCT : supprimer les doublons ?]
    E --> F[ORDER BY : quel classement ?]
    F --> G[LIMIT : combien de lignes ?]
</pre>

---

## 5. Définir les données : créer des tables (LDD)

Nous allons maintenant construire une deuxième base de données, consacrée à la gestion des élèves de Poudlard. Les moyennes et les informations fournies sont fictives et servent uniquement de support aux manipulations.

### 5.1. Les types et les domaines

Les types SQL disponibles et leur comportement varient selon les SGBD. Dans SQLite, les cinq classes de stockage sont `NULL`, `INTEGER`, `REAL`, `TEXT` et `BLOB`. Les autres déclarations courantes conduisent notamment à des affinités de type.

| Type ou déclaration | Donnée représentée | Exemple |
|---|---|---|
| `INTEGER` | Nombre entier | `42` |
| `REAL` | Nombre flottant (64 bits lorsque stocké comme REAL) | `15.5` |
| `TEXT` | Chaîne de caractères | `'Granger'` |
| `DATE` | Date (souvent stockée en texte ISO dans SQLite) | `'2026-12-16'` |
| `DATETIME` | Date et heure | `'2026-12-16 08:30:00'` |
| `VARCHAR(n)` | Chaîne de longueur limitée dans de nombreux SGBD | `'Gryffondor'` |
| `BLOB` | Données binaires | Image, fichier |
| `NULL` | Absence de valeur connue ou renseignée | `NULL` |

<div class="attention" markdown="1">

SQLite ne possède pas de classe de stockage dédiée aux dates et n'impose pas automatiquement la longueur maximale annoncée par `VARCHAR(n)`. On utilisera par exemple `TEXT` pour une date et des contraintes `CHECK` lorsque des restrictions doivent être imposées.

Un type seul ne suffit pas toujours à garantir le respect d'un domaine. Par exemple, une moyenne doit être un nombre compris entre 0 et 20.

</div>

### 5.2. CREATE TABLE

Le mot-clé `CREATE TABLE` permet de créer une relation en définissant ses attributs, leurs types et leurs contraintes.

On souhaite représenter les professeurs de Poudlard :

**professeur** (<u>id_prof</u> Int, nom String, cours String)

```sql
CREATE TABLE professeur (
    id_prof INTEGER PRIMARY KEY,
    nom TEXT NOT NULL,
    cours TEXT NOT NULL
);
```

| Élément | Rôle |
|---|---|
| `CREATE TABLE professeur` | Crée une table nommée `professeur`. |
| `INTEGER`, `TEXT` | Indiquent les types déclarés des attributs. |
| `PRIMARY KEY` | Définit la clé primaire. |
| `NOT NULL` | Interdit une valeur manquante. |

Dans DB Browser, la table apparaît dans l'onglet **Structure de la base de données**, mais elle est encore vide.

### 5.3. Les contraintes d'intégrité en SQL

On souhaite maintenant représenter les maisons. Chacune est identifiée par son nom et possède un professeur responsable.

**maison** (<u>nom</u> String, dortoir String, #id_prof Int)

```sql
CREATE TABLE maison (
    nom TEXT NOT NULL PRIMARY KEY,
    dortoir TEXT NOT NULL,
    id_prof INTEGER NOT NULL REFERENCES professeur(id_prof)
);
```

Le mot-clé `REFERENCES` permet de déclarer une clé étrangère. Ici, toute valeur de `id_prof` dans `maison` doit correspondre à un professeur existant.

Une autre manière d'écrire cette contrainte consiste à séparer sa déclaration :

```sql
FOREIGN KEY (id_prof) REFERENCES professeur(id_prof)
```

Cette instruction est une clause à placer à l'intérieur du `CREATE TABLE`, et non une requête indépendante.

La relation `eleve` sera définie par le schéma suivant :

**eleve** (<u>id_eleve</u> Int, prenom String, nom String, moyenne Real, #maison String)

```sql
CREATE TABLE eleve (
    id_eleve INTEGER PRIMARY KEY,
    prenom TEXT NOT NULL,
    nom TEXT NOT NULL,
    moyenne REAL NOT NULL CHECK (moyenne BETWEEN 0 AND 20),
    maison TEXT NOT NULL REFERENCES maison(nom)
);
```

<pre class="mermaid">
erDiagram
    PROFESSEUR ||--o{ MAISON : dirige
    MAISON ||--o{ ELEVE : accueille
    PROFESSEUR {
        int id_prof PK
        string nom
        string cours
    }
    MAISON {
        string nom PK
        string dortoir
        int id_prof FK
    }
    ELEVE {
        int id_eleve PK
        string prenom
        string nom
        real moyenne
        string maison FK
    }
</pre>

On retrouve ainsi les trois contraintes du chapitre précédent :

| Contrainte d'intégrité | Traduction SQL | Exemple d'opération refusée |
|---|---|---|
| De relation | `PRIMARY KEY` | Deux élèves avec le même identifiant |
| De domaine | Type, `NOT NULL`, `CHECK` | Une moyenne égale à 25 |
| De référence | `REFERENCES` / `FOREIGN KEY` | Un élève appartenant à une maison inexistante |

`UNIQUE` permet également d'imposer l'unicité d'un attribut ou d'un ensemble d'attributs autres que la clé primaire.

### 5.4. Clés primaires composées et identifiants automatiques

Pour la relation `auteur_de` de la bibliothèque, le couple d'identifiants constitue la clé primaire :

```sql
CREATE TABLE auteur_de (
    id_auteur INTEGER NOT NULL REFERENCES auteurs(id_auteur),
    id_livre INTEGER NOT NULL REFERENCES livres(id_livre),
    PRIMARY KEY (id_auteur, id_livre)
);
```

Dans SQLite, une colonne déclarée `INTEGER PRIMARY KEY` peut recevoir automatiquement un identifiant si celui-ci est omis lors de l'insertion. Le mot-clé `AUTOINCREMENT` est facultatif et impose notamment de ne pas réutiliser les anciens identifiants déjà attribués automatiquement ; il n'est pas nécessaire dans nos activités.

<div class="exercice" markdown="1">

### Exercice 4 – Créer la base de Poudlard

**Q1.** Créer une nouvelle base de données `poudlard.db` dans DB Browser. Vérifier l'activation des clés étrangères comme expliqué en partie 1.2.

**Q2.** Créer les trois tables `professeur`, `maison` et `eleve` à l'aide des requêtes précédentes, dans cet ordre. Vérifier leurs structures.

**Q3.** Pourquoi `id_prof` ne constitue-t-il pas une clé primaire de la relation `maison` dans ce modèle ?

**Q4.** Pourquoi le type `REAL` est-il préférable à `INTEGER` pour l'attribut `moyenne` ?

**Q5.** Quelle contrainte permet d'interdire une moyenne de 25 ?

</div>

---

## 6. Modifier le contenu d'une base de données (LMD)

Les instructions suivantes modifient les données stockées. Toutes les manipulations de cette partie portent sur `poudlard.db`, et non sur la bibliothèque.

### 6.1. Insérer des données : INSERT INTO ... VALUES

On commence par remplir les tables référencées par les clés étrangères.

```sql
INSERT INTO professeur (id_prof, nom, cours) VALUES
    (1, 'Rogue', 'Potions'),
    (2, 'McGonagall', 'Métamorphose'),
    (3, 'Flitwick', 'Sortilèges'),
    (4, 'Chourave', 'Botanique');
```

```sql
INSERT INTO maison (nom, dortoir, id_prof) VALUES
    ('Gryffondor', 'Tour', 2),
    ('Poufsouffle', 'Sous-sol', 4),
    ('Serpentard', 'Cachot', 1);
```

<div class="exercice" markdown="1">

### Exercice 5 – Tester l'intégrité référentielle

**Q1.** Exécuter les deux requêtes précédentes pour remplir `professeur` et `maison`.

**Q2.** Essayer d'insérer la maison Serdaigle avec la requête suivante :

```sql
INSERT INTO maison (nom, dortoir, id_prof)
VALUES ('Serdaigle', 'Tour', 5);
```

Que se passe-t-il ? Identifier la contrainte concernée.

**Q3.** Consulter la liste des professeurs, identifier le responsable attendu de Serdaigle (Flitwick), puis corriger la requête. Vérifier que les quatre maisons sont désormais enregistrées.

</div>

On peut ajouter un élève :

```sql
INSERT INTO eleve (id_eleve, prenom, nom, moyenne, maison)
VALUES (1, 'Harry', 'Potter', 17, 'Gryffondor');
```

<pre class="mermaid">
flowchart LR
    A[Table eleve vide] -->|INSERT INTO| B[1 ligne : Harry Potter, 17, Gryffondor]
</pre>

Il est également possible d'insérer plusieurs enregistrements à la fois, en séparant les tuples par des virgules :

```sql
INSERT INTO eleve (id_eleve, prenom, nom, moyenne, maison) VALUES
    (2, 'Hermione', 'Granger', 9, 'Gryffondor'),
    (3, 'Luna', 'Lovegood', 13, 'Serdaigle'),
    (4, 'Drago', 'Malefoy', 15, 'Poufsouffle');
```

**État de la table après insertion :**

| id_eleve | prenom | nom | moyenne | maison |
|---:|---|---|---:|---|
| 1 | Harry | Potter | 17 | Gryffondor |
| 2 | Hermione | Granger | 9 | Gryffondor |
| 3 | Luna | Lovegood | 13 | Serdaigle |
| 4 | Drago | Malefoy | 15 | Poufsouffle |

<div class="methode" markdown="1">

Il est préférable de préciser la liste des colonnes après le nom de la table. Le SGBD sait ainsi à quels attributs correspondent les valeurs, indépendamment de l'ordre des colonnes dans la table.

</div>

<div class="exercice" markdown="1">

### Exercice 6 – Ajouter des élèves et tester les contraintes

**Q1.** Exécuter les requêtes d'insertion précédentes.

**Q2.** Essayer d'ajouter Ron avec les valeurs `(4, 'Ron', 'Wisley', 16, 'Gryffondor')`. Que se passe-t-il ? Pourquoi ?

**Q3.** Réessayer avec l'identifiant 5. Conserver pour l'instant le nom `Wisley`, que nous corrigerons ensuite.

**Q4.** Essayer d'ajouter un élève d'identifiant 6 avec une moyenne de 25 et une maison existante. Expliquer le résultat.

**Q5.** Combien d'élèves la table contient-elle à présent ? Vérifier à l'aide d'une requête SQL.

</div>

### 6.2. Modifier des données : UPDATE ... SET ... WHERE

Hermione a obtenu une moyenne de 19 et non de 9. On souhaite corriger cette valeur.

```sql
UPDATE eleve
SET moyenne = 19
WHERE id_eleve = 2;
```

**Avant la modification**

| id_eleve | prenom | moyenne |
|---:|---|---:|
| 1 | Harry | 17 |
| 2 | Hermione | **9** |
| 3 | Luna | 13 |
| 4 | Drago | 15 |
| 5 | Ron | 16 |

**Après la modification**

| id_eleve | prenom | moyenne |
|---:|---|---:|
| 1 | Harry | 17 |
| 2 | Hermione | **19** |
| 3 | Luna | 13 |
| 4 | Drago | 15 |
| 5 | Ron | 16 |

On peut modifier plusieurs attributs en une seule instruction, en séparant les affectations par des virgules après `SET`. Il est également possible d'effectuer un calcul à partir de la valeur actuelle d'un attribut : `SET moyenne = moyenne + 0.5`.

<div class="attention" markdown="1">

Sans clause `WHERE`, **toutes les lignes** de la table sont concernées par la modification. Avant d'exécuter un `UPDATE`, il est conseillé de vérifier les enregistrements concernés avec un `SELECT` utilisant la même condition.

Lorsque l'on souhaite modifier un enregistrement précis, utiliser sa clé primaire plutôt qu'un attribut qui pourrait ne pas être unique (le nom, par exemple).

</div>

<div class="exercice" markdown="1">

### Exercice 7 – Corriger des informations

**Q1.** Exécuter la requête de correction de la moyenne d'Hermione.

**Q2.** Corriger la maison de Drago Malefoy : il appartient à Serpentard.

**Q3.** En une seule requête, corriger le nom de Ron (`Weasley`) et augmenter sa moyenne de 0,5 point.

**Q4.** Afficher les élèves pour vérifier les modifications.

**Q5.** Que se passerait-il si on exécutait `UPDATE eleve SET moyenne = 10;` ? Répondre sans exécuter la requête.

</div>

### 6.3. Supprimer des enregistrements : DELETE FROM ... WHERE

```sql
DELETE FROM eleve
WHERE id_eleve = 4;
```

Cette instruction supprimerait l'enregistrement de Drago de la table (ne pas l'exécuter pour l'instant).

<pre class="mermaid">
flowchart LR
    A[5 élèves] --> B{"WHERE id_eleve = 4"}
    B -->|Vrai| C[1 ligne supprimée]
    B -->|Faux| D[4 lignes conservées]
    classDef danger fill:#fff4df,stroke:#e6a23c,color:#78350f
    class C danger
</pre>

<div class="attention" markdown="1">

La requête `DELETE FROM eleve;` supprime **tous les enregistrements** de la table. La table et ses attributs existent toujours.

Une suppression peut aussi être refusée lorsqu'elle violerait une contrainte de référence. Dans notre base, par exemple, un professeur encore référencé par une maison ne peut pas être supprimé directement (aucune suppression en cascade n'a été prévue).

</div>

<div class="exercice" markdown="1">

### Exercice 8 – Supprimer sans provoquer d'incohérence

**Q1.** Écrire une requête `SELECT` affichant tous les élèves n'appartenant pas à Gryffondor.

**Q2.** Écrire et exécuter la requête permettant de supprimer ces mêmes élèves. Vérifier qu'il reste Harry, Hermione et Ron.

**Q3.** Essayer de supprimer le professeur d'identifiant 2. Expliquer pourquoi l'opération est refusée si les contraintes référentielles sont actives.

**Q4.** Quelle différence y a-t-il entre `DELETE FROM eleve WHERE id_eleve = 1;` et `DELETE FROM eleve;` ? Ne pas exécuter ces requêtes.

</div>

### 6.4. Supprimer une table : DROP TABLE (LDD)

`DROP TABLE` supprime une table, sa structure et les données qu'elle contient.

```sql
DROP TABLE eleve;
```

Ne pas exécuter cette instruction si l'on souhaite poursuivre le travail sur la base de Poudlard.

| | `DELETE FROM eleve WHERE ...` | `DELETE FROM eleve` | `DROP TABLE eleve` |
|---|---|---|---|
| Lignes concernées | Celles qui satisfont la condition | Toutes | Toutes |
| Structure conservée | Oui | Oui | Non |
| Table encore utilisable | Oui | Oui (vide) | Non |

Pour supprimer toutes les tables de Poudlard dans le respect des références, on peut procéder dans l'ordre inverse de leur création :

```sql
DROP TABLE eleve;
DROP TABLE maison;
DROP TABLE professeur;
```

Ces opérations peuvent être refusées si d'autres relations encore existantes référencent les tables concernées.

---

## 7. Bilan du chapitre

| Objectif | Syntaxe SQL |
|---|---|
| Afficher des colonnes | `SELECT ... FROM ...` |
| Filtrer des lignes | `WHERE ...` |
| Combiner les conditions | `AND`, `OR`, `NOT` |
| Rechercher un motif | `LIKE ...` |
| Éliminer les doublons | `SELECT DISTINCT ...` |
| Renommer un résultat ou une table dans une requête | `AS ...` |
| Trier | `ORDER BY ... ASC / DESC` |
| Limiter le nombre de résultats | `LIMIT ...` |
| Effectuer un calcul | `COUNT`, `SUM`, `AVG`, `MIN`, `MAX` |
| Regrouper (complément) | `GROUP BY ...` |
| Associer des relations | `JOIN ... ON ...` |
| Créer une table | `CREATE TABLE ...` |
| Ajouter des lignes | `INSERT INTO ... VALUES ...` |
| Modifier des lignes | `UPDATE ... SET ... WHERE ...` |
| Supprimer des lignes | `DELETE FROM ... WHERE ...` |
| Supprimer une table | `DROP TABLE ...` |

<div class="rappel" markdown="1">

**Capacités attendues**

- Lire et interpréter une requête SQL et son résultat.
- Écrire des requêtes de consultation sur une ou plusieurs relations.
- Utiliser des conditions, des tris et des fonctions d'agrégation.
- Construire une jointure à partir d'un schéma relationnel.
- Insérer, modifier et supprimer des données.
- Relier les contraintes d'intégrité du modèle relationnel à leur mise en œuvre dans un SGBD.

</div>

---

## Annexe A – Script d'initialisation de la bibliothèque

Le script suivant permet de créer les tables et de les peupler. Il doit être exécuté dans une base neuve. Les données bibliographiques (notamment les nombres de pages) sont simplifiées à des fins pédagogiques. Les usagers sont fictifs.

<details markdown="1">
<summary>Afficher le script SQL complet</summary>

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE livres (
    id_livre INTEGER PRIMARY KEY,
    titre TEXT NOT NULL,
    editeur TEXT NOT NULL,
    annee INTEGER NOT NULL,
    isbn TEXT NOT NULL,
    nb_pages INTEGER NOT NULL CHECK (nb_pages > 0)
);

CREATE TABLE usagers (
    id_usager INTEGER PRIMARY KEY,
    nom TEXT NOT NULL,
    prenom TEXT NOT NULL,
    email TEXT NOT NULL
);

CREATE TABLE emprunts (
    id_emprunt INTEGER PRIMARY KEY,
    id_usager INTEGER NOT NULL REFERENCES usagers(id_usager),
    id_livre INTEGER NOT NULL REFERENCES livres(id_livre),
    date_emprunt TEXT NOT NULL
);

CREATE TABLE auteurs (
    id_auteur INTEGER PRIMARY KEY,
    nom TEXT NOT NULL,
    prenom TEXT NOT NULL
);

CREATE TABLE auteur_de (
    id_auteur INTEGER NOT NULL REFERENCES auteurs(id_auteur),
    id_livre INTEGER NOT NULL REFERENCES livres(id_livre),
    PRIMARY KEY (id_auteur, id_livre)
);

INSERT INTO livres (id_livre, titre, editeur, annee, isbn, nb_pages) VALUES
    (1, 'Algorithmes, notions de base', 'Dunod', 2013, '978-2-10-070151-3', 320),
    (2, 'Histoire des codes secrets', 'Le Livre de Poche', 1999, '978-2-253-15097-8', 480),
    (3, 'La disparition', 'Gallimard', 1989, '978-2-07-071523-7', 320),
    (4, 'La loi des séries', 'Dargaud', 1999, '978-2-85-815217-9', 48),
    (5, 'Harry Potter à l''école des sorciers', 'Gallimard', 1998, '978-2-07-058462-8', 320),
    (6, 'Harry Potter et la coupe de feu', 'Gallimard', 2000, '978-2-07-054358-4', 656);

INSERT INTO usagers (id_usager, nom, prenom, email) VALUES
    (125, 'Martin', 'Alice', 'alice@example.com'),
    (845, 'Durand', 'Bob', 'bob@example.com'),
    (129, 'Dulac', 'Pierre', 'pierre@example.com');

INSERT INTO emprunts (id_emprunt, id_usager, id_livre, date_emprunt) VALUES
    (1, 125, 3, '2026-11-14'),
    (2, 125, 2, '2026-11-14'),
    (3, 845, 4, '2026-11-28'),
    (4, 129, 5, '2026-12-01');

INSERT INTO auteurs (id_auteur, nom, prenom) VALUES
    (1, 'Cormen', 'Thomas H.'),
    (2, 'Leiserson', 'Charles E.'),
    (3, 'Rivest', 'Ronald L.'),
    (4, 'Stein', 'Clifford'),
    (5, 'Singh', 'Simon'),
    (6, 'Perec', 'Georges'),
    (7, 'Larcenet', 'Manu'),
    (8, 'Rowling', 'J. K.');

INSERT INTO auteur_de (id_auteur, id_livre) VALUES
    (1, 1), (2, 1), (3, 1), (4, 1),
    (5, 2), (6, 3), (7, 4), (8, 5), (8, 6);
```

</details>
