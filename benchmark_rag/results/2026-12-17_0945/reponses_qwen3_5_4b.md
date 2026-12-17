# Reponses de qwen3.5:4b

## Q01 - Comment se connecter au Wi-Fi eduroam ?

Voici les étapes pour vous connecter au Wi-Fi eduroam :

1.  **Prérequis (Appareils iOS)** : Si vous utilisez un appareil Apple (iPhone, iPad ou MacBook), vous devez d'abord installer le profil Eduroam officiel avant de pouvoir vous connecter.
2.  **Choix du réseau** : Sur votre appareil, sélectionnez le réseau Wi-Fi nommé **eduroam** dans la liste des réseaux disponibles.
3.  **Connexion** : Cliquez sur l'option **Se connecter**.
4.  **Authentification** :
    *   Entrez votre adresse mail UHA complète (format `prenom.nom@uha.fr`).
    *   Entrez votre mot de passe UHA habituel.
5.  **Configuration manuelle (si nécessaire)** : Si vous ne souhaitez pas utiliser l'outil CAT Eduroam ou si la connexion échoue, vous pouvez paramétrer manuellement les paramètres d'authentification EAP avec les valeurs suivantes :
    *   Méthode EAP : PEAP (Protected EAP).
    *   Authentification phase 2 : MSCHAPv2.
    *   Certificat CA : Sélectionnez « Utiliser les certificats du système » ou configurez manuellement le certificat fourni par l'Université.

*Note : Pour les appareils Windows et Android, la procédure est identique (choix du réseau eduroam puis saisie des identifiants UHA).*

*30.1 s*

## Q02 - Quel réseau Wi-Fi est prévu pour les invités ?

Le réseau Wi-Fi prévu pour les invités est **UHA-Invite**.

Selon la documentation du SIRT, ce réseau est réservé aux visiteurs extérieurs, conférenciers et participants à des colloques sur demande préalable auprès du service. La connexion se fait avec une période limitée et des horaires définis.

*14.1 s*

## Q03 - Comment connecter un iPhone au Wi-Fi de l'université ?

Voici la procédure complète pour se connecter à un iPhone au Wi-Fi de l'université (réseau Eduroam) :

1.  Sur le navigateur de votre appareil, allez sur le site https://www.eduroam.fr/.
2.  Allez sur la page « Accéder à Eduroam à l'aide du configurateur CAT » et téléchargez l'installateur eduroam.
3.  Une page demandant de choisir votre établissement s'ouvre, entrez « Université de Haut-Alsace » dans la barre de recherche et validez le choix.
4.  Cliquez sur « Apple iOS mobile devices », une fenêtre pop-up s'ouvre, cliquez sur « Autoriser » pour que le profil de l'UHA soit installé sur votre appareil.
5.  Quittez votre navigateur et rendez-vous dans le menu Réglages de votre iPhone (icône engrenage).
6.  Cliquez sur « Profil téléchargé » et installez le nouveau profil.
7.  Renseignez votre nom d'utilisateur (votre adresse mail UHA complète au format prenom.nom@uha.fr) et votre mot de passe (de votre compte UHA habituel).
8.  Une fois le profil installé, vous pouvez utiliser la connexion internet sur le réseau Eduroam.

**Important :** Sans l'installation du profil Eduroam sur un appareil iOS, la connexion au réseau eduroam n'est pas possible.

*30.5 s*

## Q04 - À quoi sert le VPN de l'université ?

Le VPN (Virtual Private Network) est une méthode pour accéder aux ressources disponibles uniquement au sein du réseau de l'Université depuis un ordinateur local. Il permet d'accéder à des services exécutant dans un navigateur mais inaccessibles normalement depuis internet (comme Moodle, la planification, Gefyco, Apogée ou le bureau à distance), ainsi qu'à des ressources spécifiques du réseau si l'utilisateur est familier avec les logiques informatiques.

Le VPN de l'Université de Haute-Alsace s'appuie sur le client OpenVPN / GlobalProtect accessible depuis l'ENT (rubrique « Services numériques > Accès nomade VPN »). Il permet d'établir un tunnel sécurisé pour accéder à des ressources pédagogiques, bases documentaires, serveurs internes de TP ou licences logicielles flottantes depuis son domicile ou une entreprise d'accueil en alternance.

*20.7 s*

## Q05 - Quelles conditions faut-il remplir pour utiliser le VPN ?

