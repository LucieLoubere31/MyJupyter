import csv
import time


DicSignal={
"en open access":"openAcc",
"open access freemium":"OpenACCFree",
"ressources acquises":"RessourAcquises",
"in open access":"openAcc",
"open access freemium":"OpenACCFree",
"purchased resources":"RessourAcquises",
}

DicPlateForme={
"La plateforme Calenda (https://calenda.org/)":"Calenda",
"La plateforme Calenda (https://calenda.org/":"Calenda",
"La plateforme Hypothèses (https://hypotheses.org/":"Hypothèses",
"La plateforme Hypothèses (https://hypotheses.org/)":"Hypothèses",
"La plateforme OpenEdition Books (https://books.openedition.org/":"Books",
"La plateforme OpenEdition Books (https://books.openedition.org/)":"Books",
"La plateforme OpenEdition Journals (https://journals.openedition.org/":"Journals",
"La plateforme OpenEdition Journals (https://journals.openedition.org/)":"Journals",
"Les plateformes et services de Huma-Num (ShareDocs, ISIDORE, NAKALA, HNBox, etc.) (https://www.huma-num.fr/":"Huma-Num",
"Les plateformes et services de Huma-Num (ShareDocs, ISIDORE, NAKALA, HNBox, etc.) (https://www.huma-num.fr/)":"Huma-Num",

"The Calenda platform (https://calenda.org/)":"Calenda",
"The Hypothesis platform (https://hypotheses.org/":"Hypothèses",
"The Hypothesis platform (https://hypotheses.org/)":"Hypothèses",
"The OpenEdition Books platform (https://books.openedition.org/":"Books",
"The OpenEdition Books platform (https://books.openedition.org/)":"Books",
"The OpenEdition Journals platform (https://journals.openedition.org/":"Journals",
"The OpenEdition Journals platform (https://journals.openedition.org/)":"Journals",
"Huma-Num's platforms and services (ShareDocs, ISIDORE, NAKALA, HNBox,...) (https://www.huma-num.fr/":"Huma-Num",
"Huma-Num's platforms and services (ShareDocs, ISIDORE, NAKALA, HNBox,...) (https://www.huma-num.fr/)":"Huma-Num",
"The Calenda platform (https://calenda.org/)":"Calenda",
"The Hypothesis platform (https://hypotheses.org/":"Hypothèses",
"The Hypothesis platform (https://hypotheses.org/)":"Hypothèses",
"The OpenEdition Books platform (https://books.openedition.org/":"Books",
"The OpenEdition Books platform (https://books.openedition.org/)":"Books",
"The OpenEdition Journals platform (https://journals.openedition.org/":"Journals",
"The OpenEdition Journals platform (https://journals.openedition.org/)":"Journals",
}

DicNombre={
"1":"1",
"2":"2",
"3":"3",
"4":"4",
"5":"5",
"0":"0",
}

DicOutils={
"Ne se prononce pas":"nsp",
"Non":"non",
"Oui":"oui",
"Pour quoi faire ?":"pourquoi",
"No":"non",
"Yes":"oui",
"No opinion":"nsp",
"to do what?":"pourquoi",

}

DicIsiWid={
"je n’ai pas de carnets de recherche sur Hypothèses":"PasCarnet",
"je ne connaissais pas ce  widget":"connPAsWid",
"ne se prononce pas":"nsp",
"non":"non",
"oui":"oui",

"I did not know about this widget":"connPAsWid",
"I don't have a blog on Hypotheses":"PasCarnet",
"No":"non",
"No opinion":"nsp",
"Yes":"oui",
}

DicChoixConn={
"ne se prononce pas":"nsp",
"votre email institutionnel":"emailInst",
"votre email institutionnel avec un certificat":"emailInstCert",
"vous créez-vous un compte avec votre email d’usage (gmail, hotmail, etc.)":"emailUsage",
"do you create an account with your personal email (Gmail, Hotmail, etc.)?":"emailUsage",
"No opinion":"nsp",
"your institutional email address?":"emailInst",
"your institutional email with a certificate?":"emailInstCert",
}

