<script type="module">
    import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
    mermaid.initialize({ startOnLoad: true });
</script>

<script src="https://polyfill.io/v3/polyfill.min.js?features=es6"></script>
<script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
<style>
.rappel {
    background-color: #eef6ff;
    border-left: 5px solid #3182ce;
    padding: 15px 20px;
    margin: 20px 0;
    border-radius: 5px;
}

.attention {
    background-color: #fff4df;
    border-left: 5px solid #e6a23c;
    padding: 15px 20px;
    margin: 20px 0;
    border-radius: 5px;
}

.methode {
    background-color: #eaf7ee;
    border-left: 5px solid #38a169;
    padding: 15px 20px;
    margin: 20px 0;
    border-radius: 5px;
}
.exercice {
    background-color: #f5f3ff;
    border: 1px solid #8b5cf6;
    border-radius: 8px;
    padding: 20px;
    margin: 30px 0;
    overflow: hidden;
}

.exercice h3 {
    background-color: #7c3aed;
    color: white;
    padding: 12px 20px;
    margin: -20px -20px 20px -20px;
    font-size: 1.2em;
    font-weight: bold;
    border-bottom: none;
}

.exercice > :last-child {
    margin-bottom: 0;
}
    
/* Supports de projection et de réflexion collective */
.reflexion {
    background: #ecfeff;
    color: #164e63;
    border-left: 5px solid #0891b2;
    padding: 16px 20px;
    margin: 24px 0;
    border-radius: 6px;
}
.reflexion > p:first-child { color: #0e7490; font-size: 1.12em; }
.reflexion summary, .visuel summary {
    font-weight: bold;
    color: #0e7490;
    cursor: pointer;
    padding: 8px 0;
}
.reflexion details, .visuel details { margin-top: 12px; }
.reflexion details[open] > summary, .visuel details[open] > summary { margin-bottom: 10px; }
.visuel {
    color: #24292f;
    background: #fff;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    padding: 16px;
    margin: 24px 0;
    overflow-x: auto;
}
.visuel p { margin: 8px 0 12px; }
.visuel table { display: table; width: 100%; margin: 8px 0; border-collapse: collapse; }
.visuel th, .visuel td { border: 1px solid #cbd5e1; padding: 8px 10px; text-align: left; }
.visuel th { background: #f1f5f9; color: #334155; }
.visuel tr { background: #fff; }
.visuel .bleu, .visuel .bleu td { background: #dbeafe; color: #1e3a8a; }
.visuel .jaune { background: #fef3c7; color: #78350f; }
.visuel .vert, .visuel .vert td { background: #dcfce7; color: #14532d; }
.visuel .violet { background: #ede9fe; color: #5b21b6; }
.visuel .erreur, .visuel .erreur td { background: #fee2e2; color: #991b1b; }
.visuel .legende { font-size: .95em; color: #475569; }
.visuel .legende span { display: inline-block; padding: 3px 7px; border-radius: 4px; margin: 2px 6px 2px 0; }
.visuel .grille { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 16px; }
.visuel .grille > div { min-width: 0; overflow-x: auto; }
.visuel .fleche { text-align: center; font-weight: bold; color: #475569; padding: 12px; }
.visuel .trace-choix { display: inline-block; margin: 6px 14px 10px 0; font-weight: bold; }
.visuel .trace-resultat { display: none; background: #f1f5f9; border-radius: 5px; padding: 12px; margin-top: 12px; }
/* Les boutons radio activent les lignes reliées, sans JavaScript. */
#trace-emprunt-1:checked ~ .trace-tables .trace-e1,
#trace-emprunt-2:checked ~ .trace-tables .trace-e2,
#trace-emprunt-3:checked ~ .trace-tables .trace-e3 { background: #ede9fe; color: #5b21b6; font-weight: bold; }
#trace-emprunt-1:checked ~ .trace-tables .trace-u125,
#trace-emprunt-2:checked ~ .trace-tables .trace-u125,
#trace-emprunt-3:checked ~ .trace-tables .trace-u845 { background: #fef3c7; color: #78350f; font-weight: bold; }
#trace-emprunt-1:checked ~ .trace-tables .trace-l3,
#trace-emprunt-2:checked ~ .trace-tables .trace-l2,
#trace-emprunt-3:checked ~ .trace-tables .trace-l4 { background: #dbeafe; color: #1e3a8a; font-weight: bold; }
#trace-emprunt-1:checked ~ .trace-tables .resultat-e1,
#trace-emprunt-2:checked ~ .trace-tables .resultat-e2,
#trace-emprunt-3:checked ~ .trace-tables .resultat-e3 { display: block; }
.mermaid { background: #fff; text-align: center; padding: 12px; overflow-x: auto; }
.exercice { overflow-x: auto; }
.rappel, .attention, .methode, .exercice { color: #24292f; }

</style>

# Le modèle relationnel

## 1. De la nécessité d'organiser ses données

En classe de première, nous avons commencé à appréhender les tables de données sous la forme de listes de dictionnaires.

Nous avons également constaté que la manipulation de données ainsi structurées n'est pas toujours pratique, notamment lorsque leur quantité devient importante.

Prenons l'exemple d'une bibliothèque souhaitant informatiser la gestion de ses emprunts.

Une première solution serait de stocker l'ensemble des informations dans une seule table.

| Nom | Prénom | Titre | Auteur | Date d'emprunt |
|---|---|---|---|---|
| Martin | Alice | La disparition | Georges Perec | 14/11/2026 |
| Martin | Alice | Histoire des codes secrets | Simon Singh | 14/11/2026 |
| Durand | Bob | La disparition | Georges Perec | 28/11/2026 |

<div class="reflexion" markdown="1">

**Réflexion collective**

- Quelles informations sont répétées dans cette table ?
- Si Alice change de nom, combien de lignes faut-il modifier ? Et si elle a emprunté 500 livres ?
- Si l'on oublie une ligne, que risque-t-il de se passer ?
- Comment répartir ces informations sans perdre le lien entre un usager et un livre ?

<details markdown="1">
<summary>Dévoiler la réponse</summary>

Le nom et le prénom d'Alice ainsi que le titre et l'auteur de *La disparition* sont stockés plusieurs fois. Une modification partielle crée des incohérences. On peut séparer les informations concernant les usagers, les livres et les emprunts, puis relier les tables avec des identifiants.

</details>

</div>

Cette organisation soulève plusieurs problèmes :

- Comment gérer efficacement plusieurs millions d'enregistrements ?
- Comment distinguer deux personnes portant le même nom et le même prénom ?
- Comment modifier une information présente à plusieurs endroits ?
- Comment éviter les incohérences entre les données ?
- Comment permettre à plusieurs utilisateurs de consulter et de modifier simultanément ces données ?

Pour répondre à ces problématiques, on utilise des **bases de données**.

Il faut distinguer deux notions :

- Le **modèle de données** : il définit la manière dont les données sont structurées et les liens qui existent entre elles.
- Le **Système de Gestion de Bases de Données (SGBD)** : il s'agit du logiciel permettant de stocker, consulter et modifier ces données tout en assurant leur cohérence.

Parmi les différents modèles de données existants, nous étudierons en Terminale NSI le **modèle relationnel**.

<div class="rappel" markdown="1">

**Histoire de l'informatique**

Le modèle relationnel a été théorisé en 1970 par l'informaticien britannique Edgar F. Codd, alors chercheur chez IBM.

Ce modèle constitue aujourd'hui encore l'un des principaux modèles utilisés pour organiser les bases de données.

</div>

---

## 2. Le modèle relationnel

### 2.1. Principes généraux

Le modèle relationnel repose sur plusieurs principes :

- Les données sont regroupées dans différentes tables appelées **relations**.
- Chaque relation regroupe des informations de même nature.
- Les relations peuvent être liées entre elles.
- On cherche à limiter la redondance des données.
- Des règles permettent de garantir la cohérence des données.

Dans notre exemple de bibliothèque, nous pouvons distinguer trois catégories d'informations :

- Les livres ;
- Les usagers de la bibliothèque ;
- Les emprunts effectués par les usagers.

Nous allons donc organiser notre base de données autour de trois relations : `Livres`, `Usagers` et `Emprunts`.

<div class="visuel" markdown="0">
<p><strong>De la table unique aux relations liées</strong></p>
<table>
<thead><tr><th>Usager</th><th>Titre</th><th>Date d'emprunt</th></tr></thead>
<tbody><tr><td class="jaune">Alice Martin</td><td class="bleu">La disparition</td><td>14/11</td></tr>
<tr><td class="jaune">Alice Martin</td><td>Histoire des codes secrets</td><td>14/11</td></tr>
<tr><td>Bob Durand</td><td class="bleu">La disparition</td><td>28/11</td></tr></tbody>
</table>
<p class="legende"><span class="jaune">Usager répété</span><span class="bleu">Livre répété</span></p>
<details>
<summary>Afficher le découpage en trois relations</summary>
<div class="fleche">Séparer les informations et introduire des identifiants</div>
<div class="grille">
<div><strong>Usagers</strong><table><thead><tr><th>id_usager</th><th>Nom</th></tr></thead><tbody><tr><td class="jaune">125</td><td>Alice Martin</td></tr><tr><td>845</td><td>Bob Durand</td></tr></tbody></table></div>
<div><strong>Livres</strong><table><thead><tr><th>id_livre</th><th>Titre</th></tr></thead><tbody><tr><td class="bleu">3</td><td>La disparition</td></tr><tr><td>2</td><td>Histoire des codes secrets</td></tr></tbody></table></div>
</div>
<div class="fleche">Relier les identifiants dans la relation Emprunts</div>
<strong>Emprunts</strong>
<table><thead><tr><th>id_emprunt</th><th>id_usager</th><th>id_livre</th><th>Date</th></tr></thead><tbody>
<tr><td>1</td><td class="jaune">125</td><td class="bleu">3</td><td>14/11</td></tr>
<tr><td>2</td><td class="jaune">125</td><td>2</td><td>14/11</td></tr>
<tr><td>3</td><td>845</td><td class="bleu">3</td><td>28/11</td></tr>
</tbody></table>
<p class="legende">Les identifiants répétés sont utiles : ils établissent les liens sans recopier les noms et titres. Extrait simplifié de la situation initiale.</p>
</details>
</div>

### 2.2. Vocabulaire

Considérons la relation suivante :

**Relation Livres**

| id_livre | titre | auteur | éditeur | année | ISBN |
|---|---|---|---|---|---|
| 1 | Algorithmes, notions de base | Thomas H. Cormen | Dunod | 2013 | 978-2-10-070151-3 |
| 2 | Histoire des codes secrets | Simon Singh | Le Livre de Poche | 1999 | 978-2-253-15097-8 |
| 3 | La disparition | Georges Perec | Gallimard | 1989 | 978-2-07-071523-7 |
| 4 | La loi des séries | Manu Larcenet | Dargaud | 1999 | 978-2-85-815217-9 |

<div class="reflexion" markdown="1">

**Réflexion collective**

En observant la table `Livres` ci-dessus :

- Combien de livres sont représentés ?
- Combien d'informations possède-t-on sur chaque livre ?
- Que représente une ligne ? Une colonne ?
- Quel type de valeur peut-on trouver dans la colonne `année` ?

<details markdown="1">
<summary>Dévoiler la réponse</summary>

La relation complète contient 4 enregistrements (son cardinal) et 6 attributs (son degré). Chaque ligne représente un livre ; chaque colonne représente une caractéristique. L'année appartient au domaine des entiers.

</details>

</div>

<div class="visuel" markdown="0">
<p><strong>Relation Livres — extrait à trois attributs</strong></p>
<table>
<thead><tr><th>id_livre</th><th>Titre</th><th class="bleu">Année</th></tr></thead>
<tbody>
<tr><td>1</td><td>Algorithmes, notions de base</td><td class="bleu">2013</td></tr>
<tr class="vert"><td>2</td><td>Histoire des codes secrets</td><td>1999</td></tr>
<tr><td>3</td><td>La disparition</td><td class="bleu">1989</td></tr>
<tr><td>4</td><td>La loi des séries</td><td class="bleu">1999</td></tr>
</tbody>
</table>
<p class="legende"><span class="vert">Une ligne : enregistrement</span><span class="bleu">Une colonne : attribut</span><span class="violet">Degré de cet extrait : 3 colonnes</span><span class="jaune">Cardinal : 4 lignes</span></p>
<p class="legende">La relation complète possède six attributs ; seuls trois sont représentés ici.</p>
</div>

<div class="rappel" markdown="1">

**Vocabulaire du modèle relationnel**

- Une **relation**, représentée sous la forme d'une table, est un ensemble d'enregistrements partageant les mêmes attributs.

- Un **enregistrement**, également appelé **tuple** ou **n-uplet**, correspond à une ligne de la table.

- Un **attribut** correspond à une colonne de la table. Il représente une caractéristique des enregistrements.

- Le **domaine** d'un attribut est l'ensemble des valeurs que cet attribut peut prendre.

- Le **cardinal** d'une relation correspond au nombre d'enregistrements qu'elle contient.

- Le **degré** d'une relation correspond au nombre d'attributs qu'elle possède.

</div>

Dans notre exemple :

- `Livres` est une relation.
- `titre`, `auteur` et `année` sont des attributs.
- `(3, "La disparition", "Georges Perec", "Gallimard", 1989, "978-2-07-071523-7")` est un enregistrement.
- Le cardinal de la relation est égal à 4.
- Le degré de la relation est égal à 6.

L'ordre des enregistrements n'a pas d'importance dans une relation. Deux enregistrements ne peuvent pas être totalement identiques.

### 2.3. Domaine d'un attribut

<div class="reflexion" markdown="1">

**Réflexion collective**

Pour les attributs suivants, quelles valeurs accepteriez-vous ? Justifiez.

| Attribut | Valeurs proposées |
|---|---|
| année de parution | `2026`, `"inconnue"`, `2026.5` |
| note sur 20 | `15.5`, `25`, `-2` |
| code postal | `"03150"`, `3150` |
| date d'emprunt | `2026-11-14`, `2026-02-31` |

<details markdown="1">
<summary>Dévoiler la réponse</summary>

<div class="visuel" markdown="0">
<table><thead><tr><th>Attribut</th><th class="vert">Valeur admise</th><th class="erreur">Valeur refusée ou représentation inadaptée</th></tr></thead><tbody>
<tr><td>Année (entier)</td><td class="vert">2026</td><td class="erreur">« inconnue », 2026.5</td></tr>
<tr><td>Note (de 0 à 20)</td><td class="vert">15.5</td><td class="erreur">25, -2</td></tr>
<tr><td>Code postal (texte de 5 chiffres)</td><td class="vert">« 03150 »</td><td class="erreur">3150 (entier)</td></tr>
<tr><td>Date valide</td><td class="vert">2026-11-14</td><td class="erreur">2026-02-31</td></tr>
</tbody></table>
</div>
Le domaine ne se résume pas toujours au type : il peut préciser des restrictions supplémentaires.

</details>

</div>

Chaque attribut possède un domaine qui définit les valeurs qu'il est autorisé à prendre.

Les domaines couramment rencontrés sont :

| Domaine | Description | Exemples |
|---|---|---|
| Int | Nombre entier | 12, 2026, -5 |
| Float | Nombre réel | 12.5, 3.14 |
| String | Chaîne de caractères | "Alice", "Paris" |
| Bool | Booléen | True, False |
| Date | Date | 2026-11-14 |

Un domaine peut également imposer des restrictions supplémentaires.

Par exemple, une note scolaire peut appartenir au domaine des nombres réels compris entre 0 et 20.

<div class="attention" markdown="1">

Une donnée composée uniquement de chiffres n'appartient pas nécessairement au domaine `Int`.

Prenons l'exemple du code postal `03150`.

S'il est représenté par un entier, le zéro initial disparaît et la valeur devient `3150`.

Il est donc préférable de représenter les codes postaux, les numéros de téléphone et les ISBN par des chaînes de caractères.

Ces données sont des identifiants et non des quantités sur lesquelles on souhaite effectuer des calculs.

</div>

### 2.4. Schéma d'une relation

Le **schéma d'une relation** décrit sa structure en précisant son nom, ses attributs et leurs domaines.

On peut représenter le schéma de la relation `Livres` de la manière suivante :

**Livres** (id_livre Int, titre String, auteur String, éditeur String, année Int, ISBN String)

<pre class="mermaid">
flowchart LR
    A["Livres : données présentes aujourd'hui"] --> B["Extraire les noms et domaines des attributs"]
    B --> C["Schéma : structure stable de la relation"]
    classDef data fill:#eaf7ee,stroke:#38a169,color:#14532d
    classDef schema fill:#eef6ff,stroke:#3182ce,color:#172554
    class A data
    class B,C schema
</pre>

Le schéma décrit uniquement la structure de la relation et non son contenu.

L'ensemble des schémas des relations d'une base de données constitue son **schéma relationnel**.

<div class="exercice" markdown="1">

### Exercice 1

On considère la relation suivante :

**Usagers**

| id_usager | nom | prenom | email |
|---|---|---|---|
| 125 | Martin | Alice | alice@example.com |
| 845 | Durand | Bob | bob@example.com |
| 129 | Dulac | Pierre | pierre@example.com |

**Q1.** Donner le cardinal et le degré de cette relation.

**Q2.** Donner les différents attributs de cette relation.

**Q3.** Préciser le domaine de chacun des attributs.

**Q4.** Écrire le schéma de cette relation.

</div>

---

## 3. Les clés primaires et étrangères

### 3.1. Clé primaire

<div class="visuel" markdown="0">
<p><strong>Deux personnes portent le même nom et le même prénom</strong></p>
<table><thead><tr><th>Nom</th><th>Prénom</th><th>Classe</th></tr></thead><tbody>
<tr><td class="jaune">Martin</td><td class="jaune">Alice</td><td>TG1</td></tr>
<tr><td>Durand</td><td>Bob</td><td>TG2</td></tr>
<tr><td class="jaune">Martin</td><td class="jaune">Alice</td><td>TG3</td></tr>
</tbody></table>
</div>

<div class="reflexion" markdown="1">

**Réflexion collective**

Alice Martin vient emprunter un livre. Comment savoir de quelle personne il s'agit ?

- Le nom et le prénom sont-ils suffisants ?
- Que se passe-t-il si les deux élèves sont dans la même classe ou sont nés le même jour ?
- Quels identifiants uniques utilisez-vous déjà au quotidien ?

<details markdown="1">
<summary>Dévoiler la réponse</summary>

On peut attribuer à chaque usager un identifiant unique. Exemples : un numéro d'abonné, le numéro INE d'un élève ou un numéro d'inventaire pour un livre.

<div class="visuel" markdown="0">
<table><thead><tr><th class="violet">id_usager</th><th>Nom</th><th>Prénom</th><th>Classe</th></tr></thead><tbody>
<tr><td class="violet">125</td><td>Martin</td><td>Alice</td><td>TG1</td></tr>
<tr><td class="violet">845</td><td>Durand</td><td>Bob</td><td>TG2</td></tr>
<tr><td class="violet">129</td><td>Martin</td><td>Alice</td><td>TG3</td></tr>
</tbody></table><p class="legende">Chaque identifiant distingue une personne, même en cas d'homonymie. Ce tableau est un exemple indépendant de la bibliothèque utilisée ensuite.</p></div>

</details>

</div>

Dans une base de données, il est nécessaire de pouvoir identifier chaque enregistrement de manière unique.

Considérons la relation `Livres`.

Quel attribut pourrait permettre d'identifier un livre sans ambiguïté ?

- Le titre ? Plusieurs livres peuvent posséder le même titre.
- L'auteur ? Un auteur peut avoir écrit plusieurs livres.
- L'éditeur ? Un éditeur publie généralement plusieurs livres.
- L'année ? Plusieurs livres peuvent être publiés la même année.
- L'ISBN ? Il permet d'identifier une édition d'un ouvrage, mais plusieurs exemplaires physiques peuvent posséder le même ISBN.
- L'identifiant `id_livre` ? Il est attribué de manière unique à chaque exemplaire.

Nous choisirons donc l'attribut `id_livre` pour identifier chaque exemplaire de la bibliothèque.

<div class="rappel" markdown="1">

**Clé primaire (Primary Key)**

Une clé primaire est un attribut, ou un ensemble d'attributs, permettant d'identifier de manière unique chaque enregistrement d'une relation.

Une clé primaire :

- doit être unique pour chaque enregistrement ;
- ne peut pas être absente ;
- doit permettre d'identifier un enregistrement sans ambiguïté.

Dans le schéma d'une relation, la clé primaire est généralement soulignée.

</div>

Le schéma de notre relation devient :

**Livres** (<u>id_livre</u> Int, titre String, auteur String, éditeur String, année Int, ISBN String)

Lorsque les données ne possèdent pas naturellement d'attribut permettant d'identifier chaque enregistrement, on crée généralement un identifiant artificiel.

C'est le cas de `id_livre` et de `id_usager`.

<div class="attention" markdown="1">

Le fait qu'un attribut possède des valeurs toutes différentes dans une table à un instant donné ne suffit pas à en faire une bonne clé primaire.

Il faut s'assurer que cette propriété restera vraie lorsque de nouveaux enregistrements seront ajoutés.

</div>

### 3.2. Clé primaire composée

<div class="visuel" markdown="0">
<p><strong>Un bulletin scolaire sous forme de tableau à double entrée</strong></p>
<table><thead><tr><th>Élève</th><th class="bleu">Maths (1)</th><th>NSI (2)</th></tr></thead><tbody><tr><th>Alice (1)</th><td>15</td><td>12</td></tr><tr><th class="jaune">Bob (2)</th><td class="violet">17</td><td>14</td></tr></tbody></table>
<p class="legende">Une note est repérée par l'intersection d'un élève et d'une matière.</p>
</div>

<div class="reflexion" markdown="1">

**Réflexion collective**

- Si l'on connaît seulement l'identifiant 2 de Bob, quelle note doit-on retrouver ?
- Si l'on connaît seulement l'identifiant 1 des mathématiques, quelle note doit-on retrouver ?
- Quelles informations désignent précisément la note 17 ?

<details markdown="1">
<summary>Dévoiler la réponse</summary>

Il faut connaître le couple `(2, 1)`, soit l'élève Bob et la matière Mathématiques. Si chaque élève possède au plus une note par matière, ce couple est unique dans la relation.

<div class="visuel" markdown="0"><table><thead><tr><th class="violet">id_eleve</th><th class="violet">id_matiere</th><th>note</th></tr></thead><tbody><tr><td class="violet">1</td><td class="violet">1</td><td>15</td></tr><tr><td class="violet">1</td><td class="violet">2</td><td>12</td></tr><tr><td class="violet">2</td><td class="violet">1</td><td class="vert">17</td></tr><tr><td class="violet">2</td><td class="violet">2</td><td>14</td></tr></tbody></table><p class="legende">Les deux attributs en violet forment ensemble la clé primaire.</p></div>

</details>

</div>

Une relation ne possède qu'une seule clé primaire.

Cependant, cette clé primaire peut être constituée de plusieurs attributs. On parle alors de **clé primaire composée**.

Prenons l'exemple d'une relation contenant les notes d'élèves dans différentes matières.

| id_eleve | id_matiere | note |
|---|---|---|
| 1 | 1 | 15 |
| 1 | 2 | 12 |
| 2 | 1 | 17 |
| 2 | 2 | 14 |

L'attribut `id_eleve` ne peut pas constituer à lui seul une clé primaire, car un élève possède plusieurs matières.

De même, `id_matiere` ne peut pas constituer à lui seul une clé primaire, car plusieurs élèves suivent une même matière.

En revanche, si chaque élève possède au maximum une note par matière, le couple `(id_eleve, id_matiere)` permet d'identifier chaque enregistrement de manière unique.

Le schéma de la relation est donc :

**Notes** (<u>id_eleve</u> Int, <u>id_matiere</u> Int, note Float)

Les deux attributs soulignés constituent ensemble une seule clé primaire.

### 3.3. Clé étrangère

Revenons à notre exemple de bibliothèque.

Nous disposons désormais de deux relations :

**Livres**

| id_livre | titre | auteur |
|---|---|---|
| 1 | Algorithmes, notions de base | Thomas H. Cormen |
| 2 | Histoire des codes secrets | Simon Singh |
| 3 | La disparition | Georges Perec |
| 4 | La loi des séries | Manu Larcenet |

**Usagers**

| id_usager | nom | prenom |
|---|---|---|
| 125 | Martin | Alice |
| 845 | Durand | Bob |
| 129 | Dulac | Pierre |

Nous souhaitons maintenant enregistrer les emprunts effectués par les usagers.

Plutôt que de recopier toutes les informations concernant les livres et les usagers, nous pouvons utiliser leurs identifiants.

**Emprunts**

| id_emprunt | id_usager | id_livre | date_emprunt |
|---|---|---|---|
| 1 | 125 | 3 | 2026-11-14 |
| 2 | 125 | 2 | 2026-11-14 |
| 3 | 845 | 4 | 2026-11-28 |

Dans cette relation :

- `id_emprunt` identifie chaque emprunt de manière unique.
- `id_usager` permet de retrouver l'usager ayant effectué l'emprunt.
- `id_livre` permet de retrouver le livre emprunté.

Les attributs `id_usager` et `id_livre` permettent ainsi de créer des liens entre les relations.

<div class="reflexion" markdown="1">

**Réflexion collective**

- À partir des seuls identifiants, retrouver le livre et l'usager de l'emprunt 1.
- Quel autre emprunt a effectué Alice ?
- Pourquoi un même `id_usager` apparaît-il plusieurs fois dans la table `Emprunts` ?

<details markdown="1">
<summary>Dévoiler la réponse</summary>

L'emprunt 1 concerne Alice Martin (125) et *La disparition* (3). L'emprunt 2 concerne la même usagère et *Histoire des codes secrets* (2). Un usager peut effectuer plusieurs emprunts : son identifiant sert ici de référence, non d'identifiant unique de l'emprunt.

</details>

</div>

<div class="visuel" markdown="0">
<p><strong>Suivre les clés étrangères : choisir un emprunt</strong></p>
<p class="legende">Sélectionner un emprunt pour voir les identifiants correspondants dans les deux autres relations.</p>
<input type="radio" name="trace-emprunt" id="trace-emprunt-1" checked><label class="trace-choix" for="trace-emprunt-1">Emprunt 1</label>
<input type="radio" name="trace-emprunt" id="trace-emprunt-2"><label class="trace-choix" for="trace-emprunt-2">Emprunt 2</label>
<input type="radio" name="trace-emprunt" id="trace-emprunt-3"><label class="trace-choix" for="trace-emprunt-3">Emprunt 3</label>
<div class="trace-tables">
<strong>Emprunts</strong>
<table><thead><tr><th>id_emprunt</th><th>#id_usager</th><th>#id_livre</th><th>Date</th></tr></thead><tbody>
<tr><td class="trace-e1">1</td><td class="trace-u125">125</td><td class="trace-l3">3</td><td class="trace-e1">2026-11-14</td></tr>
<tr><td class="trace-e2">2</td><td class="trace-u125">125</td><td class="trace-l2">2</td><td class="trace-e2">2026-11-14</td></tr>
<tr><td class="trace-e3">3</td><td class="trace-u845">845</td><td class="trace-l4">4</td><td class="trace-e3">2026-11-28</td></tr>
</tbody></table>
<div class="fleche">Les identifiants renvoient à leurs enregistrements d'origine</div>
<div class="grille">
<div><strong>Usagers</strong><table><thead><tr><th>id_usager</th><th>Usager</th></tr></thead><tbody><tr><td class="trace-u125">125</td><td class="trace-u125">Alice Martin</td></tr><tr><td class="trace-u845">845</td><td class="trace-u845">Bob Durand</td></tr><tr><td>129</td><td>Pierre Dulac</td></tr></tbody></table></div>
<div><strong>Livres</strong><table><thead><tr><th>id_livre</th><th>Titre</th></tr></thead><tbody><tr><td>1</td><td>Algorithmes, notions de base</td></tr><tr><td class="trace-l2">2</td><td class="trace-l2">Histoire des codes secrets</td></tr><tr><td class="trace-l3">3</td><td class="trace-l3">La disparition</td></tr><tr><td class="trace-l4">4</td><td class="trace-l4">La loi des séries</td></tr></tbody></table></div>
</div>
<p class="legende"><span class="violet">Emprunt sélectionné</span><span class="jaune">Lien vers Usagers</span><span class="bleu">Lien vers Livres</span></p>
<p class="trace-resultat resultat-e1">Alice Martin a emprunté <em>La disparition</em> le 14/11/2026.</p>
<p class="trace-resultat resultat-e2">Alice Martin a emprunté <em>Histoire des codes secrets</em> le 14/11/2026.</p>
<p class="trace-resultat resultat-e3">Bob Durand a emprunté <em>La loi des séries</em> le 28/11/2026.</p>
</div>
</div>

<div class="rappel" markdown="1">

**Clé étrangère (Foreign Key)**

Une clé étrangère est un attribut, ou un ensemble d'attributs, faisant référence à une clé d'une autre relation, généralement sa clé primaire.

Elle permet d'établir un lien entre deux relations.

Contrairement à une clé primaire, une clé étrangère peut apparaître plusieurs fois dans une même relation.

Dans ce cours, nous noterons les clés étrangères en les précédant du symbole `#`.

</div>

Le schéma de la relation `Emprunts` est donc :

**Emprunts** (<u>id_emprunt</u> Int, #id_usager Int, #id_livre Int, date_emprunt Date)

### 3.4. Représentation du schéma relationnel

Nous pouvons désormais représenter le schéma relationnel complet de notre bibliothèque.

**Livres** (<u>id_livre</u> Int, titre String, auteur String, éditeur String, année Int, ISBN String)

**Usagers** (<u>id_usager</u> Int, nom String, prenom String, email String)

**Emprunts** (<u>id_emprunt</u> Int, #id_usager Int, #id_livre Int, date_emprunt Date)

On peut également représenter ce schéma sous la forme d'un diagramme relationnel.


<pre class="mermaid">
erDiagram
    LIVRES ||--o{ EMPRUNTS : concerne
    USAGERS ||--o{ EMPRUNTS : effectue

    LIVRES {
        int id_livre PK
        string titre
        string auteur
        string editeur
        int annee
        string ISBN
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
</pre>

Dans cette représentation :

- `PK` signifie Primary Key (clé primaire).
- `FK` signifie Foreign Key (clé étrangère).
- Un usager peut effectuer plusieurs emprunts.
- Un livre peut être concerné par plusieurs emprunts au cours du temps.
- Chaque emprunt concerne un seul usager et un seul livre.

<div class="exercice" markdown="1">

### Exercice 2

À partir des relations précédentes :

**Q1.** Quel livre a été emprunté par Bob Durand ?

**Q2.** Quels livres ont été empruntés par Alice Martin ?

**Q3.** Pourquoi `id_usager` ne peut-il pas être la clé primaire de la relation `Emprunts` ?

**Q4.** Pourquoi `id_livre` ne peut-il pas être la clé primaire de la relation `Emprunts` ?

**Q5.** Pourquoi est-il préférable d'utiliser l'identifiant d'un usager plutôt que son nom dans la relation `Emprunts` ?

</div>

---

## 4. Les contraintes d'intégrité

Une base de données doit garantir la cohérence des informations qu'elle contient.

Pour cela, on définit des règles appelées **contraintes d'intégrité**.

Nous distinguerons trois grandes catégories de contraintes.

<div class="reflexion" markdown="1">

**À vous de jouer le rôle du SGBD**

Pour chaque situation, décider à main levée si l'opération est autorisée ou refusée. Justifier ensuite la réponse. Les situations sont indépendantes : on se place dans l'état initial de la base pour chacune.

**Situation 1.** Attribuer à un livre une année de publication égale à `"inconnue"`.

<details markdown="1">
<summary>Dévoiler la réponse</summary>

**Refusé — contrainte de domaine.** L'année doit être un entier.

</details>

**Situation 2.** Ajouter un usager dont l'identifiant est `125`, déjà attribué à Alice.

<details markdown="1">
<summary>Dévoiler la réponse</summary>

**Refusé — contrainte de relation.** La clé primaire doit être unique.

</details>

**Situation 3.** Enregistrer un emprunt pour l'usager `999`, qui n'existe pas.

<details markdown="1">
<summary>Dévoiler la réponse</summary>

**Refusé — contrainte de référence.** L'usager référencé doit exister.

</details>

**Situation 4.** Enregistrer un nouvel emprunt pour Alice, avec un identifiant d'emprunt inutilisé et un livre existant.

<details markdown="1">
<summary>Dévoiler la réponse</summary>

**Autorisé par ces trois contraintes.** Une clé étrangère peut être répétée. D'éventuelles règles supplémentaires sur la disponibilité du livre ne sont pas modélisées ici.

</details>

**Situation 5.** Inscrire une nouvelle Alice Martin, avec un identifiant inédit.

<details markdown="1">
<summary>Dévoiler la réponse</summary>

**Autorisé.** Le nom et le prénom ne constituent pas la clé primaire. L'identifiant permet de distinguer les deux personnes.

</details>

**Situation 6.** Supprimer l'usager `125` tout en conservant ses emprunts inchangés.

<details markdown="1">
<summary>Dévoiler la réponse</summary>

**Refusé — contrainte de référence.** Ses emprunts pointeraient vers un usager inexistant.

</details>

</div>

### 4.1. Contrainte de domaine

<div class="rappel" markdown="1">

**Contrainte de domaine**

Chaque valeur d'un attribut doit appartenir au domaine défini pour cet attribut.

</div>

Par exemple :

- Une année de publication doit être un entier.
- Une date d'emprunt doit être une date valide.
- Une note sur 20 doit être comprise entre 0 et 20.

Une valeur ne respectant pas le domaine défini doit être refusée lorsque cette contrainte est imposée par le SGBD.

### 4.2. Contrainte de relation

<div class="rappel" markdown="1">

**Contrainte de relation**

Chaque enregistrement d'une relation doit pouvoir être identifié de manière unique.

Cette contrainte est assurée par la clé primaire.

</div>

Considérons la relation suivante :

| id_usager | nom | prenom |
|---|---|---|
| 125 | Martin | Alice |
| 845 | Durand | Bob |
| 125 | Dupont | Thomas |

<div class="visuel" markdown="0">
<table><thead><tr><th>id_usager (clé primaire)</th><th>Usager</th><th>Vérification</th></tr></thead><tbody><tr><td class="erreur">125</td><td>Alice Martin</td><td class="erreur">Identifiant répété</td></tr><tr><td>845</td><td>Bob Durand</td><td class="vert">Identifiant unique</td></tr><tr><td class="erreur">125</td><td>Thomas Dupont</td><td class="erreur">Identifiant répété</td></tr></tbody></table>
</div>

Cette relation ne respecte pas la contrainte de relation.

En effet, deux usagers possèdent la même valeur de clé primaire : `125`.

Il est donc impossible d'identifier un usager de manière unique à partir de cet identifiant.

### 4.3. Contrainte de référence

<div class="rappel" markdown="1">

**Contrainte de référence (ou d'intégrité référentielle)**

Toute valeur renseignée pour une clé étrangère doit correspondre à une valeur existante de la clé référencée dans la relation associée.

Cette contrainte garantit la cohérence des liens entre les relations.

</div>

Considérons la relation suivante :

**Emprunts**

| id_emprunt | id_usager | id_livre | date_emprunt |
|---|---|---|---|
| 1 | 125 | 3 | 2026-11-14 |
| 2 | 125 | 2 | 2026-11-14 |
| 3 | 845 | 4 | 2026-11-28 |
| 4 | 999 | 1 | 2026-12-01 |

<pre class="mermaid">
flowchart LR
    E1["Emprunt 1 : id_usager 125"] --> U1["125 : Alice Martin"]
    E3["Emprunt 3 : id_usager 845"] --> U2["845 : Bob Durand"]
    E4["Emprunt 4 : id_usager 999"] -.-> X["999 : aucun usager correspondant"]
    classDef ok fill:#dcfce7,stroke:#38a169,color:#14532d
    classDef ko fill:#fee2e2,stroke:#dc2626,color:#991b1b
    class U1,U2 ok
    class E4,X ko
</pre>

L'usager possédant l'identifiant `999` n'existe pas dans la relation `Usagers`.

Le dernier enregistrement ne respecte donc pas la contrainte de référence.

Cette contrainte intervient également lors de la suppression ou de la modification d'un enregistrement.

Par exemple, supprimer un usager possédant encore des emprunts pourrait rendre certaines références invalides.

Selon la configuration de la base de données, le SGBD peut notamment :

- refuser la suppression ;
- supprimer automatiquement les enregistrements associés ;
- mettre à jour les références concernées lorsque cela est possible.

<div class="exercice" markdown="1">

### Exercice 3

On considère le schéma relationnel de notre bibliothèque.

Pour chacune des opérations suivantes, indiquer si elle est autorisée ou si elle viole une contrainte d'intégrité. Préciser laquelle.

**Q1.** Ajouter un usager possédant l'identifiant `125`.

**Q2.** Ajouter un livre dont l'année de publication est `"inconnue"`.

**Q3.** Ajouter un emprunt concernant l'usager `999`.

**Q4.** Ajouter un livre possédant le même titre qu'un livre déjà enregistré, mais avec un nouvel identifiant.

**Q5.** Ajouter un nouvel emprunt pour un usager ayant déjà effectué un emprunt, avec un nouvel identifiant d'emprunt et un identifiant de livre existant.

**Q6.** Supprimer l'usager `125` alors que des emprunts lui sont associés, sans modifier ni supprimer ces emprunts.

</div>

---

## 5. Normalisation d'une base de données

Lors de la conception d'une base de données, on cherche à éviter certaines anomalies liées à l'organisation des données.

Cette démarche est appelée **normalisation**.

Nous nous intéresserons principalement à deux principes :

- La limitation de la redondance des données.
- L'atomicité des données.

### 5.1. Redondance des données

Considérons une autre manière de concevoir la relation `Emprunts`.

| id_emprunt | id_usager | nom | prenom | titre | auteur | date_emprunt |
|---|---|---|---|---|---|---|
| 1 | 125 | Martin | Alice | La disparition | Georges Perec | 2026-11-14 |
| 2 | 125 | Martin | Alice | Histoire des codes secrets | Simon Singh | 2026-11-14 |
| 3 | 845 | Durand | Bob | La loi des séries | Manu Larcenet | 2026-11-28 |

<div class="reflexion" markdown="1">

**Réflexion collective**

Alice Martin change de nom et devient Alice Dubois. Imaginez que nous ne modifiions que le premier enregistrement de la table ci-dessus. Que contiendrait la base ?

<details markdown="1">
<summary>Dévoiler la réponse</summary>

<div class="visuel" markdown="0"><p><strong>Après une modification partielle</strong></p><table><thead><tr><th>id_usager</th><th>Nom</th><th>Prénom</th><th>Titre</th></tr></thead><tbody><tr><td>125</td><td class="vert">Dubois</td><td>Alice</td><td>La disparition</td></tr><tr><td>125</td><td class="erreur">Martin</td><td>Alice</td><td>Histoire des codes secrets</td></tr></tbody></table><p class="legende">L'usager 125 possède désormais deux noms contradictoires.</p></div>

Dans le modèle relationnel, le nom n'est stocké qu'une fois dans `Usagers` pour cette personne : il suffit de modifier cet enregistrement.

</details>

</div>

Certaines informations sont présentes plusieurs fois dans la base de données.

Par exemple, le nom et le prénom d'Alice Martin apparaissent dans plusieurs enregistrements.

Cette organisation pose plusieurs problèmes :

- Elle augmente inutilement la quantité de données stockées.
- Elle oblige à modifier plusieurs enregistrements lorsqu'une information change.
- Elle peut entraîner des incohérences si certaines occurrences ne sont pas mises à jour.

Imaginons qu'Alice Martin change de nom.

Si une seule ligne est modifiée, la base de données contiendra alors deux noms différents pour un même usager.

<div class="rappel" markdown="1">

**Redondance des données**

Une donnée est redondante lorsqu'une même information est stockée inutilement à plusieurs endroits dans une base de données.

On cherche à limiter cette redondance en répartissant les informations dans différentes relations et en utilisant des clés étrangères pour les relier.

</div>

Une meilleure organisation de la relation `Emprunts` est donc :

| id_emprunt | id_usager | id_livre | date_emprunt |
|---|---|---|---|
| 1 | 125 | 3 | 2026-11-14 |
| 2 | 125 | 2 | 2026-11-14 |
| 3 | 845 | 4 | 2026-11-28 |

Les informations concernant les usagers sont stockées dans la relation `Usagers` et celles concernant les livres dans la relation `Livres`.

<div class="attention" markdown="1">

La répétition d'une valeur n'est pas nécessairement une redondance problématique.

Par exemple, la répétition de l'identifiant `125` dans la relation `Emprunts` est normale : elle traduit le fait qu'un même usager a effectué plusieurs emprunts.

</div>

<pre class="mermaid">
flowchart TD
    A["Avant : nom d'Alice recopié dans chaque emprunt"] --> B["Changement de nom : plusieurs lignes à modifier"]
    B --> C["Risque : oubli d'une ligne, données incohérentes"]
    D["Après : nom stocké une fois dans Usagers"] --> E["Changement de nom : une seule ligne à modifier"]
    E --> F["Emprunts conserve les références à id_usager 125"]
    classDef bad fill:#fff4df,stroke:#e6a23c,color:#78350f
    classDef good fill:#eaf7ee,stroke:#38a169,color:#14532d
    class A,B,C bad
    class D,E,F good
</pre>

### 5.2. Atomicité des données

Considérons maintenant la relation suivante :

| id_livre | titre | auteurs |
|---|---|---|
| 1 | Algorithmes | Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, Clifford Stein |
| 2 | Histoire des codes secrets | Simon Singh |
| 3 | La disparition | Georges Perec |

<div class="reflexion" markdown="1">

**Réflexion collective**

On souhaite retrouver les livres écrits par Cormen.

```python
auteurs = "Cormen, Leiserson, Rivest, Stein"
print(auteurs == "Cormen")
```

- Quel résultat affiche ce programme ? Pourquoi ?
- Comment modifier le nom d'un seul auteur sans manipuler une liste ou une chaîne composée ?
- Comment représenter un livre écrit par plusieurs auteurs ? Et un auteur qui a écrit plusieurs livres ?

<details markdown="1">
<summary>Dévoiler la réponse</summary>

Le programme affiche `False`, car les deux chaînes ne sont pas égales. Il est préférable de représenter les auteurs indépendamment puis d'enregistrer séparément les associations entre auteurs et livres.

</details>

</div>

<pre class="mermaid">
flowchart LR
    subgraph livres[Livres]
        L1[Algorithmes]
        L2[Harry Potter 1]
        L3[Harry Potter 4]
    end
    subgraph auteurs[Auteurs]
        A1[Cormen]
        A2[Leiserson]
        A3[Rivest]
        A4[Stein]
        A5[Rowling]
    end
    L1 --- A1
    L1 --- A2
    L1 --- A3
    L1 --- A4
    L2 --- A5
    L3 --- A5
    classDef book fill:#eef6ff,stroke:#3182ce,color:#172554
    classDef author fill:#eaf7ee,stroke:#38a169,color:#14532d
    class L1,L2,L3 book
    class A1,A2,A3,A4,A5 author
</pre>

*Illustration complémentaire : les titres de Harry Potter sont ajoutés uniquement pour montrer qu'un auteur peut également être associé à plusieurs livres.*

L'attribut `auteurs` peut contenir plusieurs auteurs pour un même livre.

Cette organisation rend certaines opérations plus complexes :

- Rechercher tous les livres écrits par un auteur.
- Modifier le nom d'un auteur.
- Ajouter ou supprimer un auteur associé à un livre.

<div class="rappel" markdown="1">

**Atomicité des données**

Dans une relation, chaque attribut doit contenir une seule valeur considérée comme indivisible pour les besoins de la base de données.

On évite notamment de stocker des listes de valeurs dans un même attribut.

</div>

Pour résoudre ce problème, nous allons créer deux nouvelles relations.

**Auteurs (extrait)**

| id_auteur | nom | prenom |
|---|---|---|
| 1 | Cormen | Thomas H. |
| 2 | Leiserson | Charles E. |
| 3 | Rivest | Ronald L. |
| 4 | Stein | Clifford |
| 5 | Singh | Simon |
| 6 | Perec | Georges |

**Auteur_de (extrait)**

| id_auteur | id_livre |
|---|---|
| 1 | 1 |
| 2 | 1 |
| 3 | 1 |
| 4 | 1 |
| 5 | 2 |
| 6 | 3 |

La relation `Auteur_de` permet d'associer les auteurs à leurs ouvrages.

Un auteur peut avoir écrit plusieurs livres et un livre peut avoir été écrit par plusieurs auteurs.

On parle d'une association **plusieurs-à-plusieurs**.

<pre class="mermaid">
erDiagram
    LIVRES ||--o{ AUTEUR_DE : concerne
    AUTEURS ||--o{ AUTEUR_DE : ecrit
    LIVRES {
        int id_livre PK
        string titre
    }
    AUTEUR_DE {
        int id_livre PK, FK
        int id_auteur PK, FK
    }
    AUTEURS {
        int id_auteur PK
        string nom
    }
</pre>

Chaque lien du graphe précédent devient un enregistrement de la relation intermédiaire `Auteur_de`.

Le schéma des nouvelles relations est :

**Auteurs** (<u>id_auteur</u> Int, nom String, prenom String)

**Auteur_de** (<u>#id_auteur</u> Int, <u>#id_livre</u> Int)

Dans la relation `Auteur_de`, les deux attributs sont à la fois :

- des clés étrangères vers leurs relations respectives ;
- les constituants d'une clé primaire composée.

L'attribut `auteur` peut désormais être supprimé de la relation `Livres`.

### 5.3. Schéma relationnel final

Après ces modifications, nous obtenons le schéma relationnel suivant :

**Livres** (<u>id_livre</u> Int, titre String, éditeur String, année Int, ISBN String)

**Usagers** (<u>id_usager</u> Int, nom String, prenom String, email String)

**Emprunts** (<u>id_emprunt</u> Int, #id_usager Int, #id_livre Int, date_emprunt Date)

**Auteurs** (<u>id_auteur</u> Int, nom String, prenom String)

**Auteur_de** (<u>#id_auteur</u> Int, <u>#id_livre</u> Int)

<pre class="mermaid">
erDiagram
    USAGERS ||--o{ EMPRUNTS : effectue
    LIVRES ||--o{ EMPRUNTS : concerne
    LIVRES ||--o{ AUTEUR_DE : possede
    AUTEURS ||--o{ AUTEUR_DE : ecrit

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

    LIVRES {
        int id_livre PK
        string titre
        string editeur
        int annee
        string ISBN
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

---

## 6. Concevoir une base de données relationnelle

<pre class="mermaid">
flowchart TD
    A[Identifier les catégories d'informations] --> B[Créer les relations et choisir leurs attributs]
    B --> C[Définir les domaines]
    C --> D[Choisir les clés primaires]
    D --> E[Relier les relations par des clés étrangères]
    E --> F[Vérifier les contraintes et la normalisation]
    F --> G{Le modèle est-il cohérent ?}
    G -->|Oui| H[Schéma relationnel final]
    G -->|Non| B
    classDef final fill:#eaf7ee,stroke:#38a169,color:#14532d
    class H final
</pre>

<div class="methode" markdown="1">

**Méthode de modélisation d'une base de données**

Pour concevoir une base de données relationnelle :

1. Identifier les différentes catégories d'informations à représenter.
2. Regrouper ces informations dans des relations.
3. Déterminer les attributs de chaque relation.
4. Choisir le domaine de chaque attribut.
5. Définir une clé primaire pour chaque relation.
6. Identifier les liens entre les relations et définir les clés étrangères.
7. Vérifier les contraintes d'intégrité.
8. Vérifier l'atomicité des données et limiter leur redondance.

</div>

---

## 7. Exercices d'application

<div class="exercice" markdown="1">

### Exercice 4 – Location de véhicules

Une entreprise de location de véhicules utilise les relations suivantes.

**Agences**

| id_agence | ville | departement |
|---|---|---|
| 1 | Poitiers | 86 |
| 2 | La Rochelle | 17 |
| 3 | Angoulême | 16 |
| 4 | Cognac | 16 |

**Voitures**

| id_voiture | marque | modele | kilometrage | couleur | id_agence |
|---|---|---|---|---|---|
| 1 | Renault | Clio | 12000 | Rouge | 2 |
| 2 | Peugeot | 206 | 22000 | Noir | 3 |
| 3 | Toyota | Yaris | 33500 | Rouge | 3 |

**Q1.** Donner le cardinal et le degré de chacune des relations.

**Q2.** Identifier les clés primaires et les clés étrangères.

**Q3.** Donner le schéma de chacune des relations.

**Q4.** Peut-on ajouter l'enregistrement `(2, "Rochefort", "17")` à la relation `Agences` ? Justifier.

**Q5.** Peut-on ajouter une voiture dont l'attribut `id_agence` vaut `5` ? Justifier.

**Q6.** Dans quelle ville se trouve la Toyota Yaris ?

**Q7.** Pourquoi ne stocke-t-on pas directement le nom de la ville dans la relation `Voitures` ?

</div>

<div class="exercice" markdown="1">

### Exercice 5 – Annuaire téléphonique

On souhaite modéliser un annuaire téléphonique dans lequel chaque personne est caractérisée par son nom, son prénom et son numéro de téléphone.

**Q1.** Proposer un schéma relationnel en précisant la clé primaire et les domaines des attributs.

**Q2.** Pourquoi le nom d'une personne ne constitue-t-il pas une bonne clé primaire ?

**Q3.** Pourquoi est-il préférable de représenter un numéro de téléphone par une chaîne de caractères ?

On souhaite désormais permettre à chaque personne de posséder plusieurs numéros de téléphone.

**Q4.** Expliquer pourquoi stocker une liste de numéros dans un attribut n'est pas une solution satisfaisante.

**Q5.** Proposer une nouvelle modélisation respectant le principe d'atomicité des données.

</div>

<div class="exercice" markdown="1">

### Exercice 6 – Bulletin scolaire

On souhaite créer une base de données permettant de gérer les bulletins scolaires d'un lycée.

Cette base de données doit permettre de représenter :

- Des élèves possédant un identifiant unique, leur INE, un nom et un prénom.
- Des matières possédant un identifiant unique et un intitulé.
- Au maximum une note sur 20 par élève et par matière.

**Q1.** Identifier les différentes relations nécessaires.

**Q2.** Déterminer les attributs de chacune des relations ainsi que leurs domaines.

**Q3.** Identifier les clés primaires et les clés étrangères.

**Q4.** Donner le schéma relationnel complet de la base de données.

**Q5.** Peupler chacune des relations avec quelques enregistrements.

**Q6.** Quelle contrainte permet d'empêcher l'enregistrement d'une note égale à 25 ?

**Q7.** Quelle contrainte permet d'empêcher l'attribution d'une note à un élève inexistant ?

**Q8.** Quelle contrainte permet d'empêcher l'attribution de deux notes à un même élève dans une même matière ?

</div>

<div class="exercice" markdown="1">

### Exercice 7 – Le Tour de France

On souhaite créer une base de données permettant d'enregistrer les résultats du Tour de France.

Les informations que l'on souhaite stocker sont les suivantes :

- Les équipes, identifiées par un code unique et possédant un nom.
- Les coureurs, identifiés par leur numéro de dossard, possédant un nom, un prénom et appartenant à une équipe.
- Les étapes, identifiées par leur numéro, possédant une ville de départ, une ville d'arrivée et une distance en kilomètres.
- Le temps réalisé par chaque coureur lors de chaque étape.

Un coureur ne peut posséder qu'un seul temps par étape.

**Q1.** Identifier les quatre relations nécessaires.

**Q2.** Donner les attributs et les domaines de chacune des relations.

**Q3.** Identifier les clés primaires et les clés étrangères.

**Q4.** Justifier l'utilisation d'une clé primaire composée dans la relation contenant les temps réalisés.

**Q5.** Écrire le schéma relationnel complet de la base de données.

**Q6.** Construire le diagramme relationnel correspondant.

</div>

---

## 8. Bilan du chapitre

| Notion | Définition |
|---|---|
| Relation | Ensemble d'enregistrements partageant les mêmes attributs. |
| Enregistrement | Ligne d'une relation, également appelée tuple. |
| Attribut | Caractéristique d'un enregistrement. |
| Domaine | Ensemble des valeurs autorisées pour un attribut. |
| Cardinal | Nombre d'enregistrements d'une relation. |
| Degré | Nombre d'attributs d'une relation. |
| Schéma relationnel | Description de l'ensemble des relations d'une base de données. |
| Clé primaire | Identifiant unique d'un enregistrement. |
| Clé étrangère | Référence vers une clé d'une autre relation. |
| Contrainte de domaine | Respect du domaine des attributs. |
| Contrainte de relation | Identification unique des enregistrements. |
| Contrainte de référence | Cohérence des liens entre les relations. |
| Redondance | Répétition inutile d'une même information. |
| Atomicité | Présence d'une seule valeur par attribut pour chaque enregistrement. |

<div class="rappel" markdown="1">

**Capacités attendues**

À l'issue de ce chapitre, vous devez être capables de :

- Identifier les concepts du modèle relationnel.
- Déterminer le cardinal et le degré d'une relation.
- Identifier les clés primaires et étrangères.
- Identifier les violations des contraintes d'intégrité.
- Repérer les problèmes de redondance et d'atomicité.
- Lire et interpréter un schéma relationnel.
- Proposer une modélisation relationnelle à partir d'une situation concrète.

</div>