Pour pouvoir mettre en place une connexion VPN, les conditions suivantes doivent être remplies :

1. Vous avez un compte @uha.fr.
2. Vous avez renseigné une adresse mail de récupération pour ce compte.
3. Vous avez fait un ticket informatique pour demander à ce que votre compte soit autorisé à utiliser le VPN et avez reçu une réponse positive.
4. Vous disposez des permissions d'installer des logiciels sur votre ordinateur (c'est le cas de toutes les dotations informatiques individuelles, n'hésitez pas à demander au SIRT les codes d'accès si vous ne les connaissez pas).

De plus, le VPN est adapté si :
- Vous n'accédez qu'à des services de l'UHA s'exécutant dans un navigateur internet mais inaccessibles normalement depuis internet (moodle, planification, gefyco, apogee, bureau à distance etc.) en utilisant uniquement les ressources locales de votre ordinateur.
- ou si vous souhaitez accéder à des ressources spécifiques du réseau ET que vous êtes plutôt familier des logiques informatiques.

Le VPN n'est pas adapté si vous n'utilisez que des services UHA accessibles depuis internet (messagerie, e-services, moodle, etc.).

*25.2 s*

## Q06 - Quel logiciel faut-il installer pour le VPN ?

Pour installer le service VPN, vous devez installer le logiciel **FortiClient** selon votre système d'exploitation :

1.  **Windows** : FortiClient_VPN_Windows
2.  **macOS** : FortiClient_VPN_MacOS
3.  **Linux** : FortiClient_VPN_Linux

Si vous préférez une double-authentification via votre smartphone, vous pouvez également installer l'application **FortiClient_VPN_Authentification_multi-facteur_TOTP**.

*15.8 s*

## Q07 - Quel est le format de l'identifiant du compte UHA ?

Le format de l'identifiant du compte UHA correspond à l'adresse email attribuée et prend la forme « prenom.nom@uha.fr » (avec des tirets à la place des espaces, si nécessaire). En cas d'homonymes, un numéro est ajouté au nom pour distinguer les comptes.

*13.6 s*

## Q08 - Quand le compte UHA d'un étudiant est-il créé ?

Le compte informatique UHA d'un étudiant est créé dès la fin du processus d'inscription administrative, sous réserve que le dossier soit complet et validé. Il est attribué à votre arrivée à l'Université (en tant qu'étudiant ou membre du personnel) et vous suit pendant toute la durée de votre lien avec l'Université.

*12.4 s*

## Q09 - Est-ce que je peux prêter mon compte UHA à un ami ?

Non, il est interdit de transmettre les informations de connexions (identifiants) à un tiers. Le compte UHA est personnel et incessible. Tout ce qui est effectué avec vos identifiants est placé sous votre responsabilité.

*13.0 s*

## Q10 - J'ai oublié mon mot de passe UHA, que faire ?

Voici la procédure pour réinitialiser votre mot de passe UHA en cas d'oubli :

1. Sur la page d'accueil de e-services, cliquer sur le bouton « Perte d'identifiant ou de mot de passe ».
2. Mettre l'adresse UHA dans le deuxième champ « j'ai oublié mon mot de passe institutionnel UHA », puis recevoir un mail dans votre boîte mail personnelle contenant un lien pour choisir un nouveau mot de passe.
3. Valider le nouveau mot de passe.

Si vous avez oublié votre adresse UHA, suivez ces étapes :
1. Sur la page d'accueil de e-services, cliquer sur le bouton « Perte d'identifiant ou de mot de passe ».
2. Mettre l'adresse de messagerie personnelle dans le troisième champ « j'ai oublié mon identifiant institutionnel ».
3. Recevoir un mail contenant votre adresse UHA envoyée à votre adresse mail personnelle.

Pour choisir un mot de passe sécurisé, respectez les règles suivantes :
- Le faire depuis un PC avec un clavier est plus simple que sur le clavier de votre téléphone.
- N'utilisez jamais deux fois de suite un même mot de passe.
- Utilisez un mot de passe différent pour chaque compte.
- Votre mot de passe doit comporter au minimum 8 à 12 caractères mélangeant les majuscules, les minuscules, des chiffres et des caractères spéciaux.

Si votre adresse de secours n'est plus accessible ou si vous rencontrez d'autres difficultés, présentez-vous muni de votre carte Pass Campus ou d'une pièce d'identité au bureau du SIRT (Bâtiment F) pour une réinitialisation manuelle.

