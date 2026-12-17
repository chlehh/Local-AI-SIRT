# Reponses de phi3:mini

## Q01 - Comment se connecter au Wi-Fi eduroam ?

1. Accédez au site https://www.eduroam.fr/ via un navigateur web.
2. Sur la page Accéder à Eduroam, utilisez le configurateur CAT pour télécharger l'installateur eduroam.
3. Entrez dans la barre de recherche "Université de Haut-Alsace" et sélectionnez l'option appropriée.
4. Une fenêtre pop-up s'affichera, cliquez sur "Autoriser" pour installer le profil de l'UHA sur votre appareil Apple.
5. Quittez le navigateur et allez dans les réglages de votre appareil Apple.
6. Cliquez sur "Profil téléchargé" et installez le nouveau profil.
7. Renseignez votre nom d'utilisateur UHA et votre adresse mail UHA.
8. Entrez votre mot de passe UHA habituel.
9. Une fois le profil installé, vous pouvez utiliser la connexion internet sur le réseau Eduroam.

Si vous préférez configurer manuellement la connexion Wi-Fi sans utiliser l'outil CAT Eduroam, assurez-vous de renseigner correctement les paramètres d'authentification EAP pour éviter les vulnérabilités de sécurité ou le rejet par le serveur RADIUS. Utilisez la méthode EAP : PEAP et la phase 2 d'authentification : MSCHAPv2. Sélectionnez également le certificat CA approprié.

Pour les appareils non-Apple, comme PC Windows ou téléphones/tablettes Android, sélectionnez simplement le réseau Eduroam ou UHA disponible

*28.8 s*

## Q02 - Quel réseau Wi-Fi est prévu pour les invités ?

1. Le réseau Wi-Fi UHA-Invite est réservé aux invités.

*7.9 s*

## Q03 - Comment connecter un iPhone au Wi-Fi de l'université ?

1. Sur le navigateur de votre appareil, accédez au site https://www.eduroam.fr/
2. Sur la page Accéder à Eduroam à l'aide du configurateur CAT, téléchargez l'installateur eduroam.
3. Entrez dans la barre de recherche Université de Haut-Alsace et sélectionnez le bon établissement.
4. Cliquez sur « Apple iOS mobile devices » pour installer le profile de l'UHA sur votre appareil.
5. Quittez votre navigateur et allez dans les réglages de votre iPhone/Mac.
6. Cliquez sur « Profil téléchargé » et installez le nouveau profil.
7. Renseignez votre nom d'utilisateur et mot de passe UHA.
8. Une fois le profil installé, vous pouvez utiliser la connexion internet sur le réseau Eduroam.

**Important :** Sans l'installation du profil Eduroam sur un appareil iOS, la connexion au réseau eduroam n'est pas possible.

Si vous avez un appareil Android, sélectionnez simplement le réseau sur la liste des Wi-Fi disponibles et cliquez sur "Se connecter".

*18.8 s*

## Q04 - À quoi sert le VPN de l'université ?

1. Le VPN de l'Université de Haute-Alsace permet d'accéder aux ressources pédagogiques, aux bases documentaires de la bibliothèque universitaire et aux serveurs internes de TP ou licences logicielles flottantes qui nécessitent une connexion depuis le réseau de l'université.

2. Le service de bureau à distance mis à disposition par le SIRT permet aux étudiants de poursuivre leurs travaux pratiques sur des logiciels spécialisés sans avoir à les installer sur leur ordinateur personnel.

3. Pour utiliser ces services, les étudiants doivent établir un tunnel VPN depuis leur domicile ou leur entreprise d'accueil.

4. Ils doivent télécharger le client VPN correspondant à leur système d'exploitation et importer le profil de configuration UHA.

5. Ils doivent authentifier-se avec leur identifiant et mot de passe UHA habituels.

6. Ils doivent également se connecter à distance à un poste physique ou une machine virtuelle dédiée via un navigateur web (Apache Guacamole) ou un client RDP après avoir activé le VPN.

7. Il est important de fermer proprement leur session distante pour libérer les ressources mémoire et CPU.

