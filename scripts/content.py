SITE_URL = "https://arthinez.netlify.app"

PERSON = {
    "name": "Tolotra Anthony RANDRIAMBOLOLONA",
    "short": "Tolotra Anthony",
    "alias": "Arthinez",
    "headline": {
        "fr": "Développeur Full-Stack",
        "en": "Full-Stack Developer",
    },
    "tagline": {
        "fr": "Développeur full-stack · Cloud & DevOps · 42 Antananarivo · Formateur certifié AXIAN University",
        "en": "Full-Stack Developer · Cloud & DevOps · 42 Antananarivo · Certified Trainer at AXIAN University",
    },
    "location": "Antananarivo, Madagascar",
    "email": "dinandrianom@gmail.com",
    "cv": "/assets/cv_anthony.pdf",
    "social": {
        "github": "https://github.com/Hynoht",
        "linkedin": "https://www.linkedin.com/in/tolotra-anthony/",
    },
    "languages": {"fr": ["Français", "Anglais", "Malgache"], "en": ["French", "English", "Malagasy"]},
}


EXPERIENCES = [
    {
        "id": "hango",
        "project": "hango-scraping",
        "group": "work",
        "title": {"fr": "Développeur junior", "en": "Junior Developer"},
        "org": "Hango",
        "start": (2026, 5),
        "end": None,
        "location": None,
        "type": {"fr": "Emploi", "en": "Job"},
        "summary": {
            "fr": "Développement de la plateforme de données de Hango : elle collecte sur le web les informations d'établissements et d'événements, les nettoie, les consolide, puis les publie sur la plateforme.",
            "en": "Building Hango's data platform: it collects venue and event information from the web, cleans and consolidates it, then publishes it to the platform.",
        },
        "highlights": [
            {"fr": "Collecte automatisée des sites web d'établissements et de leurs événements",
             "en": "Automated collection of venue websites and their events"},
            {"fr": "Nettoyage des données importées et consolidation en une fiche unique par établissement",
             "en": "Cleaning of imported data and consolidation into a single record per venue"},
            {"fr": "Tableau de bord d'administration pour suivre les collectes et corriger les fiches",
             "en": "Admin dashboard to monitor collection runs and correct records"},
            {"fr": "Publication des données consolidées vers la plateforme Hango",
             "en": "Publication of the consolidated data to the Hango platform"},
        ],
        "tech": [],
        "image": None,
    },
    {
        "id": "hango-front",
        "url": "https://app.hango.ch",
        "group": "work",
        "title": {"fr": "Développeur Front-End", "en": "Front-End Developer"},
        "org": "Hango",
        "start": (2026, 1),
        "end": (2026, 3),
        "location": None,
        "type": {"fr": "Emploi", "en": "Job"},
        "summary": {
            "fr": "Développement de l'interface web d'une plateforme dédiée à la découverte et à la mise en avant des événements en Suisse, permettant aux utilisateurs de trouver facilement des soirées, des sorties et des événements culturels.",
            "en": "Built the web interface of a platform for discovering and promoting events in Switzerland, helping users easily find parties, outings and cultural events.",
        },
        "highlights": [
            {"fr": "Conception et développement d'interfaces web modernes, intuitives et responsive",
             "en": "Designed and built modern, intuitive and responsive web interfaces"},
            {"fr": "Création de pages de présentation des événements et intégration de fonctionnalités de recherche et de filtrage",
             "en": "Created event pages and integrated search and filtering features"},
            {"fr": "Amélioration de l'expérience utilisateur, de la navigation et de la cohérence visuelle de la plateforme",
             "en": "Improved the platform's user experience, navigation and visual consistency"},
            {"fr": "Optimisation des performances et contribution au référencement naturel (SEO) des pages",
             "en": "Optimized performance and contributed to the pages' search engine optimization (SEO)"},
        ],
        "note": {
            "fr": "Autonomie et organisation : projet mené en parallèle de mes études à 42 Antananarivo et de mon stage professionnel, en conciliant développement web, apprentissage technique et responsabilités professionnelles.",
            "en": "Autonomy and organization: delivered alongside my studies at 42 Antananarivo and my internship, balancing web development, technical learning and professional responsibilities.",
        },
        "tech": [],
        "image": None,
    },
    {
        "id": "yas",
        "project": "keycloak-sso",
        "group": "work",
        "title": {"fr": "Stagiaire intégration", "en": "Integration Intern"},
        "org": "Yas Madagascar",
        "start": (2026, 3),
        "end": (2026, 7),
        "location": "Galaxy Andraharo, Antananarivo",
        "type": {"fr": "Stage", "en": "Internship"},
        "summary": {
            "fr": "Conception et déploiement d'un socle d'identité et d'API sur Kubernetes : authentification unique (SSO) avec Keycloak et contrôle d'accès appliqué par une passerelle d'API devant une API REST existante.",
            "en": "Designed and deployed an identity and API foundation on Kubernetes: single sign-on (SSO) with Keycloak and access control enforced by an API gateway in front of an existing REST API.",
        },
        "highlights": [
            {"fr": "Passerelle d'API Apache APISIX comme seul point d'entrée : elle valide le jeton (OpenID Connect) puis l'autorisation (UMA 2.0) auprès de Keycloak avant de router la requête",
             "en": "Apache APISIX API gateway as the single entry point: it validates the token (OpenID Connect), then the authorization (UMA 2.0) with Keycloak before routing the request"},
            {"fr": "Keycloak configuré de bout en bout : realm, clients, rôles, groupes et utilisateurs",
             "en": "Keycloak configured end to end: realm, clients, roles, groups and users"},
            {"fr": "Secrets centralisés dans HashiCorp Vault et injectés dans les pods au démarrage, sans mot de passe dans les conteneurs",
             "en": "Secrets centralized in HashiCorp Vault and injected into pods at startup, with no password inside containers"},
            {"fr": "Infrastructure décrite en code avec Terraform et Helm, déployée en une commande sur un cluster Kubernetes de démonstration",
             "en": "Infrastructure described as code with Terraform and Helm, deployed with one command on a demonstration Kubernetes cluster"},
        ],
        "tech": ["Keycloak", "Kubernetes", "APISIX", "HashiCorp Vault", "Terraform", "Helm", "PostgreSQL"],
        "image": None,
    },
    {
        "id": "42-transcender",
        "project": "transcendence",
        "group": "school",
        "title": "Transcender",
        "org": "42 Antananarivo",
        "start": (2026, 3),
        "end": None,
        "location": "Antananarivo",
        "type": {"fr": "Cursus", "en": "Curriculum"},
        "summary": {
            "fr": "Étape du cursus 42 atteinte après la validation du Tronc Commun, clôturé par le projet Transcendence.",
            "en": "42 curriculum stage reached after completing the Common Core, concluded by the Transcendence project.",
        },
        "highlights": [],
        "tech": [],
        "image": None,
    },
    {
        "id": "42-cadet",
        "group": "school",
        "title": {"fr": "Cadet — Tronc Commun", "en": "Cadet — Common Core"},
        "org": "42 Antananarivo",
        "start": (2024, 2),
        "end": (2026, 3),
        "location": "Antananarivo",
        "type": {"fr": "Cursus", "en": "Curriculum"},
        "summary": {
            "fr": "Formation au sein de 42, école reconnue pour sa pédagogie 100 % pratique et collaborative : résolution de problèmes complexes par projets, en peer-learning, avec des bases solides en C, Linux et algorithmique.",
            "en": "Training at 42, a school known for its fully hands-on, peer-to-peer pedagogy: solving complex problems through projects, with solid foundations in C, Linux and algorithms.",
        },
        "highlights": [],
        "tech": ["C", "C++", "Linux", {"fr": "Algorithmique", "en": "Algorithms"}],
        "image": None,
    },
]


