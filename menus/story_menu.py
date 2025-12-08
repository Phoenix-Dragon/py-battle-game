from time import sleep as pause
from os import system as clear
from sty import fg

class Story_menu:
    
    def __init__(self, player):
        self.player = player
        
    def start_story(self):
        clear('cls')
        print(fg(255, 255, 0) + "=== CHAPITRE 1 : L'ÉVEIL ===" + fg.rs)
        pause(2)
        print("\nVous vous réveillez en sursaut alors qu'un homme en tunique court droit vers vous.")
        print(f"--- 'Te voilà enfin {self.player.name} ! Je t'ai cherché partout.'")
        print("Il se met à vous tirer par le bras à travers la foule...")
        pause(4)
        print("\nVous repartez dans la direction d'où l'homme est venu.")
        print(fg(200, 100, 100) + "\nSOUDAIN, UN choice S'OFFRE À VOUS :" + fg.rs)
        print("1. Regarder autour de soi (Lent, les gens vous huent, mais vous remarquez une boutique)")
        print("2. Courir plus vite (Rapide, vous bousculez tout le monde)")
        choice1 = input(">>> ")
        while choice1 not in ["1", "2"]:
            choice1 = input(">>> ")
        if choice1 == "1":
            print("\nVous ralentissez. Les villageois vous huent.")
            print("Vous repérez cependant la boutique d'un forgeron.")
            print(fg(255, 0, 0) + ">> Réputation -2" + fg.rs)
            self.player.reputation -= 2
        else:
            print("\nVous foncez tête baissée et bousculez les passants. Vous êtes à peine injurié.")
            print(fg(255, 0, 0) + ">> Réputation -5" + fg.rs)
            self.player.reputation -= 5
        pause(3)
        print("\nVous arrivez finalement sur une place bondée. L'homme s'arrête.")
        print("--- 'Ouf, on est arrivés à temps. Regarde, le culte part en croisade.'")
        pause(3)
        print("\nVous observez les soldats du culte. Capes pourpres... Une faible lueur semble s'échapper de leurs bottes.")
        pause(3)
        print("\nL'homme vous regarde : 'Ça va ? Tu semblais avoir vu quelque chose ? Dis-moi.'")
        print(fg(200, 100, 100) + "\nchoice DE CONFIANCE :" + fg.rs)
        print("1. Lui faire confiance : 'Il me semblait avoir vu leurs bottes briller.'")
        print("2. Mentir : 'Non ce n'est rien. Leur départ m'a ému.'")
        choice2 = input(">>> ")
        while choice2 not in ["1", "2"]:
            choice2 = input(">>> ")
        if choice2 == "1":
            print("\nVous lui révélez la vérité. L'homme semble surpris, mais confiant.")
            print(fg(0, 255, 0) + ">> Confidence +10" + fg.rs)
            self.player.confidence += 10
        else:
            print("\nVous gardez le secret. L'homme hausse les épaules.")
            print(fg(255, 255, 255) + ">> Confidence inchangée" + fg.rs)

        pause(2)
        print(f"\n--- ÉTAT ACTUEL : Réputation ({self.player.reputation}), Confidence ({self.player.confidence}) ---")
        input("Appuyez sur [Entrée] pour retourner au menu principal...")

    def menu_display(self):
        self.start_story()