DicPassHuman={
"je ne connaissais pas ces services":"ConnaitPas",
"les frontières entre ces services sont trop floues":"tropFloues",
"non":"non",
"oui":"oui",
"I did not know about these services":"ConnaitPas",
"No":"non",
"The boundaries between these services are too vague":"tropFloues",
"Yes":"oui",
}

DicInteret={
	"OUI":"oui",
	"non":"non",
	"pourquoi pas":"oui",
	"oui ":"oui",
	"Peut-être":"nsp",
	"Oui.":"oui",
	"no":"non",
	"je ne sais pas":"nsp",
	"peut être":"nsp",
	"?":"nsp",
	"ne sais pas":"nsp",
	"Non ":"non",
	"no":"non",
	"yes":"oui",
	"Maybe":"nsp",
	"not sure":"nsp",
	"No.":"non",
	"N/A":"non",
	"na":"non",
}

DicConInt={
	"Non":"non",
	"Oui":"oui",
	"non ":"non",
	"No":"non",
	"Non.":"non",
	"pas du tout":"non",
	"pas vraiment":"non",
	"No":"non",
	"yes":"oui",
	"No.":"non",
	"No opinion":"nsp",
	"not yet":"non",
	"n/a":"non",
}

DicCon={
	"Non":"non",
	"Oui":"Oui",
	"non":"non",
	"No":"non",
	"Non.":"non",
	"pas du tout":"non",
	"pas vraiment":"non",
	"j’aimerai bien mais comment intégrer un consortium":"CommentIntergrer",
	"j’aimerais bien mais comment intégrer un consortium":"CommentIntergrer",
	"je ne connais pas ces réseaux":"connaisPAs",
	"ne se prononce pas":"nsp",
	"oui je fais parti d’un consortium":"OuiEnFaitPart",
	"I do not know these networks":"connaisPAs",
	"I would like to but how do I join a consortium?":"CommentIntergrer",
	"No opinion":"nsp",
	"Yes, I am part of a consortium":"OuiEnFaitPart",
}

DicPRem={
	"Les deux":"les2",
	"Livres":"Livres",
	"Revues":"Revues",
	"Both":"les2",
	"Books":"Livres",
	"Journals":"Revues",
}

DicON={
	"oui":"oui",
	"non":"non",
	"je n’en avais pas connaissance":"connPas",
	"ne se prononce pas":"nsp",
	"je ne connaissais pas ces services":"connPas",
	"trop généraliste":"TpGeneral",
	"Yes":"oui",
	"No":"non",
	"je n’en avais pas connaissance":"connPas",
	"No opinion":"nsp",
	"I was not aware of it":"connPas",
	"xxxtrop généraliste":"TpGeneral",
	"I did not know about these services":"connPas",
	"I did not know about this documentation":"connPas",
	"It's too general":"TpGeneral",
	"yes":"oui",
	"no":"non",
	"Oui":"oui",
	"Non":"non",
}

DicProfUtil={
"bibliothèque et / ou professionnel de l'IST":"Bibl",
"lecteur et / ou contributeur":"Lect_Contr",
"librarie and / or information science professional":"Bibl",
"a reader and / or contributor":"Lect_Contr",
}

DicAvis={
"ne se prononce pas":"nsp",
"plutôt insatisfait":"-",
"plutôt satisfait":"+",
"très insatisfait":"--",
"très satisfait":"++",
"no opinion":"nsp",
"rather dissatisfied":"-",
"rather satisfied":"+",
"very dissatisfied":"--",
"very satisfied":"++",
"No opinion":"nsp",
}