BDE_ROLES = [
    {
        "title": {"fr": "Trésorier", "en": "Treasurer"},
        "start": (2024, 3),
        "end": (2026, 9),
        "summary": {
            "fr": "Gestion saine et transparente des finances pour permettre au BDE de mener ses projets et d'offrir aux étudiants des événements et services de qualité (sorties, ateliers, conférences).",
            "en": "Sound and transparent financial management so the Student Council could run its projects and offer students quality events and services (outings, workshops, talks).",
        },
    },
    {
        "title": {"fr": "Responsable communication", "en": "Communications Manager"},
        "start": (2025, 3),
        "end": (2026, 9),
        "summary": {
            "fr": "Communication interne entre le BDE et les étudiants, et gestion des réseaux sociaux du BDE.",
            "en": "Internal communication between the Student Council and students, and management of its social media.",
        },
    },
]

BDE = {
    "id": "bde",
    "org": {"fr": "Bureau des Étudiants — 42 Antananarivo", "en": "Student Council (BDE) — 42 Antananarivo"},
    "start": (2024, 3),
    "end": (2026, 9),
    "skills": [
        {"fr": "Gestion financière", "en": "Financial management"},
        {"fr": "Communication", "en": "Communication"},
        {"fr": "Organisation d'événements", "en": "Event organization"},
        {"fr": "Travail d'équipe", "en": "Teamwork"},
    ],
    "image": {
        "src": "beyond-the-game", "w": 800, "h": 600, "sizes": [480, 800],
        "alt": {"fr": "Étudiants réunis autour des postes de jeu lors de l'événement Beyond the Game organisé par le BDE de 42 Antananarivo",
                "en": "Students gathered around gaming stations at the Beyond the Game event run by the 42 Antananarivo Student Council"},
    },
}

