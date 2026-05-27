# Klijent šalje zahtev za izvršavanje funkcije analizaPodataka().
# Broker proverava registar funkcija i određuje koji server (npr. analitika-server)
# može da izvrši tu funkciju i prosleđuje zahtev tamo.

class AnalitikaServer:
    def analizaPodataka(self):
        return "Analiza podataka je izvršena."