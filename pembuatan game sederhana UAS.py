import pygame #import plugin pygame python versi game
import sys 
import random

pygame.init() #menyalakan fungsing pygame
lebar = 600 #lebar layar
tinggi = 600 #tinggi layar
screen = pygame.display.set_mode((lebar, tinggi)) #memunculkan layar
pygame.display.set_caption("game ular sederhana BY ELGATO") #judul yg terletak pada tittle windows 

putih = (255, 255, 255) #|
hijau = (0, 255, 0)#|
merah = (255, 0, 0)#|
hitam = (0, 0, 0)#| penciptaan sumber warna menggunakan string

ukular = 20 #ukuran balok pada karakter ular
makanan = 20 #ukuran balok pada makanan

clock = pygame.time.Clock()# memasukan FPS dalam game

ular = [[300, 300]]#posisi ular di awal
dx= ukular
dy = 0

biji = [random.randrange(0, lebar, makanan), #munculin makanan dengan posisi random
        random.randrange(0, tinggi, makanan)]
running = True #loop game bisa dijalankan
while running:#selama (while) variable running bernilai Tru maka jalankan kode seterusnya
    for event in pygame.event.get():#untuk interaksi tombol
        if event.type == pygame.QUIT:#maka game akan QUIT
            running = False#dan running akan bernilai False yg berarti program akan berhenti
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w and dy !=ukular:
                dx = 0
                dy = - ukular
            if event.key == pygame.K_s and dy!=-ukular:
                dx = 0
                dy = ukular
            if event.key == pygame.K_a and dx != ukular:
                dx = -ukular
                dy = 0
            if event.key == pygame.K_d and dx !=-ukular:
                dx = ukular
                dy = 0
    kepalaular = ular[0].copy()#copy()pengulangan agar kepala baru tidak mengubah badan
    kepalaular[0] += dx #kepala[0] =+ dx dan kepala [1] =+ dy untuk memindahkan kepala
    kepalaular[1] += dy #karena list dari koordinat tubuh dan setiap frame harus update posisi
    ular.insert(0, kepalaular)
    if kepalaular[0]<0 or kepalaular[0] >= lebar or kepalaular[1]<0 or kepalaular[1]>=tinggi:
        running = False #jika kepala ular menabrak sisi layar maka running akan false
    if kepalaular == biji: #jika posisi kepala dan makanan sama, maka
        biji = [random.randrange(0, lebar, makanan),
                random.randrange(0, tinggi, makanan)]
    else: ular.pop()#jika kepala tidak bertemu makanan maka hapus ekor
    #agar panjang ular tetap saat bergerak
    if kepalaular in ular[1:]:#ular[1:] adalah semua posisi ular kecuali kepala
        running = False#jika kepala menabrak tubuh maka running false
                #maka akan ada summon makanan lain di tempat acak
    screen.fill(hitam)
    for part in ular: #untuk part ular
        pygame.draw.rect(screen,putih, (part[0], part[1], ukular, ukular))
        #gambar ular dengan screen berwarna hijau(dengan posisi x,y,lebar,tinggi)
        pygame.draw.rect(screen, merah, (biji[0], biji[1], makanan, makanan))
    pygame.display.update()#semua petrintah dan coding diatas agar ditampilkan ke layar
    clock.tick(10)
pygame.quit()