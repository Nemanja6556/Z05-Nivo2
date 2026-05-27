# Klijent šalje zahtev za izvršavanje funkcije analizaPodataka().
# Broker proverava registar funkcija i određuje koji server (npr. analitika-server)
# može da izvrši tu funkciju i prosleđuje zahtev tamo.

from broker import Broker

broker = Broker()

odgovor = broker.izvrsi_funkciju("analizaPodataka")
print(odgovor)