EVENTS = [
    {
        "id": "beyond-the-game",
        "title": "Beyond the Game",
        "date": {"fr": "22 novembre 2025", "en": "November 22, 2025"},
        "iso": "2025-11-22",
        "place": "42 Antananarivo, Galaxy Andraharo",
        "partners": ["Mass'in", "Malagasy Federation of Esports", "Yas Madagascar", "SOKA"],
        "summary": {
            "fr": "Journée gaming organisée par le BDE : tournois Tekken 8 et FC25, présentation de jeux créés par des étudiants de 42 et free play.",
            "en": "Gaming day run by the Student Council: Tekken 8 and FC25 tournaments, showcase of games made by 42 students and free play.",
        },
        "image": {
            "src": "beyond-the-game-affiche", "w": 480, "h": 605, "sizes": [480], "pos": "50% 30%",
            "alt": {"fr": "Affiche de l'événement Beyond the Game du 22 novembre 2025 à 42 Antananarivo",
                    "en": "Poster for the Beyond the Game event on November 22, 2025 at 42 Antananarivo"},
        },
    },
    {
        "id": "bcode-mada",
        "title": "BCode Mada",
        "date": {"fr": "20 juin 2026", "en": "June 20, 2026"},
        "iso": "2026-06-20",
        "place": "42 Antananarivo",
        "summary": {
            "fr": "Tournoi de programmation organisé avec AlgoMada, accueilli par 42 Antananarivo avec le soutien officiel de Yas.",
            "en": "Programming contest organized with AlgoMada, hosted by 42 Antananarivo with official support from Yas.",
        },
        "image": {
            "src": "bcode-mada", "w": 800, "h": 800, "sizes": [480, 800], "pos": "50% 35%",
            "alt": {"fr": "Affiche du tournoi de programmation BCode Mada du 20 juin 2026",
                    "en": "Poster for the BCode Mada programming contest on June 20, 2026"},
        },
    },
    {
        "id": "trail-kvaa-2025",
        "title": "Trail KVAA 2025",
        "date": {"fr": "2025", "en": "2025"},
        "iso": "2025",
        "place": {"fr": "Station forestière d'Angavokely", "en": "Angavokely forest station"},
        "summary": {
            "fr": "Participation au trail avec l'équipe du BDE 404.42 et aide à l'organisation : une expérience humaine faite de rencontres, de sourires et de convivialité.",
            "en": "Took part in the trail with the 404.42 Student Council team and helped with the organization: a human experience full of encounters, smiles and friendliness.",
        },
        "link": "https://www.facebook.com/permalink.php?story_fbid=pfbid0cHuTBYfyiXwv8aD8KywzuStXsVkCkqmMMdAPs3tmAMPQQxPJ2e3m2XqDPhn5tvkKl&id=61559375627522",
        "image": {
            "src": "trail-kvaa-2025", "w": 480, "h": 599, "sizes": [480], "pos": "50% 50%",
            "alt": {"fr": "L'équipe du BDE 404.42 sous la banderole d'arrivée du trail KVAA 2025, à la station forestière d'Angavokely",
                    "en": "The 404.42 Student Council team under the finish banner of the KVAA 2025 trail at the Angavokely forest station"},
        },
    },
]

