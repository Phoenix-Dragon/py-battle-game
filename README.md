GearRoyer - Système de Combat Python (Orienté Objet)

🎯 Aperçu du ProjetGearRoyer est un projet de simulation de combat simple développé en Python, 
utilisant les principes de la Programmation Orientée Objet (POO). 

Il est conçu pour modéliser des personnages, leurs équipements (armes et armures) et les interactions de combat au sein d'une arène.Le but principal est de comprendre et de pratiquer l'encapsulation, l'héritage et la gestion de l'état (HP, statut, etc.) entre différentes classes

.📁 Structure des Fichiers
Le projet est organisé en modules pour séparer clairement les responsabilités :
.  
├── main.py                 # Point d'entrée du programme et scénario de test.  
├── characters/  
│   ├── character.py        # Classe de base pour tous les personnages.  
│   ├── barbarian.py        # (Non implémenté, mais prévu) Classe fille héritant de Character.  
│   └── wizard.py           # (Non implémenté, mais prévu) Classe fille héritant de Character.  
├── gears/  
│   ├── weapon.py           # Classe gérant les propriétés des armes (dégâts).  
│   └── armor.py            # Classe gérant les propriétés des armures (défense).   
└── rooms/  
    └── arena.py            # Classe gérant la logique du combat entre deux personnages.  


🧩 Classes Principales

1. Character (dans characters/character.py)
Cette classe est le cœur du projet. Elle définit les attributs fondamentaux de tout participant au combat :
- Attributs : name, hp (points de vie), weapon (objet Weapon), armor (objet Armor), speed, is_alive, status.
- Méthodes clés :
  -__init__: Initialise le personnage avec ses équipements.
  - attack(self, other): Calcule et applique les dégâts de l'attaquant à la cible (other).
  - damage_taken(self, damage): Gère la réduction des PV du personnage après avoir subi une attaque.
2. Weapon (dans gears/weapon.py)
Une classe simple qui définit l'arme :
- Attributs : name, damage (valeur des dégâts bruts).
3. Armor (dans gears/armor.py)
Une classe simple qui définit l'armure :
- Attributs : name, defence (valeur de défense ou de réduction des dégâts).
4. Arena (dans rooms/arena.py)
Cette classe est le moteur de la simulation :
- Attributs : first_character, second_character.
- Méthode clé :
  - fight(): Contient la boucle principale du combat (tour par tour) jusqu'à ce qu'un personnage atteigne 0 PV.

🚀 Comment Lancer : 
Assurez-vous d'avoir Python installé.

(Optionnel) Installez le package sty si vous souhaitez utiliser les couleurs dans la console :pip install sty

Exécutez le point d'entrée : python main.py