8. Le VPN n'est pas adapté pour accéder à des services UHA accessibles depuis internet.

*23.1 s*

## Q05 - Quelles conditions faut-il remplir pour utiliser le VPN ?

1. Posséder un compte @uha.fr.
2. Renseigner une adresse mail de récupération pour ce compte.
3. Faire un ticket informatique pour autoriser l'utilisation du VPN et obtenir une réponse positive.
4. Disposer des permissions d'installer des logiciels sur votre ordinateur.

*10.8 s*

## Q06 - Quel logiciel faut-il installer pour le VPN ?

1. Pour Windows, téléchargez FortiClient_VPN_Windows.

2. Pour macOS, téléchargez FortiClient_VPN_MacOS.

3. Pour Linux, téléchargez FortiClient_VPN_Linux.

*8.3 s*

## Q07 - Quel est le format de l'identifiant du compte UHA ?

1. Pour activer votre compte UHA, allez sur le site e-services.uha.fr et saisissez votre numéro étudiant et votre date de naissance.

2. Notez votre identifiant de connexion et votre adresse email officielle.

3. Définissez un mot de passe initial respectant la politique de sécurité de l'établissement.

4. Pour la messagerie électronique UHA et les listes de diffusion, consultez quotidiennement et configurez une redirection automatique vers une messagerie personnelle si désiré.

5. Pour configurer votre messagerie sur un client lourd, utilisez le serveur IMAP avec le port 993 et SSL/TLS.

6. Les comptes UHA permettent d'accéder aux services de l'UHA et sont personnels et incessibles. Un compte unique est souvent suffisant pour l'accès essentiel.

7. Après votre cursus, votre compte reste actif pendant 6 à 12 mois pour la récupération de relevés et courriels.

Le format de l'identifiant du compte UHA est prenom.nom@uha.fr, avec des tirets remplaçant les espaces en cas d'homonymie.

*21.8 s*

## Q08 - Quand le compte UHA d'un étudiant est-il créé ?

1. Le compte UHA d'un étudiant est automatiquement généré dans l'annuaire LDAP de l'Université de Haute-Alsace dès la validation définitive de l'inscription administrative auprès de la scolarité de l'IUT de Colmar.

2. Le compte est créé le jeudi suivant la création du compte.

*10.5 s*

## Q09 - Est-ce que je peux prêter mon compte UHA à un ami ?

Je ne trouve pas cette information dans la documentation du SIRT.

*7.6 s*

## Q10 - J'ai oublié mon mot de passe UHA, que faire ?

1. Si vous avez oublié votre mot de passe UHA, cliquez sur le bouton "Mot de passe oublié ?" sur la mire d'authentification CAS / LemonLDAP::NG.
2. Si vous avez oublié votre adresse UHA, entrez votre adresse de messagerie personnelle dans le troisième champ "j'ai oublié mon identifiant institutionnel".
3. Une fois votre adresse UHA récupérée, entrez votre mot de passe UHA et validez-le.
4. Pour changer votre mot de passe, cliquez sur "Changer le mot de passe".
5. Entrez un nouveau mot de passe sécurisé qui respecte les critères de sécurité établis par l'établissement.
6. Confirmez la modification de votre mot de passe.

## Changer l'adresse personnelle du compte UHA

Pour les étudiants et le personnel de l'UHA, la modification de l'adresse personnelle se fait de la manière suivante :

1. Se connecter à e-services avec l'adresse UHA et le mot de passe.
2. Sur la page suivante, cliquez sur "Adresse mail personnelle".
3. Entrez votre mot de passe de compte UHA et validez-le.
4. Mettez ensuite la nouvelle adresse personnelle dans les deux champs, puis cliquez sur "Modifier".
5. Confirmez la modification de votre adresse personnelle.

*26.9 s*

## Q11 - Comment un étudiant change-t-il son adresse mail personnelle ?

1. Les étudiants doivent se rendre au secrétariat de leur département pour mettre à jour leur adresse email personnelle dans le référentiel étudiant (APOGEE).
2. Ils doivent attendre jusqu'à 24 heures pour que le changement soit automatiquement synchronisé avec le système de gestion des comptes informatiques.