TRAININGS = [
    {
        "id": "parklife",
        "org": "Parklife",
        "title": {"fr": "Formateur — initiation à l'informatique", "en": "Trainer — introduction to computing"},
        "sessions": [
            {"start": (2024, 11), "end": (2024, 12),
             "text": {"fr": "Formation d'initiation à l'informatique pour le personnel de Parklife : les bases essentielles pour mieux maîtriser les outils numériques au quotidien.",
                      "en": "Introductory computer training for Parklife staff: the essential basics to use digital tools confidently every day."}},
            {"start": (2025, 5), "end": (2025, 7),
             "text": {"fr": "Deuxième session approfondissant les notions de la première formation, pour rendre les participants plus autonomes.",
                      "en": "A second session deepening the first training's content to make participants more autonomous."}},
        ],
        "impact": {"fr": "130 collaborateurs formés", "en": "130 employees trained"},
        "skills": [{"fr": "Pédagogie", "en": "Teaching"}, {"fr": "Accessibilité numérique", "en": "Digital inclusion"}],
        "image": {
            "src": "formation-parklife", "w": 480, "h": 638, "sizes": [480], "pos": "50% 55%",
            "alt": {"fr": "Participants de la formation Parklife sur les postes informatiques de 42 Antananarivo",
                    "en": "Parklife training participants at the 42 Antananarivo computer lab"},
        },
    },
    {
        "id": "grandir-dignement",
        "org": "Grandir Dignement Madagascar",
        "title": {"fr": "Formateur — numérique et IA", "en": "Trainer — digital skills and AI"},
        "sessions": [
            {"start": (2025, 12), "end": (2025, 12),
             "text": {"fr": "Deux jours de formation pour initier des jeunes à l'informatique et à l'usage d'Internet, dans le cadre d'un projet à impact social.",
                      "en": "Two training days introducing young people to computers and the Internet, as part of a social impact project."}},
            {"start": (2026, 1), "end": (2026, 1),
             "text": {"fr": "Deuxième formation : concepts clés de l'intelligence artificielle, techniques de prompting et bonnes pratiques éthiques, pour développer esprit critique et autonomie.",
                      "en": "Second training: key AI concepts, prompting techniques and ethical practices, to build critical thinking and autonomy."}},
        ],
        "impact": {"fr": "Une quinzaine de jeunes accompagnés", "en": "Around fifteen young people trained"},
        "skills": [{"fr": "Pédagogie", "en": "Teaching"}, {"fr": "IA & prompting", "en": "AI & prompting"}],
        "image": {
            "src": "formation-grandir-dignement", "w": 480, "h": 640, "sizes": [480], "pos": "50% 30%",
            "alt": {"fr": "Un jeune participant prend la parole au micro à 42 Antananarivo",
                    "en": "A young participant speaking into a microphone at 42 Antananarivo"},
        },
    },
]


PROJECT_FILTERS = [
    ("all", {"fr": "Tous", "en": "All"}),
    ("school", {"fr": "Cursus 42", "en": "42 curriculum"}),
    ("work", {"fr": "Professionnel", "en": "Professional"}),
    ("hackathon", {"fr": "Hackathons", "en": "Hackathons"}),
]

