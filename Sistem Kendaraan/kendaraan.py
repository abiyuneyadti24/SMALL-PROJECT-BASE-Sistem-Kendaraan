class Kendaraan:
    def __init__(self, merk, tahun):
        self.merk = merk
        self.tahun = tahun

    def info_kendaraan(self):
        print("Merk :", self.merk)
        print("Tahun:", self.tahun)


class Mobil(Kendaraan):
    def __init__(self, merk, tahun, jumlah_pintu):
        super().__init__(merk, tahun)
        self.jumlah_pintu = jumlah_pintu

    def bunyi(self):
        print("Bunyi Mobil: Brumm Brumm")

    def info_kendaraan(self):
        super().info_kendaraan()
        print("Jumlah Pintu:", self.jumlah_pintu)


class Motor(Kendaraan):
    def __init__(self, merk, tahun, tipe_motor):
        super().__init__(merk, tahun)
        self.tipe_motor = tipe_motor

    def bunyi(self):
        print("Bunyi Motor: Ngeeeng")

    def info_kendaraan(self):
        super().info_kendaraan()
        print("Tipe Motor:", self.tipe_motor)


mobil1 = Mobil("Toyota", 2022, 4)
motor1 = Motor("Honda", 2021, "Sport")

print("=== Data Mobil ===")
mobil1.info_kendaraan()
mobil1.bunyi()

print("\n=== Data Motor ===")
motor1.info_kendaraan()
motor1.bunyi()