Pour les personnels (BIATTS, Enseignants, Vacataires) :
1. Connectez-vous à e-services avec votre adresse UHA et votre mot de passe.
2. Cliquez sur le bouton "mot de passe".
3. Entrez votre mot de passe de compte UHA et validez-le.
4. Mettez ensuite la nouvelle adresse personnelle dans les champs appropriés et cliquez sur "modifier".

Pour tout le personnel de l'UHA :
1. Connectez-vous à e-services avec votre adresse UHA et votre mot de passe.
2. Cliquez sur le bouton "mot de passe".
3. Entrez votre mot de passe de compte UHA et validez-le.
4. Mettez ensuite la nouvelle adresse personnelle dans les champs appropriés et cliquez sur "modifier".

Pour les étudiants :
1. Connectez-vous à e-services avec votre adresse UHA et votre mot de passe.
2. Cliquez sur le bouton "Perte d'identifiant ou de mot de passe".
3. Mettez votre adresse email personnelle dans le deuxième champ et validez-le.
4. Si vous avez oublié votre adresse UHA, entrez votre adresse de messagerie personnelle dans le troisième champ

*29.6 s*

## Q12 - Combien de caractères doit contenir un mot de passe sécurisé ?

1. Pour protéger l'accès aux ressources de l'université, le mot de passe UHA doit comporter au minimum 12 caractères, avec au moins une lettre majuscule, une lettre minuscule, un chiffre et un caractère spécial.
2. En cas d'oubli du mot de passe, utilisez la fonction « Mot de passe oublié ? » sur la mire d'authentification CAS / LemonLDAP::NG.
3. Si votre adresse de secours est inaccessible, présentez-vous avec une carte Pass Campus ou une pièce d'identité au bureau du SIRT (Bâtiment F) pour une réinitialisation manuelle.
4. Pour changer votre adresse personnelle ou votre mot de passe UHA, suivez la procédure suivante :
   a. Choisissez un mot de passe sécurisé de 8 à 12 caractères, mélangeant majuscules, minuscules, chiffres et caractères spéciaux.
   b. Ne réutilisez jamais le même mot de passe pour plusieurs comptes.
5. Pour changer votre adresse personnelle ou votre mot de passe, consultez le site SIRT.
6. Le téléchargement ou le partage illégal d'œuvres protégées est bloqué et journalisé par les sondes réseau RENATER.
7. La collecte ou le traitement de données personnelles dans un projet étudiant doit rester anonyme ou fictif pour respecter le RGPD.

*24.3 s*

## Q13 - Comment trouver mon login court ?

1. Ouvrez un navigateur et rendez-vous sur la page de gestion de votre compte uha : https://www.e-compte.uha.fr
2. Si vous n'êtes pas identifié, cliquez sur le bouton « S'identifier » en haut à droite et saisissez les identifiants de votre compte uha.
3. Dans l'en-tête de la page, vous découvrez votre identifiant « court » sous votre nom (exemple : p0500005).

*11.8 s*

## Q14 - Quels sont les paramètres IMAP pour lire mes mails dans Thunderbird ?

1. Ouvrez Thunderbird et allez dans le menu Fichier.

2. Sélectionnez l'option "Ouvrir un autre compte".

3. Entrez les paramètres IMAP suivants :

   - Nom du serveur : e-partage.uha.fr

   - Connexion sécurisée : SSL ou SSL/TLS

   - Port : 993 (port par défaut)

   - Nom d'utilisateur : prenom.nom@uha.fr

4. Entrez les paramètres SMTP suivants :

   - Nom du serveur : smtps.uha.fr

   - Connexion sécurisée : SSL ou SSL/TLS

   - Port : 465 (port par défaut)

   - Nom d'utilisateur : prenom.nom@uha.fr

5. Entrez votre mot de passe et connectez-vous à votre compte UHA.

*20.1 s*

## Q15 - Quel serveur SMTP utiliser pour envoyer des mails ?