PROJECTS = [
    {
        "id": "hango-scraping",
        "cat": "work",
        "title": {"fr": "Scraping et enrichissement d'événements", "en": "Event scraping and enrichment"},
        "context": {"fr": "Hango, 2026 — en cours", "en": "Hango, 2026 — in progress"},
        "summary": {
            "fr": "Plateforme de données de Hango : elle collecte sur le web les informations d'établissements et d'événements, les nettoie, les consolide, puis les publie sur la plateforme.",
            "en": "Hango's data platform: it collects venue and event information from the web, cleans and consolidates it, then publishes it to the platform.",
        },
        "points": [
            {"fr": "Collecte automatisée des sites web d'établissements et de leurs événements",
             "en": "Automated collection of venue websites and their events"},
            {"fr": "Nettoyage des données importées et consolidation en une fiche unique par établissement",
             "en": "Cleaning of imported data and consolidation into a single record per venue"},
            {"fr": "Tableau de bord d'administration pour suivre les collectes et corriger les fiches",
             "en": "Admin dashboard to monitor collection runs and correct records"},
            {"fr": "Publication des données consolidées vers la plateforme Hango",
             "en": "Publication of the consolidated data to the Hango platform"},
        ],
        "tech": [{"fr": "Scraping", "en": "Web scraping"}, {"fr": "Nettoyage de données", "en": "Data cleaning"}, {"fr": "Tableau de bord", "en": "Dashboard"}],
        "links": [],
        "icon": "database",
    },
    {
        "id": "keycloak-sso",
        "cat": "work",
        "title": {"fr": "Authentification centralisée Keycloak", "en": "Centralized authentication with Keycloak"},
        "context": {"fr": "Stage — Yas Madagascar, 2026", "en": "Internship — Yas Madagascar, 2026"},
        "summary": {
            "fr": "Socle d'identité et d'API déployé sur Kubernetes pendant mon stage : authentification unique (SSO) avec Keycloak et contrôle d'accès appliqué par une passerelle d'API devant une API REST existante.",
            "en": "Identity and API foundation deployed on Kubernetes during my internship: single sign-on (SSO) with Keycloak and access control enforced by an API gateway in front of an existing REST API.",
        },
        "points": [
            {"fr": "Passerelle d'API Apache APISIX comme seul point d'entrée : elle valide le jeton (OpenID Connect) puis l'autorisation (UMA 2.0) auprès de Keycloak avant de router la requête",
             "en": "Apache APISIX API gateway as the single entry point: it validates the token (OpenID Connect), then the authorization (UMA 2.0) with Keycloak before routing the request"},
            {"fr": "Keycloak configuré de bout en bout : realm, clients, rôles, groupes et utilisateurs",
             "en": "Keycloak configured end to end: realm, clients, roles, groups and users"},
            {"fr": "Secrets centralisés dans HashiCorp Vault et injectés dans les pods au démarrage, sans mot de passe dans les conteneurs",
             "en": "Secrets centralized in HashiCorp Vault and injected into pods at startup, with no password inside containers"},
            {"fr": "Infrastructure décrite en code avec Terraform et Helm, déployée en une commande sur un cluster Kubernetes de démonstration",
             "en": "Infrastructure described as code with Terraform and Helm, deployed with one command on a demonstration Kubernetes cluster"},
        ],
        "tech": ["Keycloak", "Kubernetes", "APISIX", "HashiCorp Vault", "Terraform", "Helm", "PostgreSQL"],
        "links": [],
        "icon": "shield",
    },
    {
        "id": "transcendence",
        "cat": "school",
        "title": "Transcendence",
        "context": {"fr": "Projet de fin de Tronc Commun — 42", "en": "Common Core final project — 42"},
        "summary": {
            "fr": "Plateforme web immobilière : APIs REST sécurisées avec authentification et contrôle d'accès, gestion des utilisateurs, des réservations et d'un système de crédits. Défis : modélisation des données avec Prisma et conteneurisation complète avec Docker.",
            "en": "Real estate web platform: secure REST APIs with authentication and access control, user management, reservations and a credit system. Challenges: data modeling with Prisma and full containerization with Docker.",
        },
        "tech": ["TypeScript", "Fastify", "Prisma", "Docker"],
        "links": [("github", "https://github.com/Hynoht/transcendences")],
        "language": "TypeScript",
        "icon": "code",
    },
    {
        "id": "webserv",
        "cat": "school",
        "title": "Webserv",
        "context": {"fr": "Cursus 42 — réseau", "en": "42 curriculum — networking"},
        "summary": {
            "fr": "Serveur HTTP/1.1 écrit en C++ from scratch, sans bibliothèque externe : parsing du protocole, méthodes GET, POST et DELETE, clients simultanés gérés en I/O non bloquantes.",
            "en": "HTTP/1.1 server written in C++ from scratch with no external library: protocol parsing, GET, POST and DELETE methods, concurrent clients handled with non-blocking I/O.",
        },
        "tech": ["C++", "HTTP/1.1", {"fr": "Sockets", "en": "Sockets"}],
        "links": [("github", "https://github.com/Hynoht/webserv")],
        "language": "C++",
        "icon": "server",
    },
    {
        "id": "inception",
        "cat": "school",
        "title": "Inception",
        "context": {"fr": "Cursus 42 — administration système", "en": "42 curriculum — system administration"},
        "summary": {
            "fr": "Infrastructure multi-conteneurs orchestrée avec Docker Compose : chaque service tourne dans une image personnalisée écrite from scratch, sans images du Docker Hub. Défis : réseau inter-conteneurs, persistance des données et durcissement de la configuration.",
            "en": "Multi-container infrastructure orchestrated with Docker Compose: every service runs in a custom image written from scratch, without Docker Hub images. Challenges: inter-container networking, data persistence and configuration hardening.",
        },
        "tech": ["Docker", "Docker Compose", "Linux", "NGINX"],
        "links": [("github", "https://github.com/Hynoht/inception")],
        "icon": "box",
    },
    {
        "id": "hackathon-42",
        "cat": "hackathon",
        "title": {"fr": "Hackathon interne 42 — 4e place", "en": "42 internal hackathon — 4th place"},
        "context": {"fr": "Compétition en équipe — 42 Antananarivo, 27 juin 2024", "en": "Team competition — 42 Antananarivo, June 27, 2024"},
        "summary": {
            "fr": "Prototypage rapide et travail d'équipe sous contrainte de temps, dans un environnement compétitif.",
            "en": "Rapid prototyping and teamwork under time pressure in a competitive setting.",
        },
        "tech": [],
        "links": [("details", "https://hackathon42.netlify.app/")],
        "image": {
            "src": "hackathon-42", "w": 1200, "h": 900, "sizes": [640, 1200], "pos": "50% 50%",
            "alt": {"fr": "L'équipe lauréate du hackathon interne de 42 Antananarivo posant devant une bannière Telma",
                    "en": "The 42 Antananarivo internal hackathon team posing in front of a Telma banner"},
        },
    },
    {
        "id": "stupid-hackathon",
        "cat": "hackathon",
        "title": {"fr": "Prix Homer Simpson — Stupid Hackathon", "en": "Homer Simpson Award — Stupid Hackathon"},
        "context": {"fr": "Distinction", "en": "Award"},
        "summary": {
            "fr": "Récompense du meilleur pitch de projet.",
            "en": "Awarded for the best project pitch.",
        },
        "tech": [],
        "links": [],
        "icon": "trophy",
    },
]