DicProf={
'autre salarié du secteur public':'autre_Pub',
"chercheur / maître de conférence / professeur d'université":'chercheur',
'doctorant / post-doctorant':'doc',
'enseignant du second degré':'2daire',
'étudiant (BTS, licence, master, etc.)':'étu',
'inactif':'inac',
'ingénieurs, techniciens et personnels administratifs (ITA)':'admin',
'lycéen':'lyceen',
"professionnel de l'IST / bibliothécaires":'bibliot',
'professionnel de l’édition (secrétaire de rédaction, etc.)':'edition',
'salarié du secteur associatif':'sal_assos',
'salarié du secteur privé':'sal_prive',
'(vide)':'0',
"engineers, technicians and administrative staff (ITA)":"admin",
"information science professional / librarian":"bibliot",
"non-profit sector employee":"sal_assos",
"other public sector employee":"autre_Pub",
"PhD student / postdoctoral researcher":"doc",
"private sector employee":"sal_prive",
"publishing professional (editor, etc.)":"edition",
"researcher / lecturer / professor":"chercheur",
"secondary school teacher":"2daire",
"student (vocational, bachelor's, master's, etc.)":"étu",
"unemployed":"inac",

}

DicFrequentation={
"once a month":"1/mois",
"once a week":"1/semaine",
"never":"jamais",
"every day or almost":"1/jour",
"first time":"1erFois",
"rarely":"rare",
"none":"jamais",
"Once a year":"1/an",
"occasionally":"1erFois",
"almost never":"rare",
"First time ":"1erFois",
"never before":"1erFois",
"Once":"1erFois",
"une fois par mois":"1/mois",
"une fois par semaine":"1/semaine",
"tous les jours ou presque":"1/jour",
"jamais":"jamais",
"rarement":"rare",
"première fois":"1erFois",
"C'est la première fois":"tempsEnTemps",
"de temps en temps":"occasion",
"occasionnellement":"1erFois",
"premiere fois":"1/an",
"une fois par an":"rare",
"quelques fois par an":"rare",
"parfois":"occasion",
"Première fois ":"1erFois",
"1ere fois":"1erFois",
"à l'occasion":"occasion",
"Jamais ":"jamais",
"rarement ":"rare",
"variable":"autre",
"2 fois par an":"autre",
"en cas de besoin":"autre",
"occasionnellement ":"occasion",
}
DicLang={"fr":"fr","en":"en"}

