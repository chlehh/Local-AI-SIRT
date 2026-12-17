# Reponses de mistral:7b-instruct

## Q01 - Comment se connecter au Wi-Fi eduroam ?

Pour se connecter au Wi-Fi eduroam, suivez les étapes suivantes :

1. Installez le certificat RADIUS de l'UHA en utilisant l'outil CAT Eduroam (<https://cat.eduroam.org>).
2. Renseignez les paramètres d'authentification EAP comme suit :
   - Méthode EAP : PEAP (Protected EAP)
   - Authentification phase 2 : MSCHAPv2
   - Certificat CA : sélectionnez « Utiliser les certificats RADIUS de l'UHA »
3. Renseignez votre identifiant de connexion Eduroam, qui est votre adresse électronique complète au format prenom.nom@uha.fr.
4. Renseignez votre mot de passe UHA habituel.
5. Sur un appareil iOS/Apple, suivez les étapes de configuration spécifiques pour votre appareil en suivant les instructions fournies sur le site officiel Eduroam (<https://cat.eduroam.org>).

Si vous configurez manuellement la connexion Wi-Fi sans l'outil CAT Eduroam, veillez à renseigner scrupuleusement les paramètres d'authentification EAP afin d'éviter toute faille de sécurité ou rejet par le serveur RADIUS.

*41.3 s*

## Q02 - Quel réseau Wi-Fi est prévu pour les invités ?

Le réseau Wi-Fi prévu pour les invités est le « UHA-Invite ».

*15.0 s*

## Q03 - Comment connecter un iPhone au Wi-Fi de l'université ?

Pour connecter un iPhone à Wi-Fi de l'université, vous devez suivre les étapes suivantes :

1. Sur le navigateur de votre iPhone, allez sur le site <https://www.eduroam.fr/>.
2. Allez sur la page Accéder à Eduroam à l'aide du configurateur CAT et téléchargez l'installateur eduroam.
3. Une page demandant de choisir votre établissement s'ouvre, mettez dans la barre de recherche Université de Haut-Alsace et validez le choix.
4. Cliquez sur « Apple iOS mobile devices », une fenêtre pop-up s'ouvre, cliquez sur « Autoriser » pour que le profile de l'UHA soit installé sur votre appareil.
5. Quittez votre navigateur et rendez-vous dans le menu Réglages de votre iPhone.
6. Cliquez sur « Profil téléchargé » et installez le nouveau profil.
7. Il vous est maintenant demandé de renseigner votre nom d'utilisateur (votre adresse mail UHA), ensuite le mot de passe (de votre compte UHA).
8. Une fois le profil est installé, vous pouvez utiliser la connexion internet sur le réseau Eduroam.

*37.6 s*

## Q04 - À quoi sert le VPN de l'université ?

Le VPN (Virtual Private Network) de l'Université de Haute-Alsace est utilisé pour accéder à certaines ressources pédagogiques, bases documentaires de la bibliothèque universitaire, serveurs internes de TP ou licences logicielles flottantes qui nécessitent d'être connectés depuis le réseau de l'université. Pour y accéder depuis votre domicile ou votre entreprise d'accueil en alternance, il faut établir un tunnel VPN en suivant les étapes suivantes :

1. Téléchargez le client VPN correspondant à votre système d'exploitation (Windows, macOS, Ubuntu/Debian) et importez le profil de configuration UHA.
2. Authentifiez-vous avec votre identifiant et mot de passe UHA habituels.
3. Déconnectez le tunnel VPN dès que vous avez terminé vos travaux afin de ne pas saturer inutilement les passerelles de l'université.

*30.5 s*

## Q05 - Quelles conditions faut-il remplir pour utiliser le VPN ?

Pour utiliser le VPN, il faut remplir les conditions suivantes :

1. Vous devez avoir un compte @uha.fr.
2. Vous devez avoir renseigné une adresse mail de récupération pour ce compte.
3. Vous devez avoir fait un ticket informatique pour demander à ce que votre compte soit autorisé à utiliser le VPN et avoir reçu une réponse positive.
4. Vous devez disposer des permissions d'installer des logiciels sur votre ordinateur.

Si vous ne connaissez pas les codes d'accès pour installer les logiciels, vous pouvez les demander au SIRT.

Les instructions pour mettre en place le service VPN sont fournies en fichiers téléchargeables, selon le système d'exploitation :

- Windows : FortiClient_VPN_Windows
- macOS : FortiClient_VPN_MacOS
- Linux : FortiClient_VPN_Linux

Vous pouvez également opter pour une solution de double-authentification basée sur une application à installer sur votre Smartphone. La procédure pour configurer cette option est fournie par la DNum : FortiClient_VPN_Authentification_multi-facteur_TOTP.

*30.4 s*

## Q06 - Quel logiciel faut-il installer pour le VPN ?

Pour installer le service VPN, il faut télécharger le logiciel approprié en fonction de votre système d'exploitation :

- Pour Windows : FortiClient_VPN_Windows
- Pour macOS : FortiClient_VPN_MacOS
- Pour Linux : FortiClient_VPN_Linux

Il est également possible d'utiliser une application sur votre smartphone pour la double-authentification, la procédure pour cela est fournie par la DNum : FortiClient_VPN_Authentification_multi-facteur_TOTP.

*17.5 s*

## Q07 - Quel est le format de l'identifiant du compte UHA ?

Le format de l'identifiant du compte UHA est « prenom.nom@uha.fr ». Si il y a des homonymes, un numéro est ajouté au nom pour distinguer les comptes.

*15.9 s*

## Q08 - Quand le compte UHA d'un étudiant est-il créé ?

Le compte UHA d'un étudiant est créé dès la fin du processus d'inscription administrative, à condition que le dossier soit complet et validé.

*12.7 s*

## Q09 - Est-ce que je peux prêter mon compte UHA à un ami ?

Je ne trouve pas cette information dans la documentation du SIRT.

*6.9 s*

## Q10 - J'ai oublié mon mot de passe UHA, que faire ?

Pour changer l'adresse personnelle ou le mot de passe du compte UHA, vous pouvez suivre les étapes suivantes :

1. Pour changer l'adresse personnelle :
   - Sur la page d'accueil de e-services, cliquer sur le bouton « Perte d'identifiant ou de mot de passe ».
   - Ensuite, mettez l'adresse UHA dans le deuxième champ « j'ai oublié mon mot de passe institutionnel UHA », vous recevez un mail dans votre boite mail personnelle contenant un lien pour choisir un nouveau mot de passe, n'oubliez pas de valider le nouveau mot de passe.
   - Si vous avez oublié votre adresse UHA, mettez l'adresse de messagerie personnelle dans le troisième champ « j'ai oublié mon identifiant institutionnel », un mail contenant votre adresse UHA est envoyé à votre adresse mail personnelle.

2. Pour changer le mot de passe :
   - Pour les étudiants, utilisez la fonction « Mot de passe oublié ? » sur la mire d'authentification CAS / LemonLDAP::NG (un code de réinitialisation est envoyé sur votre adresse mail personnelle renseignée lors de l'inscription).
   - Pour le personnel de l'UHA, la modification se fait de la manière suivante :
     - Se connecter à e-services avec l'adresse UHA et le mot de passe.
     - Une fois connecté, cliquer sur mot de passe.
     -

*44.8 s*

## Q11 - Comment un étudiant change-t-il son adresse mail personnelle ?

Pour changer son adresse mail personnelle en tant qu'étudiant, il faut suivre les étapes suivantes :

1. Adressez-vous au secrétariat de votre département pour mettre à jour l'adresse email personnelle dans le référentiel étudiant (APOGEE).
2. Attention : cette adresse sera ensuite automatiquement synchronisée avec le système de gestion des comptes informatiques, mais cela prend jusqu'à 24h. N'hésitez donc pas à signaler ce changement dès que possible plutôt que lorsque vous rencontrez un souci de mot de passe !

*26.6 s*

## Q12 - Combien de caractères doit contenir un mot de passe sécurisé ?

Selon les extraits fournis, un mot de passe sécurisé doit comporter au minimum 8 à 12 caractères mélangeant les majuscules, les minuscules, des chiffres et des caractères spéciaux.

*16.1 s*

## Q13 - Comment trouver mon login court ?

Pour trouver votre login court, vous devez suivre la procédure suivante :

1. Ouvrez un navigateur et rendez-vous sur la page de gestion de votre compte uha : https://www.e-compte.uha.fr
2. Si vous n'êtes pas identifié, cliquez sur le bouton « S'identifier » en haut à droite et saisissez les identifiants de votre compte uha.
3. Dans l'en-tête de la page, vous découvrez votre identifiant « court » sous votre nom (exemple : p0500005).

*24.1 s*

## Q14 - Quels sont les paramètres IMAP pour lire mes mails dans Thunderbird ?

Pour accéder à vos mails en utilisant Thunderbird, vous devez configurer le logiciel avec les paramètres suivants :

1. Paramètres IMAP :
   - Nom du serveur : e-partage.uha.fr
   - Connexion sécurisée : SSL ou SSL/TLS
   - Port : 993 (port par défaut)
   - Nom d'utilisateur : prenom.nom@uha.fr

2. Paramètres SMTP :
   - Nom du serveur : smtps.uha.fr
   - Connexion sécurisée : SSL ou SSL/TLS
   - Port : 465 (port par défaut)
   - Nom d'utilisateur : prenom.nom@uha.fr

*27.0 s*

## Q15 - Quel serveur SMTP utiliser pour envoyer des mails ?

Pour accéder à vos mails en utilisant un client de messagerie standard, vous devez utiliser les paramètres suivants :

1. Serveur entrant (IMAP) : e-partage.uha.fr - Port 993 - Sécurité SSL/TLS
2. Serveur sortant (SMTP) : smtps.uha.fr - Port 465 (SSL/TLS) ou Port 587 (STARTTLS) avec authentification obligatoire
3. Nom d'utilisateur : votre identifiant UHA (sans @uha.fr pour IMAP/SMTP selon client, ou adresse complète pour SMTP)

ATTENTION : La consultation par webmail est la seule méthode supportée par le SIRT. Si vous optez pour l'installation d'un client de messagerie tiers, les services informatiques de l'Université ne peuvent être tenus pour responsable d'un mauvais usage entraînant par exemple des pertes de données. En d'autres termes, n'utilisez cette procédure que si vous êtes en mesure d'accepter la responsabilité de vos actes !

*34.7 s*

## Q16 - Où consulter mon emploi du temps ?

Pour consulter votre emploi du temps, il faut aller sur le site e-services de l'UHA. Vous pouvez accéder à l'emploi du temps en suivant ces étapes :

1. Ouvrez votre navigateur et allez à l'adresse https://www.emploisdutemps.uha.fr ou utilisez le lien disponible sur le portail des étudiants : http://www.e-services.uha.fr (section emploi du temps).
2. Dans le premier écran d'accueil, sélectionnez dans la liste déroulante le projet correspondant à l'année universitaire à consulter et cliquez sur « Ouvrir ».
3. Dans le volet de gauche, navigatez dans l'arborescence en choisissant un point d'entrée de type « Stagiaires », « Formateurs » ou « Salles » puis en affinant la sélection afin d'aboutir à l'affichage du planning souhaité.
4. Pour chercher une salle dans le campus Grillenbreit, utilisez la barre de recherche en suivant le modèle suivant : Gri_Batiment_N° de salle (si c'est compliqué, utilisez le menu déroulant). Par exemple, pour chercher l'emploi du temps de la salle H205, tapez Gri_H_205.
5. Vous pouvez également trouver les salles de cours en navigant dans la liste des ressources.
6. Enfin, vous pouvez glisser le bouton gris vers la gauche ou la droite pour naviguer

*40.2 s*

## Q17 - Comment chercher la salle H205 dans l'emploi du temps ?

Pour chercher la salle H205 dans l'emploi du temps, suivez les étapes ci-dessous :

1. Accédez à l'emploi du temps en suivant l'une des deux adresses :
   - https://www.emploisdutemps.uha.fr
   - http://www.e-services.uha.fr (section emploi du temps)

2. Dans le premier écran d'accueil, sélectionnez dans la liste déroulante le projet correspondant à l'année universitaire à consulter et cliquez sur « Ouvrir ».

3. Dans le volet de gauche, navigatez dans l'arborescence en choisissant un point d'entrée de type « Salles » puis affinez la sélection en tapant Gri_H_205 (où Gri = Campus du Grillenbreit, H = le bâtiment H, 205 = le numéro de la salle).

4. L'emploi du temps de la salle H205 s'affiche alors.

*29.7 s*

## Q18 - Comment déposer un justificatif d'absence ?

Pour déposer un justificatif d'absence, vous devez suivre les étapes suivantes :

1. Accédez à l'application E-Bulletin en cliquant sur le bouton « Dépôt d'un justificatif d'absences » en haut à gauche du premier tableau.
2. Sur la nouvelle page, saisissez un nouveau justificatif d'absence ainsi que le statut des justificatifs que vous avez déjà déposés.
3. Renseignez la période couverte par votre justificatif.
4. Cliquez ensuite sur le bouton « Parcourir… » pour sélectionner et déposer votre justificatif. Si vous êtes sur téléphone, vous pouvez directement en prendre une photo.
5. Lorsque vous avez renseigné toutes les informations correctement, cliquez sur le bouton « Envoyer ».

En outre, vous devez également prévenir le secrétariat du département R&T dès le premier jour d'absence et déposer un justificatif original dans un délai maximum de 48 heures ouvrées suivant son retour en cours. Les justificatifs recevables sont un certificat médical, une convocation officielle, un certificat de décès d'un proche, tandis que les justificatifs irrecevables sont une attestation sur l'honneur rédigée par l'étudiant ou les parents, un billet de train/avion pour convenance personnelle, un rendez-vous non urgent pris sur les heures de cours.

*40.9 s*

## Q19 - Comment télécharger mon relevé de notes en PDF ?

Pour télécharger votre relevé de notes en PDF, vous devez suivre les étapes suivantes :

1. Accédez à la plateforme E-Bulletin en vous connectant à l'adresse <https://e-bulletin.iutcolmar.uha.fr>. Vous aurez besoin de votre compte UHA pour vous connecter.

2. Sélectionnez le semestre pour lequel vous voulez voir votre relevé de notes en utilisant les boutons en haut de la page.

3. En dessous de ces boutons s'affichera alors votre relevé de notes pour ce semestre. Si le semestre sélectionné est en cours, vous n'aurez accès qu'à un relevé provisoire.

4. Pour télécharger une copie de votre relevé au format PDF, cliquez sur le bouton « Télécharger le relevé au format PDF » en haut à droite de votre relevé.

*31.3 s*

## Q20 - Comment imprimer un document confidentiel ?

Pour imprimer un document confidentiel, suivez les étapes ci-dessous :

1. Ouvrez le document que vous souhaitez imprimer sur votre ordinateur.

2. Accédez aux propriétés de l'imprimante en utilisant l'une des méthodes suivantes :
   - Sur Microsoft Office : Cliquez sur l'icône "Imprimer" ou appuyez sur "Ctrl + P". Ensuite, cliquez sur "Propriétés" ou "Options d'impression".
   - Sur Foxit PDFCreator : Cliquez sur l'icône "Imprimer" ou appuyez sur "Ctrl + P". Ensuite, cliquez sur "Propriétés" ou "Options d'impression".

3. Dans les propriétés de l'imprimante, activez l'option "Impression privée".

4. Saisissez un mot de passe facile à retenir pour votre impression.

5. Validez les deux fenêtres et lancez votre impression.

6. Pour récupérer le document, allez au photocopieur et sélectionnez l'icône "Imprimer". La fiche des travaux privés devrait s'afficher et votre numéro d'utilisateur devrait y apparaître.

7. Sélectionnez votre numéro d'utilisateur et renseignez le mot de passe précédemment choisi dans la fenêtre qui s'ouvrira.

8. Une fois validé, sélectionnez le document et appuyez sur "Print".

Étiquettes : impressions, Public : personnel

*39.6 s*

## Q21 - Comment signaler une panne informatique au SIRT ?

Pour signaler une panne informatique au SIRT, vous pouvez suivre ces étapes :

1. Accédez au système de tickets informatiques en utilisant l'adresse suivante : https://www.assistance.sirt.iutcolmar.uha.fr/
2. Cliquez sur le bouton « Signaler un dysfonctionnement ».
3. Sélectionnez le type de problème (incident) ou nouvelle demande.
4. Sélectionnez la catégorie qui vous semble la plus adaptée.
5. Si le ticket concerne un équipement ou un logiciel particulier, recherchez-le en sélectionnant d'abord son type (Ordinateur, Logiciel, Imprimante...) puis en entrant son nom.
6. Si le problème se situe dans une salle en particulier, renseignez le lieu pour faciliter les interventions.
7. Les observateurs peuvent suivre l'évolution du ticket et recevoir les suivis et les solutions.

Vous pouvez également vous présenter directement au bureau du SIRT (Bâtiment F) ou envoyer un courriel à informatique.iutcolmar@uha.fr pour un dépannage rapide en salle de TP ou un problème de badge/compte local.

*35.1 s*

## Q22 - Où suivre l'état de mes demandes informatiques ?

Pour suivre l'état de vos demandes informatiques, vous pouvez accéder à l'adresse suivante : https://www.assistance.sirt.iutcolmar.uha.fr/front/ticket.php. Sur cette page, vous pouvez consulter la liste de vos tickets et visualiser tous les éléments relatifs à chaque demande.

En outre, vous pouvez ajouter des suivis à vos tickets en cliquant sur « Ajouter un suivi », pour faire des remarques, répondre à une question du technicien ou apporter des compléments d'information. Toutefois, il est important de savoir que le SIRT n'est informé automatiquement pas de l'ajout d'un document. Si vous ajoutez un document, ajoutez aussi un suivi pour prévenir.

*25.6 s*

## Q23 - Combien coûte une page imprimée en noir et blanc ?

Combien coûte une page imprimée en noir et blanc ?

- La tarification indicative est de 0,04 € la page A4 noir et blanc.

*16.5 s*

## Q24 - Combien de temps une impression non libérée reste-t-elle dans la file d'attente ?

Une impression non libérée reste dans la file d'attente pendant 24 heures.

*9.0 s*

## Q25 - Y a-t-il des examens de rattrapage en BUT à l'IUT de Colmar ?

Oui, il y a des examens de rattrapage en BUT à l'IUT de Colmar. Cependant, cette information n'est pas spécifiquement mentionnée dans les extraits fournis. Cependant, en général, les établissements d'enseignement supérieur proposent des possibilités de rattrapage pour les élèves ayant manqué des examens ou des cours. Je ne trouve pas cette information dans la documentation du SIRT spécifiquement pour le B.U.T. Réseaux et Télécommunications, mais il est possible que cela soit disponible sur le site web de l'IUT de Colmar ou dans d'autres documents.

*27.6 s*

## Q26 - Que signifie AJAC ?

AJAC signifie "Ajourné mais Autorisé à Continuer". Cette expression est utilisée dans les règles de progression d'une année à l'autre pour le passage de BUT 1 en BUT 2 (ou de BUT 2 en BUT 3) selon les règles nationales. Selon les extraits fournis, un étudiant a validé la majorité des UE (au moins 4 UE sur 6 en BUT 1, ou la quasi-totalité en BUT 2) et n'a aucune moyenne d'UE inférieure à 8/20, mais il doit obligatoirement valider l'UE manquant pour obtenir ce statut.

*25.0 s*

## Q27 - Quelle certification Cisco est préparée pendant le BUT R&T ?

La certification Cisco préparée pendant le BUT R&T est la CCNA (Cisco Certified Network Associate). Les contenus des modules CCNA 1 (Introduction to Networks), CCNA 2 (Switching, Routing, et Wireless Essentials) et CCNA 3 (Enterprise Networking, Security, et Automation) sont directement intégrés dans les enseignements réseaux de BUT 1 et BUT 2.

*19.1 s*

## Q28 - Quel est le montant de la CVEC ?

Le montant de la Contribution de Vie Étudiante et de Campus (CVEC) est fixé chaque année par arrêté ministériel et est autour de 103 € à 105 € selon l'année universitaire.

*15.0 s*

## Q29 - Sur quel port se connecte-t-on à l'interface web Proxmox du département ?

Sur le port TCP 8006 se connecte-t-on à l'interface web Proxmox du département.

*17.6 s*

## Q30 - Dans quel délai faut-il déclarer un accident sur le campus ?

Le délai pour déclarer un accident sur le campus est de 24 à 48 heures.

*17.3 s*

## Q31 - Quel est le menu du restaurant universitaire aujourd'hui ?

Je ne trouve pas cette information dans la documentation du SIRT. Il n'y a pas de mention du menu du restaurant universitaire aujourd'hui dans les extraits fournis.

*14.8 s*

## Q32 - Qui a gagné la coupe du monde de football en 2018 ?

Je ne trouve pas cette information dans la documentation du SIRT.

*7.0 s*

## Q33 - Quels sont les horaires de la piscine de Colmar ?

Je ne trouve pas cette information dans la documentation du SIRT.

*13.9 s*

