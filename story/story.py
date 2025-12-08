from time import sleep as pause
from os import system as clear
from sty import fg

class Story:
    
    def __init__(self, player):
        self.player = player
        
    def start_chapter1(self):
        clear('cls')
        print(fg(255, 255, 0) + "=== CHAPITRE 1 : L'ÉVEIL ===" + fg.rs)
        pause(2)
        print("\nVous vous réveillez en sursaut alors qu'un homme en tunique court droit vers vous.")
        print(f"--- 'Te voilà enfin {self.player.name} ! Je t'ai cherché partout.'")
        print("Il se met à vous tirer par le bras à travers la foule...")
        pause(4)
        print("\nVous repartez dans la direction d'où l'homme est venu.")
        print(fg(200, 100, 100) + "\nSOUDAIN, UN CHOIX S'OFFRE À VOUS :" + fg.rs)
        print("1. Regarder autour de soi (Lent, les gens vous huent, mais vous remarquez une boutique)")
        print("2. Courir plus vite (Rapide, vous bousculez tout le monde)")
        
        choice1 = input(">>> ")
        while choice1 not in ["1", "2"]:
            choice1 = input(">>> ")

        if choice1 == "1":
            print("\nVous ralentissez. Les villageois vous huent.")
            print(fg(255, 0, 0) + ">> Réputation -5" + fg.rs)
            self.player.reputation -= 5
        else:
            print("\nVous courez plus vite, bousculant les passants sur votre chemin.")
            print(fg(0, 255, 0) + ">> Réputation +2" + fg.rs) 
            self.player.reputation += 2
        
        pause(3)
        print("\nVous arrivez finalement sur une place bondée. L'homme s'arrête.")
        print("--- 'Ouf, on est arrivés à temps. Regarde, le culte part en croisade.'")
        pause(3)
        print("\nVous observez les soldats du culte. Capes pourpres... Une faible lueur semble s'échapper de leurs bottes.")
        pause(3)
        print("\nL'homme vous regarde : 'Ça va ? Tu semblais avoir vu quelque chose ? Dis-moi.'")
        print(fg(200, 100, 100) + "\nCHOIX DE CONFIANCE :" + fg.rs)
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
            print(fg(255, 0, 0) + ">> Confidence -5" + fg.rs)
            self.player.confidence -= 5

        print(f"\nFIN du Chapitre 1. Votre réputation est à {self.player.reputation} et votre confiance est à {self.player.confidence}.")
        pause(3)
        clear('cls')
        
        return True