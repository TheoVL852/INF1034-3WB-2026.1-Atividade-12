import pygame, sys
from pygame.locals import QUIT,KEYDOWN

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Hello World!')
clock = pygame.time.Clock()
tile_size_joguinho = 64
tileset = pygame.image.load("[64x64] Rocky Grass.png")
collider_1= pygame.Rect(0, 0, 0, 0)

mapa_joguinho = [
  "XXXXXXXXXXXXXX",
  "XXMXXXXXXXXXXX", 
  "XXXXXXXXXXXXXX", 
  "XXXXXXXXMXXXXX", 
  "XMXXXXXXXXXXXX", 
  "XXXXXXXXXXXXXX", 
  "XXXXXXXXXXXBXX", 
  "GGGGGGGGGGGTGG", 
  "TTTTTTTTTTTTTT", 
  "TTTTTTTTTTTTTT",
]

# ----- jogador ------
parado = True
run_animation= False
pulando = False

altura = -5
posicaoSheet = 48
pos_x = 0
pos_y = 0
curr_frame_mm = 0
anim_time_mm = 0
mm_spritesheet = pygame.image.load('player.png')
mm_flip = pygame.transform.flip(mm_spritesheet,True,False)
hero = mm_spritesheet

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == KEYDOWN:
            if event.key == pygame.K_a: #Mudar a direção do boneco se for para a esquerda ( ele olha pra esquerda )
                hero = mm_flip
            if event.key == pygame.K_d: #Muda a direção de volta dse ele tiver olhando pro outro lado
                hero = mm_spritesheet
            if event.key == pygame.K_SPACE and pulando == False: #Espaço pra pular / nao pode fazer double jump
                pulando = True
                altura = -9 #altura do pulo

    clock.tick(60)
    dt = clock.get_time()

    old_pos_x = pos_x
    old_pos_y = pos_y

    keys = pygame.key.get_pressed()

    screen.fill((152,209,250))
    
    #DESENHO DO MAPA ================================================================
    for i in range(len(mapa_joguinho)): # Para cada linha
        for j in range(len(mapa_joguinho[i])): # Para cada coluna (letra)
            if mapa_joguinho[i][j] == "G":
                screen.blit(tileset, (j * tile_size_joguinho, i * tile_size_joguinho), (64, 0, tile_size_joguinho, tile_size_joguinho))
            elif mapa_joguinho[i][j] == "T":
                screen.blit(tileset, (j * tile_size_joguinho, i * tile_size_joguinho), (64, 64, tile_size_joguinho, tile_size_joguinho))
            elif mapa_joguinho[i][j] == "A":
                screen.blit(tileset, (j * tile_size_joguinho, i * tile_size_joguinho), (128, 0, tile_size_joguinho, tile_size_joguinho))
            elif mapa_joguinho[i][j] == "B":
                screen.blit(tileset, (j * tile_size_joguinho, i * tile_size_joguinho), (192, 192, tile_size_joguinho, tile_size_joguinho))
                collider_1 = pygame.Rect(j * tile_size_joguinho, i * tile_size_joguinho, 64, 64)
                pygame.draw.rect(screen, (0, 0, 255), collider_1, 2)
            elif mapa_joguinho[i][j] == "P":
                screen.blit(tileset, (j * tile_size_joguinho, i * tile_size_joguinho), (128, 64, tile_size_joguinho, tile_size_joguinho))
            elif mapa_joguinho[i][j] == "M":
                screen.blit(tileset,(j * tile_size_joguinho, i * tile_size_joguinho), (448,320, tile_size_joguinho, tile_size_joguinho))
    
    #MOVIMENTAÇÃO JOGADOR ========================================
    keys = pygame.key.get_pressed()
    
    if keys[pygame.K_d]: #D para ir pra direita
        pos_x+=4
        run_animation = True
    if keys[pygame.K_a]: #A para ir pra esquerda
        pos_x-=4
        run_animation = True
    else: # Se não tá indo pra direita ou esquerda, ele ta parado
        parado = True
    
    player_rect = pygame.Rect(384 + 35 + pos_x,384 + 35 + pos_y,25,32)
    pygame.draw.rect(screen, (0,0,255), player_rect, 2)

    if player_rect.colliderect(collider_1):
        pos_x = old_pos_x
        pos_y = old_pos_y

    if run_animation: #animação pra correr
        parado = False
        posicaoSheet = 192
        
        anim_time_mm+=dt
        anim_time_sec_mm = anim_time_mm/500
        if anim_time_sec_mm > 0.3:
            curr_frame_mm+=1
            if curr_frame_mm > 4:
                curr_frame_mm = 0
                run_animation = False
            anim_time_mm = 0  

    if pulando: # animação do pulo
        pos_y += altura 
        altura += 0.5 
        player_rect = pygame.Rect(384 + 35 + pos_x,384 + 35 + pos_y,25,32)
        
        if player_rect.colliderect(collider_1):
            if altura > 0:

                player_rect.bottom = collider_1.top

                pos_y = player_rect.y - (384 + 35)

                altura = 0
                pulando = False 
            
    
    if not player_rect.colliderect(collider_1): # a gravidade funciona mas não consigo fazer ele poder pular enquanto está em cima do bloco
        pulando = True


    if pos_y >= 0: 
        pos_y = 0
        pulando = False      

    if parado: #parado, animação parada
        posicaoSheet=48 
        anim_time_mm+=dt
        anim_time_sec_mm = anim_time_mm/500
        if anim_time_sec_mm > 0.3:
            curr_frame_mm+=1
            if curr_frame_mm > 10:
                curr_frame_mm = 0
                run_animation = False
            anim_time_mm = 0                 
    
    screen.blit(hero,(384+24+pos_x,384+24+pos_y),(48*(curr_frame_mm%6),posicaoSheet,60,60))


    pygame.display.update()
