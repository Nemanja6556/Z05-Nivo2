# Klijent šalje zahtev za izvršavanje funkcije analizaPodataka().
# Broker proverava registar funkcija i određuje koji server (npr. analitika-server)
# može da izvrši tu funkciju i prosleđuje zahtev tamo.

from server import AnalitikaServer

class Broker:
    def __init__(self):
        self.registar = {
            "analizaPodataka": AnalitikaServer()
        }

    def izvrsi_funkciju(self, naziv_funkcije):
        server = self.registar.get(naziv_funkcije)

        if server:
            return getattr(server, naziv_funkcije)()

        return "Funkcija nije pronađena."