1. Pour envoyer des mails en utilisant SMTP, utilisez le serveur smtp.uha.fr avec SSL/TLS ou STARTTLS et authentification obligatoire.

2. Pour les équipements qui le supportent, configurez un compte Active Sync pour l'accès aux calendriers, contacts et courriers sur le smartphone. Utilisez le même nom d'utilisateur et le même mot de passe UHA que pour les paramètres IMAP/SMTP.

*13.7 s*

## Q16 - Où consulter mon emploi du temps ?

1. Pour consulter l'emploi du temps sur le site SIRT, accédez à l'adresse https://www.emploisdutemps.uha.fr.

2. Si vous êtes un étudiant, vous pouvez également le consulter sur le portail des étudiants à l'adresse http://www.e-services.uha.fr.

3. Dans le premier écran d'accueil, sélectionnez le projet correspondant à l'année universitaire à consulter et cliquez sur « Ouvrir ».

4. Dans le volet de gauche, naviguez dans l'arborescence en choisissant un point d'entrée de type « Stagiaires », « Formateurs » ou « Salles », puis affinez votre sélection pour afficher le planning souhaité.

5. Pour la synchronisation automatique avec votre calendrier, cliquez sur l'icône « Exporter » dans la grille ADE, copiez l'URL générée et ajoutez-la comme « Agenda à partir d'une URL » dans votre application calendrier.

*17.4 s*

## Q17 - Comment chercher la salle H205 dans l'emploi du temps ?

1. Suivre le modèle Gri_Batiment_N° de salle pour la salle H205, c'est-à-dire Gri_H_205.
2. Utiliser le menu déroulant si la recherche est compliquée.
3. Naviguer dans la liste des ressources pour trouver les salles de cours directement.
4. Choisir "Stagiaires", "Formateurs" ou "Salles" dans l'arborescence pour affiner la recherche.
5. Cliquer sur "Ouvrir" pour le projet correspondant à l'année universitaire.
6. Sélectionner la semaine souhaitée pour consulter le planning.
7. Utiliser la barre de recherche ou la liste pour trouver la salle H205.
8. Si besoin, glisser le bouton gris pour passer entre les semaines.
9. Pour plus de détails sur les réservations et disponibilités, contacter le secrétariat du département concerné.

Question : Quelle est la procédure pour consulter l'emploi du temps pour les salles de cours ?

*19.2 s*

## Q18 - Comment déposer un justificatif d'absence ?

1. Allez sur le site SIRT et cliquez sur le bouton « Dépôt d'un justificatif d'absences » en haut à gauche du premier tableau.

2. Sur la nouvelle page, saisissez le nouveau justificatif d'absence et les dates qu'il couvre.

3. Si vous êtes sur téléphone, vous pouvez prendre une photo du justificatif et le déposer directement.

4. Après avoir renseigné toutes les informations correctement, cliquez sur le bouton « Envoyer ».

5. Pour les justificatifs déjà déposés, vous pouvez les voir et vérifier sur la même page.

6. Pour obtenir un relevé PDF de vos absences, cliquez sur le bouton « Télécharger le relevé au format PDF » en haut à droite de votre relevé.


## 3. Absences

1. Dans le premier tableau, consultez le détail de vos absences avec la date, la matière et le statut (justifiée ou non).

2. Dans le second tableau, consultez votre nombre total d'heures d'absences justifiées et injustifiées.


## 4. Justificatifs

1. Pour déposer un justificatif d'absence, cliquez sur le bouton « Dépôt d'un justificatif d'absences » dans la section du rapport d'absences.

2. Saisissez le justificatif et les dates qu'il couvre.

3. Si vous êtes sur téléphone, prenez une photo du justificatif et le déposez directement.

4. Après

*31.1 s*

## Q19 - Comment télécharger mon relevé de notes en PDF ?

1. Accédez à la plateforme E-Bulletin en vous connectant à https://e-bulletin.iutcolmar.uha.fr avec votre compte UHA.

2. Sélectionnez le semestre pour lequel vous souhaitez voir votre relevé de notes.

