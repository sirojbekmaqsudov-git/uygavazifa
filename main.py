class Hayvon:
    def __init__(self, ism):
        self.ism = ism

    def ovoz(self):
        print(self.ism, "ovoz chiqaryapti")


class It(Hayvon):
    def ovoz(self):
        print(self.ism, "Vov")


class Mushuk(Hayvon):
    def ovoz(self):
        print(self.ism, "Miyov")


it = It("It")
mushuk = Mushuk("Mushuk")

hayvonlar = [it, mushuk]

for hayvon in hayvonlar:
    hayvon.ovoz()
