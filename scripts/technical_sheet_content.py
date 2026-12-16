"""Editorial additions for the E5 dossiers. Examples are not execution records."""
DATA = {
3: {
 'architecture': [
 "Le modèle produit ne se limite pas à une seule table. Une information affichée dans Odoo peut appartenir au modèle principal, provenir d’une relation ou être calculée. L’analyse doit donc partir du besoin métier, puis retrouver le stockage et le type de chaque donnée.",
 "Une clé primaire identifie un enregistrement dans une base donnée. Une clé étrangère pointe vers un autre enregistrement. Deux bases peuvent attribuer le même nombre à des objets différents : l’égalité des identifiants ne prouve pas l’équivalence des objets.",
 "Le tableau de correspondance doit relier le champ source, son sens, le champ cible et la règle de transformation. Une relation exige en plus de connaître la table référencée et la manière dont son identifiant sera retrouvé après migration.",
 "Le schéma constitue une aide à la décision sur l’ordre de reprise. Il ne prouve ni le transfert effectif des données, ni l’intégrité du résultat. Les dépendances repérées autour de product_template ont préparé les étapes d’automatisation décrites dans la mission suivante."
 ],
 'rows': [('Champ source','Sens métier à vérifier'),('Champ cible','Équivalent dans la version retenue'),('Type','Texte, nombre, booléen ou relation'),('Relation','Table référencée et clé correspondante'),('Transformation','Règle ou décision à documenter')],
 'flow':['Champ métier','Table / type / clé','Relation et dépendance','Correspondance cible','Ordre de reprise'],
 'extra': [
 "L’étude a commencé avec Odoo 17 comme destination. Le choix ultérieur d’Odoo 19 n’efface pas les relevés initiaux : les correspondances établies pour la première cible doivent être réexaminées pour la seconde.",
 "Le journal du 28 janvier rapporte une demande de compléter les clés et relations. Ce retour explique pourquoi une simple liste de noms n’était pas un livrable suffisant. La correction portait sur la profondeur de l’analyse et non seulement sur la présentation du tableau.",
 "Le travail manuel a permis de comprendre les données mais sa répétition était peu efficace. Le passage à n8n intervient dans la mise en œuvre ultérieure : il ne faut pas attribuer aux journées d’analyse de janvier des automatisations développées en mars et avril.",
 "Le schéma doit rester lisible pour un autre intervenant. Un nom de table sans explication ne permet pas de décider comment migrer les données ; il faut pouvoir suivre une relation et comprendre pourquoi elle impose une étape préalable."
 ],
 'evidence': [
 ('schema_tableau_odoo.png','Schéma de synthèse','Représentation générée des relations ; document explicatif, pas une capture de test.'),
 ('mission3_schema_freeform_3.png','Schéma personnel — partie 1','Capture du schéma Freeform fourni par le candidat. Les relations illustrent le repérage effectué.'),
 ('mission3_schema_freeform_2.png','Schéma personnel — partie 2','Deuxième partie du schéma personnel, conservée dans l’ordre demandé.')
 ],
 'checks': [('Correspondance des champs','Comparer sens et type, pas seulement le nom','Analyse consignée dans le journal'),('Clés étrangères','Identifier la table et l’enregistrement référencés','Complément demandé le 28/01'),('Ordre de reprise','Placer les objets référencés avant leurs dépendants','Préparation documentée'),('Intégrité de la base migrée','Rechercher relations orphelines et incohérences','Non démontrée par les seuls schémas')],
 'code': "SELECT column_name, data_type, is_nullable\nFROM information_schema.columns\nWHERE table_schema = 'public'\n  AND table_name = 'product_template'\nORDER BY ordinal_position;",
 'code_notes': ["Exemple pédagogique en lecture seule : interroger le catalogue PostgreSQL pour obtenir les colonnes d’une table. Cette requête n’a pas été exécutée pour produire ce dossier.",
 "Le filtre sur le schéma évite de mélanger des objets homonymes. Le filtre sur la table limite le résultat au modèle étudié. ordinal_position conserve l’ordre déclaré des colonnes.",
 "Le résultat ne fournit pas toutes les règles métier Odoo. Un champ calculé, une relation ou un libellé visible peut nécessiter l’examen du modèle applicatif. La requête complète l’analyse mais ne la remplace pas."],
 'risks': [('Champ homonyme','Sens différent entre versions','Faire valider la correspondance'),('Identifiant recopié','Mauvaise association','Préparer un mapping explicite'),('Table oubliée','Dépendance manquante','Relire le schéma et l’ordre'),('Changement de cible','Analyse devenue partiellement obsolète','Réviser les correspondances pour Odoo 19')],
 'sources':['Journal docker/readme.md : entrées du 21 au 30 janvier 2026.','Schémas Freeform et schéma de synthèse du portfolio.']
},
4: {
 'architecture': [
 "La chaîne associe une base source Odoo 12, une base cible et des workflows n8n. Les traitements de relations s’appuient sur les tables de mapping pour retrouver les nouveaux identifiants au lieu de forcer ceux de l’ancienne base.",
 "Les images sont traitées par des scripts Python distincts. Le code local des contacts lit les données et le mapping, encode les fichiers puis appelle l’interface applicative pour mettre à jour le champ image de l’objet cible.",
 "La séparation de la base n8n et de la base Odoo, consignée le 9 avril, répond à un besoin de test : une restauration de la cible ne doit pas détruire l’état de l’outil d’orchestration.",
 "Les traitements dits locaux doivent être adaptés avant usage sur un autre environnement. Le nom du workflow n’est pas une garantie de cible correcte : il faut vérifier les connexions effectivement sélectionnées et l’accès autorisé aux données."
 ],
 'rows':[('Source','Odoo 12 et fichiers associés'),('Orchestration','Workflows n8n'),('Correspondances','Tables ancien ID / nouvel ID'),('Destination','Odoo 19 après changement de cible'),('Images','Scripts Python distincts')],
 'flow':['Source et contrôles','Objets de référence','Création sans liens','Mapping et relations','Images / contrôles'],
 'extra': [
 "Un transfert techniquement exécuté peut être fonctionnellement incorrect. Le 2 avril, le journal décrit un premier transfert produit réussi avec les identifiants d’origine ; ce résultat n’était pas acceptable pour la méthode retenue.",
 "La séparation des contacts en deux passages est une réponse à une dépendance : créer d’abord les objets, puis rétablir les liens parents. Le second passage doit exploiter les identifiants cibles et non ceux de la source.",
 "Le journal mentionne des problèmes de syntaxe d’expressions et de sélection de colonnes dans n8n. La piste d’exécuter manuellement des requêtes dans Adminer reste décrite comme une idée envisagée ; elle n’est pas présentée comme une procédure finale testée.",
 "Les écritures comptables et les taxes demandent des contrôles métier. La présence d’une ligne dans la base ne prouve ni le bon taux, ni la bonne affectation du vendeur, ni l’équilibre d’une facture. Les corrections de septembre sont distinguées du premier travail de mars-avril."
 ],
 'evidence':[
 ('mission4_scripts_python_migration.png','Extrait de scripts de migration','Capture documentaire anonymisée ; le nom historique Odoo17 dans un script ne suffit pas à identifier sa cible actuelle.'),
 ('mission4_stack_n8n.png','Environnement n8n','Configuration de stack présentée dans le portfolio, avec secrets masqués.')
 ],
 'checks':[('Images produits et contacts','Image visible sur la bonne fiche','Scripts déclarés testés le 10/04'),('Correspondance des ID','Objet cible correspondant à la source','Contrôle à refaire à chaque cible'),('Liens parents','Contact rattaché à la bonne société','Traitement en deux passages documenté'),('Taxes et équilibre','Taux correct et écritures équilibrées','Contrôles prévus, pas tous attestés ici')],
 'code': "pour chaque objet source :\n    lire la correspondance ancien_id -> nouvel_id\n    si la correspondance manque :\n        enregistrer une anomalie et ignorer la mise a jour\n    sinon :\n        convertir les donnees au format attendu\n        mettre a jour l'objet cible\n        enregistrer le resultat du traitement",
 'code_notes':["Pseudo-code explicatif, pas une copie exécutable ni une preuve de test. Il illustre la séparation entre repérage de l’objet et écriture des valeurs.",
 "Le mapping est consulté avant l’écriture : une image ne doit pas être associée à un contact seulement parce que son numéro ressemble à celui de la source.",
 "Le script local utilise notamment psycopg2, requests et base64. Les connexions et mots de passe ne sont pas publiés. Les erreurs d’API doivent être remontées plutôt que comptées comme des transferts réussis."],
 'risks':[('Mauvais credential','Écriture sur la mauvaise base','Vérifier source et cible'),('Mapping absent','Relation ou image incorrecte','Arrêter ou consigner une anomalie'),('Relance non maîtrisée','Doublons ou mises à jour inutiles','Tester la reprise sur une copie'),('Base restaurée','État de mapping périmé','Réaligner l’état de la migration')],
 'sources':['Journal docker/readme.md : du 04/03 au 24/04/2026, puis correction du 15/09/2026.','outils/README.md : état des workflows et points de contrôle.','Scripts locaux mig_photo : migration des images produits et contacts.']
},
5: {
 'architecture': [
 "Le navigateur contacte un point d’entrée HTTPS géré par Apache. Le reverse proxy relaie la requête vers le service Odoo. L’application interroge PostgreSQL pour les données structurées et utilise un espace de données pour les fichiers associés.",
 "Docker Compose décrit le service applicatif et ses montages. Un répertoire de configuration permet de fournir les paramètres d’Odoo ; un autre contient les modules additionnels. Le volume de données évite de confondre le conteneur remplaçable avec les données à conserver.",
 "Le premier déploiement concernait Odoo 17. Odoo 19 a ensuite été retenu parce que mon collègue préférait la version plus récente. Les preuves anciennes sont gardées avec leur version d’origine : elles ne sont pas renommées pour simuler un déploiement 19.",
 "Le relevé du 24 novembre décrit l’environnement observé à cette date : VM KVM, Ubuntu 25.04, 4 vCPU, environ 3,7 Gio de RAM et disque virtuel de 80 Gio. Il ne permet pas de reconstituer le matériel exact disponible lors du déploiement initial."
 ],
 'rows':[('Accès utilisateur','Navigateur et HTTPS'),('Entrée web','Apache et certificat'),('Application','Odoo dans Docker'),('Données structurées','PostgreSQL'),('Données fichiers','Volume Odoo / filestore')],
 'flow':['Navigateur','HTTPS / Apache','Odoo 19 / Docker','PostgreSQL','Données et filestore'],
 'extra': [
 "Les services ont des responsabilités différentes. Une page inaccessible peut provenir du nom de domaine, du certificat, du reverse proxy, de l’application ou de la base. Modifier tous les composants à la fois compliquerait le diagnostic.",
 "La procédure historique mélange certains noms de comptes et comporte des exemples hérités. Elle ne doit pas être copiée telle quelle sur un nouveau serveur. Les paramètres doivent être adaptés et relus avant exécution.",
 "Le stockage persistant n’est pas une sauvegarde. Il protège les données contre le simple remplacement d’un conteneur, mais pas contre une suppression, une corruption ou une panne de l’hôte.",
 "Les droits d’accès et l’exposition réseau doivent être maîtrisés. Un port visible dans Compose n’est pas automatiquement privé ; l’évaluation de son exposition exige de regarder les adresses d’écoute et le filtrage effectif."
 ],
 'evidence':[
 ('mission6_docker_compose_redacted.png','Service Odoo 19 dans Compose','Capture de configuration anonymisée du nouvel environnement. Les valeurs cachées ne sont pas reconstituées.'),
 ('mission6_odoo_conf_redacted.png','Configuration applicative Odoo 19','Paramètres applicatifs et secrets masqués. Une configuration ne démontre pas à elle seule une connexion réussie.')
 ],
 'checks':[('Accès HTTPS','Page Odoo accessible','Confirmé par le candidat'),('Connexion Odoo','Authentification et application utilisable','Confirmé par le candidat'),('Persistance après redémarrage','Données conservées','Non attestée'),('Renouvellement TLS','Simulation de renouvellement réussie','Commande prévue, résultat non confirmé')],
 'code': "# Exemples de diagnostic, non executes pour ce dossier\ndocker ps\ndocker compose config --quiet\napache2ctl configtest\nsystemctl status apache2 --no-pager\npg_isready",
 'code_notes':["docker ps situe les conteneurs actifs. La validation Compose vérifie la cohérence du fichier fourni, pas le fonctionnement complet d’Odoo. Utiliser le répertoire et la version de Compose adaptés.",
 "apache2ctl configtest contrôle la syntaxe Apache ; un résultat correct ne valide ni le certificat, ni l’accès à la base. systemctl fournit l’état du service.",
 "pg_isready sert à examiner la disponibilité d’un serveur PostgreSQL selon ses paramètres de connexion. Il ne remplace pas un test applicatif complet. Les commandes peuvent nécessiter des droits ; aucune exécution sur le serveur n’est réalisée ici."],
 'risks':[('Conteneur arrêté','Application indisponible','Consulter état et journaux'),('Base inaccessible','Erreur applicative','Contrôler service, accès et droits'),('Disque plein','Écritures ou sauvegardes en échec','Surveiller capacité et rétention'),('Certificat expiré','Alerte HTTPS','Vérifier dates et renouvellement')],
 'sources':['Procédures locales de préparation de stack et d’installation ERP.','Captures anonymisées Compose et odoo.conf pour Odoo 19.','Confirmation du candidat : accès HTTPS et connexion Odoo fonctionnels.','Relevé Termius du 24/11/2026 : caractéristiques observées, non historiques.']
},
8: {
 'architecture': [
 "L’administration distante passe par SSH. Le service d’écoute, l’authentification et les règles réseau constituent des niveaux différents : rendre un port accessible n’autorise pas tous les comptes à ouvrir une session.",
 "La procédure décrit un socket systemd. Avec l’activation par socket, la configuration du service SSH seule ne suffit pas toujours à expliquer le port réellement écouté ; l’état effectif doit être examiné après modification.",
 "UFW organise le filtrage sur l’hôte. L’accès d’administration doit être autorisé avant activation pour ne pas fermer la seule session disponible. Les accès applicatifs doivent eux aussi être conservés.",
 "La création de comptes et les règles SSH servent à distinguer les utilisateurs autorisés. Le rôle d’administration implique des droits importants : les commandes, les secrets et la trace des changements doivent rester sous contrôle."
 ],
 'rows':[('Transport','SSH'),('Écoute','ssh.socket / systemd selon configuration'),('Comptes','Utilisateurs et droits d’administration'),('Filtrage','UFW'),('Service à préserver','Accès Odoo')],
 'flow':['Poste administrateur','Filtrage hôte','Écoute SSH','Compte autorisé','Session d’administration'],
 'extra': [
 "Le changement de port a été documenté, mais il ne constitue pas un chiffrement supplémentaire ni une preuve de durcissement complet. Il peut réduire certaines tentatives non ciblées sans remplacer une authentification adaptée.",
 "La documentation historique contient une trace de refus sur le port standard et une ouverture sur le port retenu, avec quelques lignes contradictoires. Le dossier sépare donc ce document de la vérification personnellement confirmée : SSH et Odoo restaient accessibles après configuration.",
 "Les règles UFW photographiées à l’époque comportent encore des autorisations relatives au port standard. Une règle autorisant un port ne prouve pas qu’un service y écoute ; inversement un service arrêté ne prouve pas que le filtrage bloque le port.",
 "Le relevé de novembre signalait un système non supporté et un disque presque plein. Ce sont des points de vigilance à cette date, pas une preuve que leur correction a été réalisée. Ce dossier ne prétend pas effectuer un audit actuel du serveur."
 ],
 'evidence':[
 ('mission8_securisation_serveur.png','Procédure SSH anonymisée','Extrait documentaire présentant le changement d’écoute. Les adresses sont masquées.'),
 ('mission6_docker_compose_redacted.png','Contexte applicatif à préserver','Configuration Odoo 19 associée au serveur ; elle n’est pas une preuve de règle UFW ni de test SSH.')
 ],
 'checks':[('Nouvelle session SSH','Administration toujours possible','Confirmé par le candidat'),('Accès Odoo','Application accessible après filtrage','Confirmé par le candidat'),('Compte interdit','Connexion refusée','Résultat complet non attesté'),('Ports non nécessaires','Exposition conforme au besoin','Audit de filtrage non joint')],
 'code': "# Diagnostic seulement : ne change aucune regle\nsystemctl status ssh.socket --no-pager\nsystemctl status ssh --no-pager\nss -ltn\n# Selon les droits disponibles :\nsudo ufw status verbose\nsudo sshd -t",
 'code_notes':["L’état du socket et du service permet de comprendre qui gère l’écoute. ss donne les sockets TCP en écoute ; il ne valide pas les comptes autorisés.",
 "ufw status verbose décrit les règles chargées. Le résultat doit être rapproché des besoins, des interfaces et des accès réellement exposés.",
 "sshd -t valide une configuration sans relancer le service. Ces exemples ne sont pas un compte rendu d’exécution. Aucune modification du pare-feu, de l’authentification ou du serveur n’est faite pour générer le dossier."],
 'risks':[('Activation trop tôt','Perte de session distante','Garder une session et un accès de secours'),('Compte trop privilégié','Impact accru d’une compromission','Limiter et revoir les droits'),('Écoute incohérente','SSH inaccessible après changement','Contrôler socket et service'),('Système ancien','Correctifs indisponibles','Planifier une mise à niveau testée')],
 'sources':['Procédure locale securisation.md, dont trace datée du 30/04/2026.','Confirmation du candidat sur le maintien des accès SSH et Odoo.','Relevé ponctuel du 24/11/2026 ; état actuel non réaudité.']
},
9: {
 'architecture': [
 "PostgreSQL conserve les données applicatives. Adminer est une interface d’administration : ce n’est ni le moteur de base de données ni une sauvegarde. L’application et l’administrateur peuvent utiliser des comptes différents avec des droits distincts.",
 "La migration ajoute des tables intermédiaires et des tables de correspondance. Ces objets techniques ont aussi un propriétaire et des permissions ; leur présence peut modifier les conditions d’une sauvegarde.",
 "Le filestore Odoo contient des fichiers associés aux enregistrements. Une copie de la base seule ne suffit donc pas à garantir la disponibilité des images et documents. Le lien entre base et fichiers doit être conservé.",
 "La base n8n a été séparée de la cible Odoo afin de pouvoir restaurer celle-ci pendant les essais sans supprimer l’environnement de l’outil de migration. Cela ne supprime pas le besoin de contrôler l’état des mappings après restauration."
 ],
 'rows':[('Application','Odoo'),('Moteur','PostgreSQL'),('Administration','Adminer et comptes autorisés'),('Objets techniques','Tables mig_ et mappings'),('Sauvegarde','Base et filestore, autres fichiers séparés')],
 'flow':['Compte autorisé','Adminer / application','PostgreSQL','Tables et permissions','Sauvegarde base + fichiers'],
 'extra': [
 "La sauvegarde du 30 octobre avait été bloquée par des droits sur une table de mapping. Le journal rapporte une correction et un test ayant produit une archive. Le point technique est la cohérence des permissions sur tous les objets inclus dans la sauvegarde.",
 "Une archive créée ne prouve pas qu’elle est restaurable, complète ou adaptée à un besoin de reprise. Le candidat ne dispose pas ici d’un résultat de restauration attesté.",
 "L’interface Adminer présentée dans le portfolio est une page d’accès. Le sélecteur y affiche une valeur par défaut qui n’est pas une preuve de session PostgreSQL active ; le dossier l’indique pour éviter de surinterpréter la capture.",
 "Les procédures historiques donnent parfois des privilèges très étendus. Leur présence dans un document ne signifie pas qu’ils constituent une bonne politique de sécurité. Les privilèges nécessaires doivent être définis selon le rôle réel de chaque compte."
 ],
 'evidence':[
 ('mission9_adminer_postgresql.png','Configuration documentaire Adminer','Extrait de stack associé à l’administration. Une configuration n’atteste pas une connexion réussie.'),
 ('visuel_adminer_local.png','Page d’accès Adminer','Écran de connexion ; ce n’est pas une capture de tables PostgreSQL ouvertes ni une preuve de sauvegarde.')
 ],
 'checks':[('Cible de connexion','Bonne base et bon serveur','À vérifier avant chaque opération'),('Sauvegarde du 30/10','Archive générée après correction des droits','Réussite consignée dans le journal'),('Présence du filestore','Documents et images inclus selon la procédure','Contenu décrit dans le README'),('Restauration','Application restaurée et utilisable','Aucun résultat attesté')],
 'code': "-- Exemples SQL de lecture : pas de modification\nSELECT current_database(), current_user;\n\nSELECT table_schema, table_name\nFROM information_schema.tables\nWHERE table_schema = 'public'\nORDER BY table_name;",
 'code_notes':["La première requête permet de vérifier dans quelle base et avec quel rôle on travaille. Ce contrôle doit précéder une opération à risque.",
 "La deuxième liste les tables visibles dans le schéma public. Sa sortie dépend aussi des droits du compte ; une table non visible n’est pas nécessairement absente du serveur.",
 "Ces requêtes sont des exemples pédagogiques non exécutés pour ce document. Elles n’affichent pas de données clients et ne réalisent ni export, ni correction de droits, ni sauvegarde."],
 'risks':[('Mauvaise base','Modification du mauvais environnement','Contrôler base et compte'),('Droits incomplets','Échec de sauvegarde','Identifier les objets concernés'),('Archive partielle','Documents manquants après reprise','Conserver base et filestore cohérents'),('Pas de restauration testée','Reprise incertaine','Prévoir un essai isolé autorisé')],
 'sources':['outils/README.md : section Sauvegardes de préproduction.','Journal docker/readme.md : séparation des bases le 09/04 et sauvegarde le 30/10/2026.','Captures documentaires Adminer du portfolio.']
},
12: {
 'architecture': [
 "Le réseau physique relie les équipements actifs aux prises et aux points d’accès. Le panneau de brassage termine les liaisons fixes ; les cordons permettent leur raccordement aux ports des switchs. Le rangement ne change pas à lui seul la configuration logique du réseau.",
 "La mission porte sur le repérage, le débrassage, le rebrassage, l’organisation des baies et l’étiquetage. Les bornes Wi-Fi font partie du périmètre indiqué, mais la nature exacte des opérations radio n’est pas renseignée.",
 "Aucun modèle d’équipement, nombre de ports ou plan d’adressage n’a été confirmé. Le dossier ne déduit donc pas de VLAN, de routage, de puissance PoE ou de type de câble à partir des seules photographies.",
 "L’intervention a duré environ dix heures, de 13 h à 23 h sur une journée. La date et le site client exact ne sont pas renseignés. Les locaux de travail indiqués pour le serveur ne sont pas attribués automatiquement à cette intervention terrain."
 ],
 'rows':[('Équipement actif','Switch : raccordement des liaisons'),('Brassage','Panneaux et cordons RJ45'),('Organisation','Baies et cheminement des câbles'),('Repérage','Identification des ports et étiquettes'),('Sans preuve technique','VLAN, adressage, réglages Wi-Fi')],
 'flow':['Prise / équipement','Liaison fixe','Panneau de brassage','Cordon RJ45','Port de switch'],
 'extra':[
 "La première difficulté d’un rebrassage est de conserver la correspondance des liaisons. Une apparence plus propre ne garantit pas que les mêmes équipements sont raccordés aux bons ports.",
 "Le repérage précède le déplacement des cordons. Les étiquettes doivent permettre de retrouver les deux extrémités d’une liaison ; leur contenu précis doit rester cohérent avec la documentation interne et ne pas être publié sans contrôle.",
 "Les photos montrent un contraste visuel entre les ensembles de cordons désorganisés et le rangement des panneaux et faisceaux. Elles ne montrent pas les journaux des switchs ni un test depuis un poste.",
 "Le candidat a indiqué ne pas avoir réalisé les tests de connectivité après intervention. Le dossier ne lui attribue donc pas de validation des postes, des liens, du Wi-Fi ou d’une recette réseau."
 ],
 'evidence':[
 ('mission12_baie_3512.jpg','Avant intervention — vue des baies','Photographie fournie par le candidat ; observation du câblage, pas un relevé de configuration.'),
 ('mission12_baie_3514.jpg','Après réorganisation — face avant','Photographie fournie : panneaux et cordons rangés. La connectivité ne peut pas être déduite de l’image.'),
 ('mission12_baie_3515.jpg','Organisation des faisceaux','Photographie fournie : cheminement et regroupement. Pas de certification électrique attachée à cette vue.'),
 ('mission12_baie_3516.jpg','Cheminement à l’arrière','Les câbles et équipements sont visibles ; aucune adresse ou correspondance logique n’est reconstituée.'),
 ('mission12_baie_3517.jpg','Détail du câblage initial','Autre vue du câblage avant réorganisation, utile pour expliquer le besoin de repérage.')
 ],
 'checks':[('Repérage et rangement','Connexions identifiables et baie réorganisée','Réalisation décrite et photographiée'),('Lien physique','Lien actif sur port attendu','Non testé par le candidat'),('Poste rebranché','Accès au service attendu','Non testé par le candidat'),('Borne Wi-Fi','Association et accès réseau','Non testé par le candidat')],
 'code': "Exemple de fiche de reperage, sans donnees du site :\nBaie : [reference interne]\nPanneau / port : [reference]\nPrise ou equipement : [reference]\nSwitch / port : [reference]\nAncien raccordement : [a relever]\nNouveau raccordement : [a relever]\nControle final : [resultat reel ou non realise]",
 'code_notes':["Ce modèle de repérage est proposé pour documenter une prochaine intervention. Il ne reconstitue pas le tableau exact utilisé sur le site et n’atteste pas de tests supplémentaires.",
 "L’identification du port doit être suffisamment précise pour éviter une ambiguïté entre deux panneaux ou deux switchs. Le repère d’une baie seul ne suffit pas.",
 "Aucun langage de programmation n’a été utilisé pour le rebrassage. Ce dossier n’invente pas de commandes CLI sur les switchs ou de configuration Wi-Fi."],
 'risks':[('Cordon mal réaffecté','Poste isolé ou mauvais rattachement','Conserver les correspondances'),('Cordon sous contrainte','Maintenance difficile ou liaison fragile','Revoir le cheminement'),('Étiquette ambiguë','Diagnostic ultérieur ralenti','Uniformiser les repères'),('Recette absente','Fonctionnement non confirmé','Organiser les contrôles autorisés')],
 'sources':['Descriptions et durée confirmées par le candidat dans la conversation.','Cinq photographies des baies fournies par le candidat.','Aucune date terrain ni configuration des équipements retrouvée dans le journal.']
}
}