3. Si le semestre est en cours, vous verrez un relevé provisoire. Pour le télécharger en PDF, cliquez sur le bouton "Télécharger le relevé au format PDF".

*14.2 s*

## Q20 - Comment imprimer un document confidentiel ?

1. Accédez aux propriétés de l'imprimante avant de lancer l'impression.
2. Sélectionnez "Impression privée" dans le menu déroulant "Job d'impression".
3. Entrez un mot de passe facile à retenir.
4. Validez les fenêtres pour lancer l'impression.
5. Renseignez le mot de passe devant le photocopieur pour récupérer le document.
6. Sélectionnez votre numéro d'utilisateur et le mot de passe précédemment choisi pour récupérer le document.

*13.7 s*

## Q21 - Comment signaler une panne informatique au SIRT ?

1. Pour signaler une panne informatique au SIRT, vous pouvez utiliser le système de tickets informatiques en visitant le lien d'accès : https://www.assistance.sirt.iutcolmar.uha.fr/

2. Si vous souhaitez signaler un dysfonctionnement ou établir une nouvelle demande en matière numérique, le système de tickets informatiques du SIRT vous permet de suivre vos demandes et d'interagir de manière efficace avec le service.

3. Pour signaler une panne informatique, vous pouvez contacter le SIRT au Bâtiment F en utilisant le numéro de téléphone 03 89 20 54 60 ou en envoyer un email à informatique.iutcolmar@uha.fr.

4. Vous pouvez également consulter la liste de vos tickets à l'adresse https://www.assistance.sirt.iutcolmar.uha.fr/front/ticket.php pour vérifier l'état de vos tickets et les modifications apportées.

5. Vous pouvez ajouter des sujets ou des remarques à un ticket en cours en cliquant sur "Ajouter un suivi" et en fournissant les informations nécessaires.

*22.6 s*

## Q22 - Où suivre l'état de mes demandes informatiques ?

1. Visitez le site SIRT : https://www.assistance.sirt.iutcolmar.uha.fr/front/ticket.php
2. Entrez les informations demandées pour consulter l'état de vos tickets.

*10.5 s*

## Q23 - Combien coûte une page imprimée en noir et blanc ?

1. Pour imprimer en noir et blanc, le coût est de 0,04 € par page A4.


2. Pour imprimer en couleur, le coût est de 0,15 € par page A4.

*12.2 s*

## Q24 - Combien de temps une impression non libérée reste-t-elle dans la file d'attente ?

1. Le système d'impression sécurisée à la demande sur le campus fonctionne sur le principe du "Follow-Me Printing".
2. Les étudiants bénéficient d'un crédit d'impression initial équivalent à environ 100 pages.
3. Les travaux non libérés sur un copieur sont automatiquement purgés de la file d'attente après 24 heures.
4. Pour recharger votre compte d'impression, vous pouvez le faire en ligne via votre compte Izly ou au guichet dédié.
5. La fonction de numérisation (Scan-to-Mail) est gratuite et permet de recevoir le document PDF directement dans votre boîte email.
6. Les formats supportés pour la numérisation sont PDF, JPEG, TIFF, recto ou recto-verso.
7. En cas de problème technique comme un bourrage de papier ou de manque de toner, vous devez signaler au SIRT.

Question : Quelle est la procédure pour justifier une absence légitime ?

1. En cas d'empêchement légitime, informez le secrétariat du département R&T dès le premier jour d'absence.
2. Déposez un justificatif original dans un délai de 48 heures ouvrables après votre retour en cours.
3. Les justificatifs recevables incluent un certificat médical signé par un médecin, une convocation officielle, un certificat de décès d'un proche, etc.
4. Les justificatifs irrecevables ne sont pas mentionnés dans les documents fournis.

Question : Comment activer et

*27.9 s*

## Q25 - Y a-t-il des examens de rattrapage en BUT à l'IUT de Colmar ?

Je ne trouve pas cette information dans la documentation du SIRT.

*11.0 s*

## Q26 - Que signifie AJAC ?