SKILL_GROUPS = [
    {
        "id": "web",
        "icon": "code",
        "title": {"fr": "Développement web & full-stack", "en": "Web & full-stack development"},
        "items": ["TypeScript", "JavaScript", "Node.js", "Fastify", "Next.js", "Prisma ORM", "PostgreSQL", "HTML", "CSS"],
        "context": {
            "fr": "TypeScript, Fastify, Prisma et PostgreSQL sur Transcendence, projet final du Tronc Commun de 42 ; développement d'interfaces web chez Hango depuis janvier 2026.",
            "en": "TypeScript, Fastify, Prisma and PostgreSQL on Transcendence, the 42 Common Core final project; web interface development at Hango since January 2026.",
        },
    },
    {
        "id": "devops",
        "icon": "cloud",
        "title": {"fr": "Cloud, DevOps & sécurité", "en": "Cloud, DevOps & security"},
        "items": ["Docker", "Docker Compose", "Kubernetes", "Keycloak", "APISIX", "HashiCorp Vault", "Terraform", "Helm", "NGINX"],
        "context": {
            "fr": "Docker, Docker Compose et NGINX sur Inception ; Keycloak, APISIX, Vault, Terraform et Helm sur Kubernetes pendant mon stage d'intégration chez Yas Madagascar (mars – juillet 2026).",
            "en": "Docker, Docker Compose and NGINX on Inception; Keycloak, APISIX, Vault, Terraform and Helm on Kubernetes during my integration internship at Yas Madagascar (March – July 2026).",
        },
    },
    {
        "id": "systems",
        "icon": "cpu",
        "title": {"fr": "Programmation système", "en": "Systems programming"},
        "items": ["C", "C++", "Linux / Unix", {"fr": "Algorithmique", "en": "Algorithms"}, "HTTP / sockets"],
        "context": {
            "fr": "C, C++ et Linux pendant le Tronc Commun de 42 (février 2024 – mars 2026), dont un serveur HTTP/1.1 écrit en C++98 pour Webserv.",
            "en": "C, C++ and Linux throughout the 42 Common Core (February 2024 – March 2026), including an HTTP/1.1 server written in C++98 for Webserv.",
        },
    },
    {
        "id": "soft",
        "icon": "users",
        "title": {"fr": "Compétences transverses", "en": "Soft skills"},
        "items": [
            {"fr": "Conception et animation de formations", "en": "Training design and delivery"},
            {"fr": "Communication", "en": "Communication"},
            {"fr": "Gestion financière associative", "en": "Non-profit financial management"},
            {"fr": "Organisation d'événements", "en": "Event organization"},
            {"fr": "Travail d'équipe & peer-learning", "en": "Teamwork & peer learning"},
        ],
        "context": {
            "fr": "Certification « Concevoir et animer des formations » (AXIAN University, juillet 2024), quatre sessions de formation animées et deux mandats au BDE de 42 Antananarivo.",
            "en": "“Designing and delivering training” certification (AXIAN University, July 2024), four training sessions delivered and two roles on the 42 Antananarivo Student Council.",
        },
    },
]