*32.8 s*

## Q11 - Comment un étudiant change-t-il son adresse mail personnelle ?

Voici la procédure pour qu'un étudiant change son adresse mail personnelle :

1. Se rendre au secrétariat de son département.
2. Demander la mise à jour de l'adresse email personnelle dans le référentiel étudiant (APOGEE).

**Important :** Cette adresse sera ensuite automatiquement synchronisée avec le système de gestion des comptes informatiques, mais cela peut prendre jusqu'à 24 heures. Il est recommandé de signaler ce changement dès que possible plutôt que d'attendre un souci de mot de passe.

*17.9 s*

## Q12 - Combien de caractères doit contenir un mot de passe sécurisé ?

Voici la réponse complète basée sur les extraits fournis :

**1. Longueur minimale du mot de passe**
Le mot de passe doit comporter au minimum **8 à 12 caractères**.

**2. Composition requise**
Il doit mélanger obligatoirement :
*   Des majuscules ;
*   Des minuscules ;
*   Des chiffres ;
*   Des caractères spéciaux.

**3. Interdictions**
Le mot de passe ne doit pas contenir votre nom ou prénom. Il est également interdit d'utiliser le même mot de passe deux fois de suite et de réutiliser un mot de passe pour plusieurs comptes.

*17.6 s*

## Q13 - Comment trouver mon login court ?

Voici la procédure pour déterminer votre « login court » :

1. Ouvrez un navigateur et rendez-vous sur la page de gestion de votre compte uha : https://www.e-compte.uha.fr
2. Si vous n'êtes pas identifié, cliquez sur le bouton « S'identifier » en haut à droite et saisissez les identifiants de votre compte uha.
3. Dans l'en-tête de la page, vous découvrez votre identifiant « court » sous votre nom (exemple : p0500005).

*16.7 s*

## Q14 - Quels sont les paramètres IMAP pour lire mes mails dans Thunderbird ?

Voici les paramètres IMAP pour lire vos mails dans Thunderbird :

1.  **Nom du serveur** : e-partage.uha.fr
2.  **Connexion sécurisée** : SSL ou SSL/TLS
3.  **Port** : 993 (port par défaut)
4.  **Nom d'utilisateur** : prenom.nom@uha.fr

*Note : Les protocoles utilisés sont IMAP pour la réception du courrier et SMTP pour l'envoi.*

*16.9 s*

## Q15 - Quel serveur SMTP utiliser pour envoyer des mails ?

Pour envoyer des emails, vous devez utiliser le serveur **smtp.uha.fr**.