DicColl={
"testTitre":["nom donnée","dictionnaire modalité"],
"land":["*Lang_",DicLang],
"Qui êtes-vous ?":["*Profil_",DicProf],
"À quelle fréquence consultez-vous au moins une de ces plateformes ?":["*Frequence_",DicFrequentation],
"En tant qu'utilisateur des plateformes d'OpenEdition, êtes-vous :":["*ProfUtil_",DicProfUtil],
" [Trouvez-vous l'interface des plateformes des revues et livres simple d'utilisation (ergonomie, recherches, navigation, accessibilité) ?]":["itrfRe_",DicAvis],
" [Trouvez-vous l’interface des carnets de recherche simple d’utilisation (ergonomie, recherches, navigation, accessibilité) ?]":["ItrfCnt_",DicAvis],
" [Trouvez-vous l’interface de recherche des évènements sur Calenda simple d’utilisation (ergonomie, recherches, navigation, accessibilité) ?]":["ItrfCal_",DicAvis],
" [Le temps de téléchargement des pages web des plateformes et des documents annexes vous semble-t-il rapide ?]":["TpsTel_",DicAvis],
" [Trouvez-vous l’utilisation du nouveau moteur de recherche d’OpenEdition (http://search.openedition.org) intuitive ?]":["MoteurIntui_",DicAvis],
" [Trouvez-vous que les résultats du nouveau moteur de recherche d’OpenEdition sont pertinents ?]":["MoteurPert_",DicAvis],
" [Etes-vous satisfait de la diversité des contenus proposés ?]":["DiversCont_",DicAvis],
" [Parvenez-vous facilement à récupérer les formats détachables (PDF, ePub, Doc, etc.) de nos pages ?]":["FAcilForm_",DicAvis],
" [Trouvez-vous facilement les ressources d'OpenEdition sur les outils documentaires de votre institution (sites, portail, réseaux sociaux, etc) ?]":["OutilsDocInst_",DicAvis],
" [Trouvez-vous l’interface de suggestion des évènements de Calenda simple d’utilisation (ergonomie, recherches, navigation, accessibilité) ?]":["SuggestCal_",DicAvis],
" [Trouvez-vous que la réponse en assistance par mail et la FAQ de Calenda répondent à vos besoins ?]":["FAQ_",DicAvis],
" [Trouvez-vous l’interface administrateur des carnets de recherche simple d’utilisation (ergonomie, recherches, navigation, accessibilité) ?]":["AdminHyp_",DicAvis],
" [Les extensions ajoutées au logiciel WordPress, qu’utilisent les carnets de recherche Hypothèses, pour l’adapter au blogging scientifique et académique vous paraissent-elles pertinentes ?]":["OutilsWordP_",DicAvis],
" [Trouvez-vous que l’offre de formation WordPress pour Hypothèses proposée correspond à vos attentes / besoins ?]":["FormWordP_",DicAvis],
" [Trouvez-vous que la réponse en assistance pour Hypothèses, la Maison des carnets et la liste des carnetiers répondent à vos besoins ?]":["AssHyp_",DicAvis],
" [Trouvez-vous l’interface administrateur des revues et livres simple d’utilisation (ergonomie, recherches, navigation, accessibilité) ?]":["AdminBooks_",DicAvis],
" [Trouvez-vous que l’offre de formation Lodel pour OpenEdition Books et / ou OpenEdition Journals proposée correspond à vos attentes / besoins ?]":["FormLodel_",DicAvis],
" [Trouvez-vous que la réponse en assistance pour OpenEdition Journals et OpenEdition Books est assez rapide et répond à vos besoins ?]":["AssJourBooks_",DicAvis],
" [Etes-vous satisfait des services utilisateurs actuellement disponibles (Statistiques, Bilbo, services Freemium, etc.)]":["ServUtil_",DicAvis],
" [Si vous utilisez les dispositifs de la chaîne éditoriale OpenEdition pour le stylage, la constitution et le chargement de vos contenus éditoriaux (livres et/ou revues$en êtes vous satisfait?]":["StylageOE_",DicAvis],
" [Si vous utilisez les dispositifs de la chaîne éditoriale Métopes pour le stylage, la constitution et le chargement de vos contenus éditoriaux (livres et/ou revues$en êtes vous satisfait?]":["StylageMtp_",DicAvis],
"Quels degrés de satisfaction dans l'utilisation des ressources d'OpenEdition [Quel est votre degré de satisfaction global concernant OpenEdition? (ergonomie, contenus, facilité d’usage)]":["SatGlob_",DicAvis],
"Quels degrés de satisfaction dans l'utilisation des ressources d'OpenEdition [Les plateformes d’OpenEdition sont-elles simples d’utilisation ? (ergonomie, recherches, navigation, accessibilité, connexion pour télécharger les contenus acquis)]":["SatSimpl_",DicAvis],
"Quels degrés de satisfaction dans l'utilisation des ressources d'OpenEdition [Trouvez-vous l’utilisation du nouveau moteur de recherche d’OpenEdition (http://search.openedition.org) intuitive ?]":["SatMotIntuit_",DicAvis],
"Quels degrés de satisfaction dans l'utilisation des ressources d'OpenEdition [Trouvez-vous que les résultats du nouveau moteur de recherche d’OpenEdition soient pertinents ?]":["SatMotPert_",DicAvis],
"Quels degrés de satisfaction dans l'utilisation des ressources d'OpenEdition [Etes-vous satisfait des contenus proposés (pertinence, diversité, multilinguisme,etc.) par OpenEdition Books et OpenEdition Journals ?]":["SatDivers_",DicAvis],
"Quels degrés de satisfaction dans l'utilisation des ressources d'OpenEdition [Le temps de téléchargement des pages web des plateformes et des documents annexes vous semble-t-il rapide ?]":["SatTpsTel_",DicAvis],
"Quels degrés de satisfaction dans l'utilisation des ressources d'OpenEdition [Parvenez-vous facilement à récupérer les formats détachables (PDF, ePub, Doc, etc.) de nos pages ?]":["SatFormat_",DicAvis],
"Globalement, êtes-vous satisfait des services proposés par OpenEdition ?":["GlobServ_",DicAvis],
#"Quelles sont les disciplines que vous souhaiteriez voir renforcées ?":["DiscipRenf_",None],
"Connaissez-vous le programme freemium ?":["PremCon_",DicON],
"Si oui, en êtes-vous partenaires ? ":["PremPart_",DicPRem],
"Utilisez-vous les offres de services aux données numériques de Huma-Num (https://www.huma-num.fr/) ? [Hébergement Web]":["ServHeb_",DicON],
"Utilisez-vous les offres de services aux données numériques de Huma-Num (https://www.huma-num.fr/) ? [Stockage et partages Web sous ShareDocs]":["SerShareD_",DicON],
"Utilisez-vous les offres de services aux données numériques de Huma-Num (https://www.huma-num.fr/) ? [Stockage de données massives sous Huma-Num BoxArchivage (HNBox)]":["SerBox_",DicON],
"Utilisez-vous les offres de services aux données numériques de Huma-Num (https://www.huma-num.fr/) ? [Clés d’utilisation de licences logiciels (OCR, Photoscan, Oxygen, R-Studio, …, https://www.huma-num.fr/services-et-outils/traiter)]":["SerCle_",DicON],
"Utilisez-vous les offres de services aux données numériques de Huma-Num (https://www.huma-num.fr/) ? [Signalement et publication de données avec NAKALA, NAKALONA et ISIDORE]":["SerNakala_",DicON],
"Utilisez-vous les offres de services aux données numériques de Huma-Num (https://www.huma-num.fr/) ? [Je ne connaissais pas Huma-Num]":["SerHuman_",DicON],
#"Avec quels services / applications que vous utilisez fréquemment, aimeriez-vous que les services de Huma-Num soient (plus) facilement interopérables / intégrables ?":["InterOp_",none],
"Connaissez-vous les Consortiums labellisés par Huma-Num ?":["aaConsorHumn_",DicCon],



"Avez-vous connaissance des activités internationales de Huma-Num  ?":["aaInterHuman_",DicConInt],
"Seriez-vous intéressé par une information régulière sur ces activités ?":["aaInterFormHuman_",DicInteret],
"Huma-Num doit-il fournir des passerelles simples entre ses différents services de stockage des données (ShareDocs, NAKALA et HNBox) ?":["PassHuman_",DicPassHuman],
"En matière de connexion à des services numériques, utilisez-vous :":["ChoixConn_",DicChoixConn],
"Utilisez-vous les environnements de développement de R proposés par Huma-Num ?":["HumanR_",DicON],
"Vous ou votre programme de recherche, hébergez-vous un site Web sur Huma-Num ?":["HumanHheb_",DicON],
"Le site de la documentation Huma-Num (http://documentation.huma-num.fr) répond-il à vos attentes ?":["HumanDoc_",DicON],
"Souhaiteriez-vous que Huma-Num propose des formations spécifiques à ses services ?":["HumanFormSpe_",DicON],
"Utilisez-vous l’assistant de recherche ISIDORE ? [dans mes recherches bibliographiques]":["IsidRec_",DicON],
"Utilisez-vous l’assistant de recherche ISIDORE ? [pour lister ma production scientifique]":["IsidLisser_",DicON],
"Utilisez-vous l’assistant de recherche ISIDORE ? [pour partager ma bibliographie]":["IsidPart_",DicON],
"Utilisez-vous l’assistant de recherche ISIDORE ? [pour suivre mes collègues]":["IsidSuivr_",DicON],
"Utilisez-vous l’assistant de recherche ISIDORE ? [je ne connaissais pas ISIDORE]":["IsidConnpas_",DicON],
"Avez-vous activé le widget ISIDORE Suggestion dans votre(vos) carnet(s) de recherche sur Hypothèses ?":["IsiWidg_",DicIsiWid],
"La mise en place de ces services pour vous semble-t-elle intéressante ? [Sur OpenEdition, serait-il utile de développer un outil détecteur de plagiat ?]":["OutOEPlagiat_",DicOutils],
"La mise en place de ces services pour vous semble-t-elle intéressante ? [Sur OpenEdition, serait-il pertinent d’offrir la possibilité de récupérer des données externes (tableurs, données scientifiques, etc.) associées aux articles, billets, livres, événements ?]":["OutOEexterne_",DicOutils],
"La mise en place de ces services pour vous semble-t-elle intéressante ? [Sur OpenEdition, seriez-vous intéressé de télécharger les références bibliographiques aux formats BibTex, RIS ?]":["OutOEbib_",DicOutils],
"La mise en place de ces services pour vous semble-t-elle intéressante ? [Sur OpenEdition, serait-il utile d’avoir un compte utilisateur permettant de mémoriser votre profil,  vos recherches et vous proposant des suggestions de pages ?]":["OutOEprofil_",DicOutils],
"La mise en place de ces services pour vous semble-t-elle intéressante ? [Huma-Num devrait-il en plus de ses handles proposer un service d’attribution de DOI aux données ?]":["OutHumDoi_",DicOutils],
"La mise en place de ces services pour vous semble-t-elle intéressante ? [Huma-Num ou OpenEdition devrait - il fournir un service d’écriture partagé en ligne pour les articles et/ou data papers ?]":["OutHumEcrit_",DicOutils],
"La mise en place de ces services pour vous semble-t-elle intéressante ? [Huma-Num ou OpenEdition devrait il fournir un service de certification (horodatage) de dépôt des données ?]":["OutHumHorod_",DicOutils],
"La mise en place de ces services pour vous semble-t-elle intéressante ? [Amélioration de l’intégration des données (embeded) dans les articles et carnets de recherche ?]":["OutHypEmbed_",DicOutils],
"Connaissez-vous ces plateformes ?":["*ConnPltF_",DicPlateForme],
"nbPlat":["*nbPlat_",DicNombre],
"Signalez-vous nos contenus ? ":["*Signal_",DicSignal],
}