LEARNING = {"Kubernetes"}

FEATURED_TECH = [("c", "C"), ("cpp", "C++"), ("docker", "Docker"), ("linux", "Linux")]


EDUCATION = [
    {
        "org": "42 Antananarivo",
        "title": {"fr": "Technologie informatique — Cadet puis Transcender", "en": "Computer technology — Cadet, then Transcender"},
        "period": {"fr": "Depuis février 2024", "en": "Since February 2024"},
    },
    {
        "org": "AXIAN University",
        "title": {"fr": "Certification « Concevoir et animer des formations »", "en": "Certification “Designing and delivering training”"},
        "period": {"fr": "Juillet 2024", "en": "July 2024"},
        "iso": "2024-07",
    },
]

INTERESTS = [
    {"icon": "shield", "title": {"fr": "Cybersécurité", "en": "Cybersecurity"},
     "text": {"fr": "La protection des systèmes et des informations, de l'authentification à l'infrastructure.",
              "en": "Protecting systems and information, from authentication to infrastructure."}},
    {"icon": "cloud", "title": {"fr": "Cloud & DevOps", "en": "Cloud & DevOps"},
     "text": {"fr": "Conteneurisation, orchestration et déploiement d'applications fiables.",
              "en": "Containerization, orchestration and reliable application delivery."}},
    {"icon": "chart", "title": {"fr": "Data science", "en": "Data science"},
     "text": {"fr": "Allier compétences techniques et pensée analytique pour tirer des enseignements des données.",
              "en": "Combining technical skills and analytical thinking to extract insights from data."}},
]


SCHOOL_URL = "https://42antananarivo.mg/"
NETWORK_URL = "https://42.fr/"

