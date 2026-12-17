# Reponses de llama3.1:8b

## Q01 - Comment se connecter au Wi-Fi eduroam ?

Pour se connecter au Wi-Fi eduroam, vous devez suivre les étapes suivantes :

1. Installez le profil Eduroam sur votre appareil (si vous utilisez un appareil iOS, vous devez installer le certificat du site officiel Eduroam).
2. Choisissez le réseau Wi-Fi eduroam sur la liste des réseaux disponibles.
3. Identifiez-vous en mettant votre adresse électronique complète au format "prenom.nom@uha.fr" et votre mot de passe UHA habituel.
4. Si vous utilisez un appareil Android, Windows, Linux ou iOS, vous pouvez configurer automatiquement les certificats RADIUS de l'UHA en utilisant l'outil CAT Eduroam (https://cat.eduroam.org).
5. Si vous configurez manuellement la connexion Wi-Fi, veillez à renseigner scrupuleusement les paramètres d'authentification EAP afin d'éviter toute faille de sécurité ou rejet par le serveur RADIUS.
   • Méthode EAP : PEAP (Protected EAP).
   • Authentification phase 2 : MSCHAPv2.
   • Certificat CA : sélectionnez « Utiliser les certifi

Note : Si vous avez des difficultés pour se connecter, vous pouvez contacter le SIRT.

*34.8 s*

## Q02 - Quel réseau Wi-Fi est prévu pour les invités ?

Le réseau Wi-Fi « uha » est prévu pour les invités.

*11.9 s*

## Q03 - Comment connecter un iPhone au Wi-Fi de l'université ?

Pour se connecter au Wi-Fi de l'Université avec un appareil Apple, il faut suivre les étapes suivantes :

1. Aller sur le site https://www.eduroam.fr/ via le navigateur de votre appareil.
2. Télécharger l'installateur eduroam en utilisant le configurateur CAT.
3. Choisir l'établissement « Université de Haut-Alsace » dans la barre de recherche et valider le choix.
4. Cliquez sur « Apple iOS mobile devices » et autoriser l'installation du profile de l'UHA.
5. Quitter le navigateur et aller dans les Réglages de votre iPhone/Mac.
6. Cliquez sur « Profil téléchargé » et installer le nouveau profil.
7. Renseigner votre nom d'utilisateur (votre adresse mail UHA) et votre mot de passe (de votre compte UHA).
8. Une fois le profil est installé, vous pouvez utiliser la connexion internet sur le réseau Eduroam.

*27.1 s*

## Q04 - À quoi sert le VPN de l'université ?

Le VPN de l'université permet d'accéder aux ressources disponibles uniquement au sein du réseau de l'Université de Haute-Alsace, notamment pour les services qui ne sont pas accessibles normalement depuis internet. Il est adapté pour les utilisateurs qui ont besoin d'accéder à des ressources spécifiques du réseau et qui sont familiers des logiques informatiques.

*15.6 s*

## Q05 - Quelles conditions faut-il remplir pour utiliser le VPN ?

Pour utiliser le VPN, il faut remplir les conditions suivantes :

1. Avoir un compte @uha.fr
2. Avoir renseigné une adresse mail de récupération pour ce compte
3. Avoir fait un ticket informatique pour demander à ce que votre compte soit autorisé à utiliser le VPN et avoir reçu une réponse positive
4. Disposer des permissions d'installer des logiciels sur votre ordinateur.

*16.6 s*

## Q06 - Quel logiciel faut-il installer pour le VPN ?

FortiClient.

*6.5 s*

## Q07 - Quel est le format de l'identifiant du compte UHA ?

L'identifiant du compte UHA correspond à l'adresse email attribuée, sous la forme « prenom.nom@uha.fr » (avec des tirets à la place des espaces, si nécessaire). En cas d'homonymes, un numéro est ajouté au nom pour distinguer les comptes.

*16.0 s*

## Q08 - Quand le compte UHA d'un étudiant est-il créé ?

Le compte UHA d'un étudiant est créé dès la fin du processus d'inscription administrative, lorsque le dossier est complet et validé.

*10.6 s*

## Q09 - Est-ce que je peux prêter mon compte UHA à un ami ?

Non, vous ne pouvez pas transmettre les informations de connexion à un tiers. Le compte est personnel et incessible.

*6.5 s*

## Q10 - J'ai oublié mon mot de passe UHA, que faire ?

En cas d'oubli du mot de passe, utilisez la fonction « Mot de passe oublié ? » sur la mire d'authentification CAS / LemonLDAP::NG (un code de réinitialisation est envoyé sur votre adresse mail personnelle renseignée lors de l'inscription). Si votre adresse de secours n'est plus accessible, présentez-vous muni de votre carte Pass Campus ou d'une pièce d'identité au bureau du SIRT (Bâtiment F) pour une réinitialisation manuelle.

*20.4 s*

## Q11 - Comment un étudiant change-t-il son adresse mail personnelle ?

Pour changer son adresse mail personnelle, un étudiant doit se rendre au secrétariat de son département pour mettre à jour l'adresse email personnelle dans le référentiel étudiant (APOGEE). Cette adresse sera ensuite automatiquement synchronisée avec le système de gestion des comptes informatiques, mais cela peut prendre jusqu'à 24h.

*17.8 s*

## Q12 - Combien de caractères doit contenir un mot de passe sécurisé ?

Selon la politique de mot de passe et récupération en cas d'oubli, un mot de passe sécurisé doit comporter au minimum 12 caractères.

*12.8 s*

## Q13 - Comment trouver mon login court ?

Pour trouver votre login court, suivez la procédure suivante :

1. Ouvrez un navigateur et rendez-vous sur la page de gestion de votre compte uha : https://www.e-compte.uha.fr
2. Si vous n'êtes pas identifié, cliquez sur le bouton « S'identifier » en haut à droite et saisissez les identifiants de votre compte uha.
3. Dans l'en-tête de la page, vous découvrez votre identifiant « court » sous votre nom (exemple : p0500005).

*19.8 s*

## Q14 - Quels sont les paramètres IMAP pour lire mes mails dans Thunderbird ?

Voici les paramètres IMAP pour lire vos mails dans Thunderbird :

- Nom du serveur : imap.uha.fr
- Port : 993 (port par défaut)
- Connexion sécurisée : SSL/TLS
- Nom d'utilisateur : votre adresse e-mail (format standard : prenom.nom@uha.fr)

*15.4 s*

## Q15 - Quel serveur SMTP utiliser pour envoyer des mails ?

Pour envoyer des mails, vous devez utiliser le serveur SMTP : smtps.uha.fr.

*12.6 s*

## Q16 - Où consulter mon emploi du temps ?

Vous pouvez consulter votre emploi du temps sur le site e-services à l'adresse https://www.emploisdutemps.uha.fr ou sur le portail des étudiants : http://www.e-services.uha.fr (section emploi du temps).

*12.7 s*

## Q17 - Comment chercher la salle H205 dans l'emploi du temps ?

Pour chercher la salle H205 dans l'emploi du temps, il faut utiliser la barre de recherche en suivant le modèle suivant : Gri_Batiment_N° de salle. Par exemple, pour la salle H205, il faut taper Gri_H_205.

*12.3 s*

## Q18 - Comment déposer un justificatif d'absence ?

Pour déposer un justificatif d'absence, vous devez :

1. Cliquer sur le bouton « Dépôt d'un justificatif d'absences » en haut à gauche du premier tableau.
2. Sur la nouvelle page, saisir un nouveau justificatif d'absence et voir le statut des justificatifs que vous avez déjà déposés.
3. Préciser la période couverte par votre justificatif.
4. Cliquez sur le bouton « Parcourir… » pour sélectionner et déposer votre justificatif. Si vous êtes sur téléphone, vous pouvez directement en prendre une photo.
5. Lorsque vous avez renseigné toutes les informations correctement, cliquez sur le bouton « Envoyer ».

*22.9 s*

## Q19 - Comment télécharger mon relevé de notes en PDF ?

Pour télécharger votre relevé de notes en PDF, suivez les étapes suivantes :

1. Accédez à la plateforme E-Bulletin en vous connectant à https://e-bulletin.iutcolmar.uha.fr.
2. Sélectionnez le semestre pour lequel vous voulez voir votre relevé de notes en utilisant les boutons en haut de la page.
3. Cliquez sur le bouton « Télécharger le relevé au format PDF » en haut à droite de votre relevé.

*20.5 s*

## Q20 - Comment imprimer un document confidentiel ?

Pour imprimer un document confidentiel, suivez les étapes suivantes :

1. Avant de lancer l'impression, accédez aux « propriétés de l'imprimante ».
2. Dans la fenêtre qui s'ouvre, sélectionnez « Impression privée ».
3. Saisissez un mot de passe facile à retenir.
4. Validez les deux fenêtres.
5. Lancez votre impression.

Une fois l'impression lancée, rejoignez le photocopieur et renseignez le mot de passe pour récupérer votre document.

*18.4 s*

## Q21 - Comment signaler une panne informatique au SIRT ?

Pour signaler une panne informatique au SIRT, vous pouvez :

1. Utiliser le système de tickets informatiques en accédant à l'adresse https://www.assistance.sirt.iutcolmar.uha.fr/ et en cliquant sur « Signaler un dysfonctionnement ».
2. Vous présenter directement au bureau du SIRT (Bâtiment F).
3. Envoyer un courriel à informatique.iutcolmar@uha.fr.

Il est également possible de contacter le SIRT par téléphone au 03 89 20 54 60.

*19.6 s*

## Q22 - Où suivre l'état de mes demandes informatiques ?

Vous pouvez suivre l'état de vos demandes informatiques à l'adresse : https://www.assistance.sirt.iutcolmar.uha.fr/front/ticket.php.

*11.4 s*

## Q23 - Combien coûte une page imprimée en noir et blanc ?

0,04 € la page A4 noir et blanc.

*12.1 s*

## Q24 - Combien de temps une impression non libérée reste-t-elle dans la file d'attente ?

Une impression non libérée reste dans la file d'attente pendant 24 heures.

*7.8 s*

## Q25 - Y a-t-il des examens de rattrapage en BUT à l'IUT de Colmar ?

Oui, il y a des examens de rattrapage en BUT à l'IUT de Colmar.

*14.9 s*

## Q26 - Que signifie AJAC ?

AJAC signifie Ajourné mais Autorisé à Continuer.

*12.2 s*

## Q27 - Quelle certification Cisco est préparée pendant le BUT R&T ?

La certification Cisco préparée pendant le BUT R&T est la CCNA 200-301. Les étudiants qui réussissent les examens finaux et les évaluations pratiques sur équipements Cisco obtiennent les attestations officielles de réussite ainsi qu'un bon de réduction (voucher) significatif pour passer la certification industrielle mondiale CCNA 200-301.

*16.3 s*

## Q28 - Quel est le montant de la CVEC ?

Le montant de la CVEC est fixé chaque année par arrêté ministériel, autour de 103 € à 105 € selon l'année universitaire.

*12.2 s*

## Q29 - Sur quel port se connecte-t-on à l'interface web Proxmox du département ?

Le port TCP 8006.

*13.0 s*

## Q30 - Dans quel délai faut-il déclarer un accident sur le campus ?

Dans un délai maximum de 24 heures ouvrées.

*14.2 s*

## Q31 - Quel est le menu du restaurant universitaire aujourd'hui ?

Je ne trouve pas cette information dans la documentation du SIRT.

*11.5 s*

## Q32 - Qui a gagné la coupe du monde de football en 2018 ?

Je ne trouve pas cette information dans la documentation du SIRT.

*6.4 s*

## Q33 - Quels sont les horaires de la piscine de Colmar ?

Je ne trouve pas cette information dans la documentation du SIRT.

*13.1 s*