DicIdColl={}
ligne=""
x=1
Fichier=open("Table_complete.csv")
reader=csv.reader(Fichier,delimiter='\t')
for row in reader:
	nbeCol=len(row)
	if x==1:
		#print ("lit les titres")
		y=0
		for cel in row : 
			#print(cel)
			#time.sleep(3)
			if cel in DicColl :
				#print ('il a pris'+str(DicColl[cel]))
				nb=y
				DicIdColl[y]=DicColl[cel]
				ligne=ligne+";"+DicColl[cel][0]
			y=y+1
			x=2
		ligne=ligne+"\n"
		Fichier=open("donneesEncodees.csv","w")
		Fichier.write(ligne)
		Fichier.close()
		#print (DicIdColl)
		#time.sleep(3)
	else :
		ligne=""
		y=0
		#print(row)
		for cel in row:
			if y in DicIdColl:
				if cel!="":
					#print ("cel =="+cel+str(DicIdColl[y]))
					racine=DicIdColl[y][0]
					dic=DicIdColl[y][1]
					Dic=dic.copy()
					if cel in dic :
						modalite=dic[cel]
					else :
						modalite="autreChoix"
					ligne=ligne+';'+racine+modalite
				else :
					ligne=ligne+';'+''
			y=y+1
		ligne=ligne+'\n'
		Fichier=open("donneesEncodees.csv","a")
		Fichier.write(ligne)
		Fichier.close()



			