# Page « Cursus 42 » : une fiche par projet, rédigée à partir du code des dépôts.
CURSUS_PROJECTS = [
    {
        "id": "webserv",
        "title": "Webserv",
        "kicker": {"fr": "Réseau · C++98 · projet en binôme", "en": "Networking · C++98 · pair project"},
        "goal": {
            "fr": "Écrire son propre serveur HTTP/1.1 en C++98, sans bibliothèque externe, capable de servir un vrai site dans un navigateur.",
            "en": "Write an HTTP/1.1 server in C++98 with no external library, able to serve a real website to a browser.",
        },
        "built": [
            {"fr": "Fichier de configuration inspiré de NGINX : plusieurs serveurs et ports, blocs location, méthodes autorisées, autoindex, pages d'erreur, taille maximale du corps et redirections.",
             "en": "NGINX-style configuration file: several servers and ports, location blocks, allowed methods, autoindex, error pages, maximum body size and redirects."},
            {"fr": "Parseur de configuration avec validation des directives et gestion des erreurs, accompagné de fichiers de configuration de test.",
             "en": "Configuration parser with directive validation and error handling, shipped with test configuration files."},
            {"fr": "Méthodes GET, POST et DELETE, envoi de fichiers en multipart/form-data et corps de requête en transfert « chunked ».",
             "en": "GET, POST and DELETE methods, multipart/form-data file uploads and chunked request bodies."},
            {"fr": "Exécution de scripts CGI (PHP) dans un processus séparé, avec fork et execve.",
             "en": "CGI script execution (PHP) in a separate process, using fork and execve."},
            {"fr": "Une seule boucle poll() pour suivre tous les clients connectés en même temps.",
             "en": "A single poll() loop to follow every connected client at the same time."},
        ],
        "stack": ["C++98", "HTTP/1.1", "Sockets", "poll()", "CGI"],
        "repo": "https://github.com/Hynoht/webserv",
    },
    {
        "id": "inception",
        "title": "Inception",
        "kicker": {"fr": "Administration système · Docker", "en": "System administration · Docker"},
        "goal": {
            "fr": "Monter une petite infrastructure web complète avec Docker Compose, en construisant soi-même chaque image au lieu d'utiliser des images de service toutes faites.",
            "en": "Build a small but complete web infrastructure with Docker Compose, writing every image yourself instead of pulling ready-made service images.",
        },
        "built": [
            {"fr": "NGINX comme unique point d'entrée, en HTTPS seulement (TLS 1.2, port 443).",
             "en": "NGINX as the single entry point, HTTPS only (TLS 1.2, port 443)."},
            {"fr": "WordPress avec PHP-FPM et MariaDB, chacun dans son conteneur, installés et configurés par script avec WP-CLI.",
             "en": "WordPress with PHP-FPM and MariaDB, each in its own container, installed and configured by script with WP-CLI."},
            {"fr": "Toutes les images construites à partir de Debian Bullseye avec mes propres Dockerfile.",
             "en": "Every image built from Debian Bullseye with my own Dockerfiles."},
            {"fr": "Mots de passe transmis par Docker secrets, données conservées dans des volumes, réseau bridge dédié.",
             "en": "Passwords passed through Docker secrets, data kept in volumes, a dedicated bridge network."},
            {"fr": "Bonus : cache Redis pour WordPress, serveur FTP (vsftpd), Adminer, phpMyAdmin et un site statique.",
             "en": "Bonus: Redis cache for WordPress, an FTP server (vsftpd), Adminer, phpMyAdmin and a static site."},
        ],
        "stack": ["Docker", "Docker Compose", "NGINX", "MariaDB", "WordPress", "Redis", "Debian"],
        "repo": "https://github.com/Hynoht/inception",
    },
    {
        "id": "transcendence",
        "title": {"fr": "Transcendence — Trust Estate MG", "en": "Transcendence — Trust Estate MG"},
        "kicker": {"fr": "Projet final du Tronc Commun · web full-stack", "en": "Common Core final project · full-stack web"},
        "goal": {
            "fr": "Trust Estate MG est une place de marché immobilière pensée pour Madagascar, fondée sur la « confiance progressive » : profils vérifiés, signaux de sérieux et réservation de visite.",
            "en": "Trust Estate MG is a real estate marketplace designed for Madagascar and built on “progressive trust”: verified profiles, signals of seriousness and visit booking.",
        },
        "built": [
            {"fr": "Architecture en microservices derrière une passerelle NGINX : authentification, annonces, réservations, crédits et assistant IA.",
             "en": "Microservice architecture behind an NGINX gateway: authentication, listings, reservations, credits and an AI assistant."},
            {"fr": "Service d'authentification en Fastify et TypeScript : inscription, connexion, jeton d'accès JWT de 15 minutes et jeton de rafraîchissement de 7 jours.",
             "en": "Authentication service in Fastify and TypeScript: sign-up, login, a 15-minute JWT access token and a 7-day refresh token."},
            {"fr": "Vérification de l'adresse e-mail, mot de passe oublié avec limitation de débit et connexion avec Google (OAuth).",
             "en": "Email verification, rate-limited password reset and Google sign-in (OAuth)."},
            {"fr": "Modèle de données Prisma et PostgreSQL : utilisateurs, rôles, score de confiance et solde de crédits.",
             "en": "Prisma and PostgreSQL data model: users, roles, trust score and credit balance."},
            {"fr": "Spécifications rédigées dans le dépôt : parcours acheteur et vendeur, contrats d'API et modèles de données.",
             "en": "Specifications written in the repository: buyer and seller journeys, API contracts and data models."},
        ],
        "stack": ["TypeScript", "Fastify", "Prisma", "PostgreSQL", "Next.js", "NGINX", "Docker"],
        "repo": "https://github.com/Hynoht/transcendences",
    },
]