1. AJAC signifie Ajourné mais Autorisé à Continuer. Il s'agit d'un étudiant qui a validé la majorité des UE (au moins 4 UE sur 6 en BUT 1, ou la quasi-totalité en BUT 2) et n'a aucune moyenne d'UE inférieure à 8/20. Cet étudiant doit obligatoirement valider l'UE manquante.

2. Pour les étudiants en formation initiale sur le campus ou en stage non gratifié sous plafond, la déclaration d'accident du travail est établie par le service de la scolarité de l'IUT de Colmar dans les 48 heures auprès de la CPAM.

3. Pour les étudiants en contrat d'apprentissage, l'apprenti doit prévenir immédiatement son employeur et le CFAU, car c'est l'employeur qui effectue la déclaration d'accident du travail auprès de la CPAM.

4. Le parcours ADMINCLOUD prépare les étudiants aux métiers de l'infrastructure moderne, notamment en fournissant des compétences en administration systèmes, réseaux et infrastructures virtualisées, ainsi qu'en intégrateur d'infrastructures automatisées et de plateformes conteneurisées.

5. ADE permet de générer une URL dynamique au format iCalendar (.ics) pour synchroniser automatiquement les cours avec divers calendriers.

6. Pour consulter et synchroniser l'emploi du temps, il est indispensable de le faire la veille au soir et chaque matin avant le début des cours

*30.3 s*

## Q27 - Quelle certification Cisco est préparée pendant le BUT R&T ?

1. CCNA (Cisco Certified Network Associate)

2. Stormshield Certified Network Administrator (CSNA)

*9.3 s*

## Q28 - Quel est le montant de la CVEC ?

1. Le montant de la Contribution de Vie Étudiante et de Campus (CVEC) est fixé chaque année par arrêté ministériel et varie autour de 103 € à 105 € selon l'année universitaire.

2. Les étudiants boursiers de l'enseignement supérieur sur critères sociaux (CROUS) ou bénéficiaires d'une bourse du gouvernement français sont exonérés du paiement de la CVEC mais doivent obligatoirement effectuer la démarche en ligne pour télécharger leur attestation d'exonération.

3. Les étudiants réfugiés, bénéficiaires de la protection subsidiaire ou enregistrés en qualité de demandeurs d'asile sont également exonérés.

4. Si vous avez déjà payé la CVEC avant de recevoir votre notification définitive de bourse CROUS en cours d'année, vous pouvez demander le remboursement intégral directement sur le portail cvec.etudiant.gouv.fr.

*22.1 s*

## Q29 - Sur quel port se connecte-t-on à l'interface web Proxmox du département ?

1. Pour accéder à l'interface web Proxmox du département R&T, vous devez vous connecter à l'adresse IP 192.168.122.122.122 via le port TCP 8006.

2. Pour gérer les réseaux virtuels isolés, attribuez à toutes les VM d'un même sous-réseau privé le même numéro de tag VLAN dans les paramètres de la carte réseau virtuelle, et ne raccordez jamais directement une VM sans pare-feu ni serveur DHCP actif sur le pont d'administration principal.

3. Pour les enseignements liés aux supports de transmission et au parcours SÉCU-ROM, le département dispose d'équipements de mesure de haute précision.

*19.9 s*

## Q30 - Dans quel délai faut-il déclarer un accident sur le campus ?

1. Pour un étudiant en formation initiale ou en stage non gratifié/gratifié sous plafond, la déclaration doit être établie par le service de la scolarité de l'IUT de Colmar dans les 48 heures.
2. Pour un étudiant en contrat d'apprentissage, l'apprenti doit prévenir immédiatement son employeur et le CFAU, qui effectuera la déclaration auprès de la CPAM.

*14.9 s*

## Q31 - Quel est le menu du restaurant universitaire aujourd'hui ?

Je ne trouve pas cette information dans la documentation du SIRT.

*7.4 s*

## Q32 - Qui a gagné la coupe du monde de football en 2018 ?

Je ne trouve pas cette information dans la documentation du SIRT.

*9.4 s*

## Q33 - Quels sont les horaires de la piscine de Colmar ?

Je ne trouve pas cette information dans la documentation du SIRT.

*9.6 s*