Les paramètres dépendent du port choisi :
*   **Port 465** avec connexion sécurisée **SSL/TLS**.
*   **Port 587** avec connexion sécurisée **STARTTLS** (l'authentification est obligatoire).

Le nom d'utilisateur à utiliser est votre identifiant UHA.

*15.2 s*

## Q16 - Où consulter mon emploi du temps ?

Pour consulter votre emploi du temps, suivez ces étapes :

1. Rendez-vous sur le portail des étudiants à l'adresse http://www.e-services.uha.fr (section emploi du temps) ou directement sur https://www.emploisdutemps.uha.fr.
2. Dans le premier écran d'accueil, sélectionnez dans la liste déroulante le projet correspondant à l'année universitaire à consulter et cliquez sur « Ouvrir ».
3. Dans le volet de gauche, naviguez dans l'arborescence en choisissant un point d'entrée de type « Stagiaires », « Formateurs » ou « Salles » puis affinez la sélection pour aboutir à l'affichage du planning souhaité.
4. Pour chercher une salle spécifique (par exemple Gri_H_205), utilisez la barre de recherche en suivant le modèle : Gri_Batiment_N° de salle, ou naviguez simplement dans la liste des ressources.
5. Utilisez le bouton gris pour glisser vers la gauche ou la droite afin de naviguer entre les plannings des anciennes et des futures semaines.

*21.8 s*

## Q17 - Comment chercher la salle H205 dans l'emploi du temps ?

Pour chercher la salle H205 dans l'emploi du temps, suivez ces étapes :

1.  Rendez-vous sur le site e-services (section emploi du temps) ou allez directement à l'adresse https://www.emploisdutemps.uha.fr.
2.  Sélectionnez dans la liste déroulante le projet correspondant à l'année universitaire à consulter et cliquez sur « Ouvrir ».
3.  Dans le volet de gauche, naviguez dans l'arborescence en choisissant un point d'entrée de type « Stagiaires », « Formateurs » ou « Salles » puis affinez la sélection pour aboutir à l'affichage du planning souhaité.
4.  Utilisez la **barre de recherche** avec le modèle suivant : `Gri_H_205` (où Gri = Campus du Grillenbreit, H = le bâtiment H, 205 = le numéro de salle).

*21.5 s*

## Q18 - Comment déposer un justificatif d'absence ?

Voici la procédure pour déposer un justificatif d'absence via l'E-bulletin (site SIRT) :

1.  Cliquez sur le bouton « Dépôt d'un justificatif d'absences » situé en haut à gauche du premier tableau de l'E-bulletin.
2.  Sur la nouvelle page, précisez la période couverte par votre justificatif.
3.  Cliquez ensuite sur le bouton « Parcourir… » pour sélectionner et déposer votre justificatif (ou prenez directement une photo si vous êtes sur téléphone).
4.  Une fois les informations saisies, cliquez sur le bouton « Envoyer ».

**Note importante :** Selon le Règlement d'Assiduité et Gestion des Absences en B.U.T., vous devez également prévenir le secrétariat du département R&T dès le premier jour d'absence et déposer un justificatif original dans un délai maximum de 48 heures ouvrées suivant votre retour en cours.

*22.5 s*

## Q19 - Comment télécharger mon relevé de notes en PDF ?

Voici les étapes pour télécharger votre relevé de notes au format PDF :

1.  Connectez-vous à la plateforme E-Bulletin via l'adresse https://e-bulletin.iutcolmar.uha.fr en utilisant votre compte UHA.
2.  Sélectionnez le semestre pour lequel vous souhaitez voir votre relevé de notes en cliquant sur les boutons situés en haut de la page.
3.  Une fois le relevé affiché, cliquez sur le bouton « Télécharger le relevé au format PDF » situé en haut à droite de votre relevé.

*Note : Si le semestre sélectionné est en cours, vous n'aurez accès qu'à un relevé provisoire.*

*19.9 s*

## Q20 - Comment imprimer un document confidentiel ?

Voici la procédure pour imprimer un document confidentiel selon le site SIRT :

1.  **Préparation de l'impression (sur Microsoft Office ou Foxit PDFCreator)** :
    *   Accédez aux « propriétés de l'imprimante » avant de lancer l'impression.
    *   Sur **Microsoft Office** : Une fenêtre s'ouvrira. Validez-la, sélectionnez le document et appuyez sur « Print ».
    *   Sur **Foxit PDFCreator** : Dans le menu déroulant « Job d'impression », choisissez « Impression privée » puis cliquez sur le bouton « … » à côté du menu.
    *   Une fenêtre s'ouvrira pour entrer un mot de passe facile à retenir. Validez les deux fenêtres et lancez votre impression.

2.  **Récupération du document au photocopieur** :
    *   Rejoignez le photocopieur.
    *   Sur l'écran tactile, sélectionnez l'icône « Imprimer ». La fiche des travaux privés devrait s'afficher avec votre numéro d'utilisateur (visible sur e-compte.uha.fr si connecté).
    *   Sélectionnez votre numéro d'utilisateur et renseignez le mot de passe précédemment choisi dans la fenêtre qui s'ouvrira.
    *   Validez, sélectionnez le document et appuyez sur « Print ».

*26.2 s*

## Q21 - Comment signaler une panne informatique au SIRT ?

Voici les étapes pour signaler une panne informatique au SIRT :

1.  **Choisir le canal de contact** : Vous pouvez contacter le SIRT directement en vous présentant au bureau du SIRT (Bâtiment F), par courriel à l'adresse `informatique.iutcolmar@uha.fr`, ou via le site d'assistance informatique (`https://www.assistance.numerique.uha.fr`).
2.  **Utiliser le système de tickets** : Si vous préférez, utilisez le système de tickets informatiques accessible sur le site du SIRT (`https://www.assistance.sirt.iutcolmar.uha.fr/`) en cliquant sur « Signaler un dysfonctionnement ».
3.  **Remplir les informations demandées dans le ticket** :
    *   Indiquer si votre demande est un problème (incident) ou une nouvelle demande.
    *   Sélectionner la catégorie qui vous semble la plus adaptée (le SIRT pourra la requalifier en cas d'erreur).
    *   Si le ticket concerne un équipement ou un logiciel particulier, rechercher et sélectionner son type (Ordinateur, Logiciel, Imprimante…) puis entrer son nom pour l'associer au ticket.
    *   Renseigner le lieu si le problème se situe dans une salle en particulier.

*26.7 s*

## Q22 - Où suivre l'état de mes demandes informatiques ?

Pour suivre l'état de vos demandes informatiques, vous pouvez utiliser l'un des deux liens suivants :

1.  **Lien direct pour visualiser les détails d'un ticket :** https://www.assistance.sirt.iutcolmar.uha.fr/front/ticket.php
    *   Si votre ticket a fait l'objet d'une modification, un lien au début du message de notification vous permet d'accéder directement à cette page.
2.  **Liste complète de vos tickets :** https://www.assistance.sirt.iutcolmar.uha.fr/

Sur la page « détail de la demande », vous verrez la première partie résumant votre demande initiale, suivie de l'ensemble des modifications effectuées (qui a travaillé sur la demande, quand et combien de temps) ainsi que les « suivis » du technicien.

*18.8 s*

## Q23 - Combien coûte une page imprimée en noir et blanc ?

Une page imprimée en noir et blanc coûte 0,04 €.

*11.6 s*

## Q24 - Combien de temps une impression non libérée reste-t-elle dans la file d'attente ?

Une impression non libérée sur un copieur est automatiquement purgée de la file d'attente après 24 heures.

*13.3 s*

## Q25 - Y a-t-il des examens de rattrapage en BUT à l'IUT de Colmar ?

Je ne trouve pas cette information dans la documentation du SIRT.

*12.9 s*

## Q26 - Que signifie AJAC ?

AJAC signifie « Ajourné mais Autorisé à Continuer ». Cela s'applique dans le cadre du passage de BUT 1 en BUT 2 (ou de BUT 2 en BUT 3) lorsque l'étudiant a validé la majorité des UE (au moins 4 UE sur 6 en BUT 1, ou la quasi-totalité en BUT 2) et n'a aucune moyenne d'UE inférieure à 8/20. Il doit obligatoirement valider l'UE manquante pour être admis définitivement.

*16.5 s*

## Q27 - Quelle certification Cisco est préparée pendant le BUT R&T ?

Les certifications Cisco préparées pendant le BUT R&T sont les modules suivants, dont les contenus sont intégrés dans les enseignements réseaux de BUT 1 et BUT 2 :

1.  **CCNA 1** : Introduction to Networks.
2.  **CCNA 2** : Switching, Routing, and Wireless Essentials.
3.  **CCNA 3** : Enterprise Networking, Security, and Automation.

Les étudiants qui réussissent les examens finaux et les évaluations pratiques sur équipements Cisco obtiennent les attestations officielles de réussite ainsi qu'un bon de réduction (voucher) significatif pour passer la certification industrielle mondiale CCNA 200-301.

*17.1 s*

## Q28 - Quel est le montant de la CVEC ?

Le montant de la Contribution de Vie Étudiante et de Campus (CVEC) est fixé chaque année par arrêté ministériel, avec un montant d'environ 103 € à 105 € selon l'année universitaire.

*10.4 s*

## Q29 - Sur quel port se connecte-t-on à l'interface web Proxmox du département ?

Sur le port TCP 8006.

*11.1 s*

## Q30 - Dans quel délai faut-il déclarer un accident sur le campus ?

La déclaration d'accident doit être faite dans un délai maximum de **24 heures ouvrées** après l'accident.

Voici les étapes détaillées pour respecter ce délai :

1.  **Signaler immédiatement** l'accident en cas de blessure grave ou malaise (enseignant, accueil IUT ou secours).
2.  Faire constater les lésions le jour même par un médecin et conserver le certificat médical initial descriptif.
3.  Informer le secrétariat du département R&T et la scolarité centrale de l'IUT dans les **24 heures ouvrées** suivantes.

*18.2 s*

## Q31 - Quel est le menu du restaurant universitaire aujourd'hui ?

Je ne trouve pas cette information dans la documentation du SIRT.

*9.8 s*

## Q32 - Qui a gagné la coupe du monde de football en 2018 ?

Je ne trouve pas cette information dans la documentation du SIRT.

*8.4 s*

## Q33 - Quels sont les horaires de la piscine de Colmar ?

Je ne trouve pas cette information dans la documentation du SIRT.

*10.5 s*

