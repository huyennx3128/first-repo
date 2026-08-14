import pygame
import math
from pathlib import Path
from time import sleep
from random import randint

ASSETS_DIR = Path(__file__).resolve().parent / "assets"
AUDIO_DIR = ASSETS_DIR / "audios"
BACKGROUND_DIR = ASSETS_DIR / "backgrounds"
BIRD_DIR = ASSETS_DIR / "bird_images"
MESSAGE_DIR = ASSETS_DIR / "messages"
NUMBER_DIR = ASSETS_DIR / "number_images"
PIPE_DIR = ASSETS_DIR / "pipes"

pygame.init()

# Chèn nhạc
pygame.mixer.init()
flap_wing = pygame.mixer.Sound(AUDIO_DIR / "wing.wav")
change_tab = pygame.mixer.Sound(AUDIO_DIR / "swoosh.wav")
earn_point = pygame.mixer.Sound(AUDIO_DIR / "point.wav")
hit = pygame.mixer.Sound(AUDIO_DIR / "hit.wav")
die = pygame.mixer.Sound(AUDIO_DIR / "die.wav")

#Lưu kết quả
def get_high_score():
    try:
        # Mở file ở chế độ đọc (read)
        with open(ASSETS_DIR / "highscore.txt", "r") as f:
            return int(f.read())
    except:
        # Nếu file chưa tồn tại hoặc lỗi, trả về 0
        return 0

def save_high_score(new_high_score):
    # Mở file ở chế độ ghi (write) để lưu điểm mới
    with open(ASSETS_DIR / "highscore.txt", "w") as f:
        f.write(str(new_high_score))

def check(circle_pos, circle_radius, rect):
    # Tìm điểm gần nhất trên hình chữ nhật với tâm hình tròn
    closest_x = max(rect.left, min(circle_pos[0], rect.right))
    closest_y = max(rect.top, min(circle_pos[1], rect.bottom))

    # Tính khoảng cách từ điểm gần nhất đó tới tâm hình tròn
    distance_x = circle_pos[0] - closest_x
    distance_y = circle_pos[1] - closest_y

    # Nếu bình phương khoảng cách nhỏ hơn bình phương bán kính thì có va chạm
    # (Dùng bình phương để tránh hàm sqrt, giúp tăng hiệu năng)
    distance_squared = (distance_x ** 2) + (distance_y ** 2)
    return distance_squared <= (circle_radius ** 2)
  
screen = pygame.display.set_mode((400,600))
pygame.display.set_caption("FLAPPY BIRD")
icon_img = pygame.image.load(BIRD_DIR / "flappy_bird_icon.png")
pygame.display.set_icon(icon_img)


GREEN = (0,255,0)
BLACK = (0,0,0)
GREY = (150,150,150)
RED = (255,0,0)
WHITE = (255,255,255)
BLUE = (85,165,230)
YELLOW = (255,255,0)

running = True
game_active = False

clock = pygame.time.Clock()

# Tao Ong
V_tube = 5
TUBE_WIDTH = 50
HEAD_TUBE_LENGTH = 53
HEAD_TUBE_WIDTH = 22
TUBE_GAP = 130
tube1_d = randint(8,23)*10
tube1_x = 400
tube2_d = randint(8,23)*10
tube2_x = 600
tube3_d = randint(8,23)*10
tube3_x = 800
tubeup_img_raw = pygame.image.load(PIPE_DIR / "pipe-green2.png")
tubeup1_img = pygame.transform.scale(tubeup_img_raw, (TUBE_WIDTH,tube1_d))
tubeup2_img = pygame.transform.scale(tubeup_img_raw, (TUBE_WIDTH,tube2_d))
tubeup3_img = pygame.transform.scale(tubeup_img_raw, (TUBE_WIDTH,tube3_d))

tubedown_img_raw = pygame.image.load(PIPE_DIR / "pipe-green1.png")
tubeup1_op_img = pygame.transform.scale(tubedown_img_raw, (TUBE_WIDTH,470 - (tube1_d + TUBE_GAP)))
tubeup2_op_img = pygame.transform.scale(tubedown_img_raw, (TUBE_WIDTH,470 - (tube2_d + TUBE_GAP)))
tubeup3_op_img = pygame.transform.scale(tubedown_img_raw, (TUBE_WIDTH,470 - (tube3_d + TUBE_GAP)))
#Dau ong
headpipeup_img_raw = pygame.image.load(PIPE_DIR / "head-pipe1.png")
headpipeup_img = pygame.transform.scale(headpipeup_img_raw, (HEAD_TUBE_LENGTH,HEAD_TUBE_WIDTH))

headpipedown_img_raw = pygame.image.load(PIPE_DIR / "head-pipe2.png")
headpipedown_img = pygame.transform.scale(headpipedown_img_raw, (HEAD_TUBE_LENGTH,HEAD_TUBE_WIDTH))

# background
backday_img_raw = pygame.image.load(BACKGROUND_DIR / "background-day.png")
backday_img = pygame.transform.scale(backday_img_raw, (400,600))
backnight_img_raw = pygame.image.load(BACKGROUND_DIR / "background-night.png")
backnight_img = pygame.transform.scale(backnight_img_raw, (400,600))
base_img_raw = pygame.image.load(BACKGROUND_DIR / "base.png")
base_img = pygame.transform.scale(base_img_raw, (400,130))
base1_x = 0
base2_x = 400
base3_x = 800
mess_img_raw = pygame.image.load(MESSAGE_DIR / "message.png")
mess_img = pygame.transform.scale(mess_img_raw, (200,295))
prompt_img_raw = pygame.image.load(MESSAGE_DIR / "prompt.png")
prompt_img = pygame.transform.scale(prompt_img_raw, (290,50))
# Map 
day = 1

# Ve chim
birdmid_img_raw = pygame.image.load(BIRD_DIR / "yellowbird-midflap.png")
birdmid_img = pygame.transform.scale(birdmid_img_raw, (35,28))
birdup_img_raw = pygame.image.load(BIRD_DIR / "yellowbird-upflap.png")
birdup_img = pygame.transform.scale(birdup_img_raw, (35,28))
birddown_img_raw = pygame.image.load(BIRD_DIR / "yellowbird-downflap.png")
birddown_img = pygame.transform.scale(birddown_img_raw, (35,28))
bird_x = 125
bird_y = 260
jump_force = 12
V_dropbird = 0 # toc do
Gravity = 2 # gia tốc

# Điểm số
score = 0
best_score = get_high_score()
khong_img_raw = pygame.image.load(NUMBER_DIR / "0.png")
mot_img_raw = pygame.image.load(NUMBER_DIR / "1.png")
hai_img_raw = pygame.image.load(NUMBER_DIR / "2.png")
ba_img_raw = pygame.image.load(NUMBER_DIR / "3.png")
bon_img_raw = pygame.image.load(NUMBER_DIR / "4.png")
nam_img_raw = pygame.image.load(NUMBER_DIR / "5.png")
sau_img_raw = pygame.image.load(NUMBER_DIR / "6.png")
bay_img_raw = pygame.image.load(NUMBER_DIR / "7.png")
tam_img_raw = pygame.image.load(NUMBER_DIR / "8.png")
chin_img_raw = pygame.image.load(NUMBER_DIR / "9.png")

khong_img = pygame.transform.scale(khong_img_raw, (24,36))
mot_img = pygame.transform.scale(mot_img_raw, (16,36))
hai_img = pygame.transform.scale(hai_img_raw, (24,36))
ba_img = pygame.transform.scale(ba_img_raw, (24,36))
bon_img = pygame.transform.scale(bon_img_raw, (24,36))
nam_img = pygame.transform.scale(nam_img_raw, (24,36))
sau_img = pygame.transform.scale(sau_img_raw, (24,36))
bay_img = pygame.transform.scale(bay_img_raw, (24,36))
tam_img = pygame.transform.scale(tam_img_raw, (24,36))
chin_img = pygame.transform.scale(chin_img_raw, (24,36))

number_images = [khong_img, mot_img, hai_img, ba_img, bon_img, nam_img, sau_img, bay_img, tam_img, chin_img]

khong_s_img_raw = pygame.image.load(NUMBER_DIR / "number_small_0.png")
mot_s_img_raw = pygame.image.load(NUMBER_DIR / "number_small_1.png")
hai_s_img_raw = pygame.image.load(NUMBER_DIR / "number_small_2.png")
ba_s_img_raw = pygame.image.load(NUMBER_DIR / "number_small_3.png")
bon_s_img_raw = pygame.image.load(NUMBER_DIR / "number_small_4.png")
nam_s_img_raw = pygame.image.load(NUMBER_DIR / "number_small_5.png")
sau_s_img_raw = pygame.image.load(NUMBER_DIR / "number_small_6.png")
bay_s_img_raw = pygame.image.load(NUMBER_DIR / "number_small_7.png")
tam_s_img_raw = pygame.image.load(NUMBER_DIR / "number_small_8.png")
chin_s_img_raw = pygame.image.load(NUMBER_DIR / "number_small_9.png")

khong_s_img = pygame.transform.scale(khong_s_img_raw, (12,18))
mot_s_img = pygame.transform.scale(mot_s_img_raw, (8,18))
hai_s_img = pygame.transform.scale(hai_s_img_raw, (12,18))
ba_s_img = pygame.transform.scale(ba_s_img_raw, (12,18))
bon_s_img = pygame.transform.scale(bon_s_img_raw, (12,18))
nam_s_img = pygame.transform.scale(nam_s_img_raw, (12,18))
sau_s_img = pygame.transform.scale(sau_s_img_raw, (12,18))
bay_s_img = pygame.transform.scale(bay_s_img_raw, (12,18))
tam_s_img = pygame.transform.scale(tam_s_img_raw, (12,18))
chin_s_img = pygame.transform.scale(chin_s_img_raw, (12,18))

number_small_images = [khong_s_img, mot_s_img, hai_s_img, ba_s_img, bon_s_img, nam_s_img, sau_s_img, bay_s_img, tam_s_img, chin_s_img]

diem_y = 30
diem_cao_x = 0
diem_cao_y = 320


pausing = False
checked = True
idx = 0

# biến cờ
k_die = 1
k_hit = 1
k_wing = 1

# End game
game_over_img = pygame.image.load(MESSAGE_DIR / "gameover.png")
panel_score_img_raw = pygame.image.load(BACKGROUND_DIR / "panel_score.png")
panel_score_img = pygame.transform.scale(panel_score_img_raw, (260,130))
medal_bronze_img_raw = pygame.image.load(BACKGROUND_DIR / "medal_bronze.png")
medal_bronze_img = pygame.transform.scale(medal_bronze_img_raw,(50,50))
medal_gold_img_raw = pygame.image.load(BACKGROUND_DIR / "medal_gold.png")
medal_gold_img = pygame.transform.scale(medal_gold_img_raw,(50,50))


# Chim ngóc đầu
def rotate_bird(bird_surface, angle):
    new_bird = pygame.transform.rotozoom(bird_surface, angle, 1)
    return new_bird 
bird_rotation = 0 # góc quay của đầu
rotation_velocity = 0
rotation_gravity = 1

idx = 0
while running == True:
    clock.tick(30)
    
    if game_active == False:
        if day == 1:
            screen.blit(backday_img)
            screen.blit(base_img, (0,470))
            screen.blit(mess_img, (100,75))
        else:
            screen.blit(backnight_img)
            screen.blit(base_img, (0,470))
            screen.blit(mess_img, (100,75))

        screen.blit(prompt_img, (55,500))

        # chim đập cánh liên tục
        idx += 1
        if idx>6:
            idx=1
        if idx<=2:
            screen.blit(birddown_img, (bird_x,bird_y))
        if idx>2 and idx<=4:
            screen.blit(birdmid_img, (bird_x,bird_y))
        if idx>4 and idx<=6:
            screen.blit(birdup_img, (bird_x,bird_y))

    else:
        #edit background
        if day == 1:
            screen.blit(backday_img)
        else:
            screen.blit(backnight_img)

        # tạo khung ống để check điểm
        circle_bird = [bird_x + 16,bird_y + 14]
        R_bird = 16
        rect_up1 = tubeup1_img.get_rect(topleft = (tube1_x-0.5,0))
        rect_up2 = tubeup2_img.get_rect(topleft = (tube2_x-0.5,0))
        rect_up3 = tubeup3_img.get_rect(topleft = (tube3_x-0.5,0))
        rect_down1 = tubeup1_op_img.get_rect(topleft = (tube1_x-0.5,tube1_d + TUBE_GAP))
        rect_down2 = tubeup2_op_img.get_rect(topleft = (tube2_x-0.5,tube2_d + TUBE_GAP))
        rect_down3 = tubeup3_op_img.get_rect(topleft = (tube3_x-0.5,tube3_d + TUBE_GAP))

        # check điểm
        if tube1_x == 75 or tube2_x == 75 or tube3_x == 75:
            score += 1
            earn_point.play()
        best_score = max(best_score,score)
        save_high_score(best_score)

        # Check die
        if check(circle_bird, R_bird, rect_up1) or check(circle_bird, R_bird, rect_up2) or check(circle_bird, R_bird, rect_up3) or check(circle_bird, R_bird, rect_down1) or check(circle_bird, R_bird, rect_down2) or check(circle_bird, R_bird, rect_down3):
            jump_force = 0
            V_tube = 0
            if k_hit == 1:
                hit.play()
                k_hit = 0
        if circle_bird[1]+R_bird >= 470:
            pausing = True
            if k_die == 1:
                die.play()
                k_die = 0



        #ve base
        screen.blit(base_img, (base1_x,470))
        screen.blit(base_img, (base2_x,470))
        screen.blit(base_img, (base3_x,470))
        if base1_x <= -400:
            base1_x = 800
        if base2_x <= -400:
            base2_x = 800
        if base3_x <= -400:
            base3_x = 800

        
        
        # Ve ong tren
        screen.blit(tubeup1_img, (tube1_x,0))
        screen.blit(tubeup2_img, (tube2_x,0))
        screen.blit(tubeup3_img, (tube3_x,0))
        screen.blit(headpipeup_img, (tube1_x-1.5,tube1_d - 22))
        screen.blit(headpipeup_img, (tube2_x-1.5,tube2_d - 22))
        screen.blit(headpipeup_img, (tube3_x-1.5,tube3_d - 22))
        
        # Tao ong moi
        if tube1_x < -50:
            tube1_x = 550
            tube1_d = randint(8,23)*10
        if tube2_x < -50:
            tube2_x = 550
            tube2_d = randint(8,23)*10
        if tube3_x < -50:
            tube3_x = 550
            tube3_d = randint(8,23)*10
        tubeup1_img = pygame.transform.scale(tubeup_img_raw, (TUBE_WIDTH,tube1_d))
        tubeup2_img = pygame.transform.scale(tubeup_img_raw, (TUBE_WIDTH,tube2_d))
        tubeup3_img = pygame.transform.scale(tubeup_img_raw, (TUBE_WIDTH,tube3_d))
        tubeup1_op_img = pygame.transform.scale(tubedown_img_raw, (TUBE_WIDTH,470 - (tube1_d + TUBE_GAP)))
        tubeup2_op_img = pygame.transform.scale(tubedown_img_raw, (TUBE_WIDTH,470 - (tube2_d + TUBE_GAP)))
        tubeup3_op_img = pygame.transform.scale(tubedown_img_raw, (TUBE_WIDTH,470 - (tube3_d + TUBE_GAP)))

        # Ve ong duoi
        screen.blit(tubeup1_op_img, (tube1_x,tube1_d + TUBE_GAP))
        screen.blit(tubeup2_op_img, (tube2_x,tube2_d + TUBE_GAP))
        screen.blit(tubeup3_op_img, (tube3_x,tube3_d + TUBE_GAP))
        screen.blit(headpipedown_img, (tube1_x-1.5,tube1_d + TUBE_GAP))
        screen.blit(headpipedown_img, (tube2_x-1.5,tube2_d + TUBE_GAP))
        screen.blit(headpipedown_img, (tube3_x-1.5,tube3_d + TUBE_GAP))

        #Cập nhật trạng thái bay
        idx += 1
        if idx>6:
            idx=1
        if idx<=2:
            current_bird_img = birddown_img
        if idx<=4 and idx>2:
            current_bird_img = birdmid_img
        if idx<=6 and idx>4:
            current_bird_img = birdup_img
        #chim quay dau
        if V_dropbird < 0:
            bird_rotation = 30
            rotation_velocity = 0
        if V_dropbird > 0:

            if bird_rotation > -90:
                rotation_velocity += rotation_gravity
                bird_rotation -= rotation_velocity
            

        #Vẽ chim
        rotated_surface = rotate_bird(current_bird_img, bird_rotation) # gọi hàm
        bird_rect = rotated_surface.get_rect(center=(circle_bird[0],circle_bird[1]))
        screen.blit(rotated_surface, bird_rect)

        # nhảy ngay cho đỡ khựng
        if checked == True:
            bird_y -= jump_force
            checked = False

        # vẽ điểm
        score_str = str(score)
        diem_x = 200 - len(score_str)*10
        if score < 10:
            screen.blit(number_images[score], (diem_x, diem_y)) 
        if score >= 10:
            for i, digit in enumerate(score_str):
                image_index = int(digit)
                screen.blit(number_images[image_index], (diem_x, diem_y))
                diem_x += number_images[image_index].get_width() - 3


        if pausing == False:
            #nen di chuyen
            base1_x -= V_tube
            base2_x -= V_tube
            base3_x -= V_tube

            # ong di chuyen
            tube1_x -= V_tube
            tube2_x -= V_tube
            tube3_x -= V_tube

            #chim roi          
            bird_y += V_dropbird
            V_dropbird += Gravity

        else:
            screen.blit(game_over_img, (104,150))
            screen.blit(panel_score_img, (70,230))
            best_score_str = str(best_score)
            diem_cao_x = 290 - len(best_score_str)*5
            if best_score < 10:
                screen.blit(number_small_images[best_score], (diem_cao_x, diem_cao_y)) 
            if best_score >= 10:
                for i, digit in enumerate(best_score_str):
                    image_index = int(digit)
                    screen.blit(number_small_images[image_index], (diem_cao_x, diem_cao_y))
                    diem_cao_x += number_small_images[image_index].get_width() - 3

            score_str = str(score)
            diem_x = 290 - len(score_str)*5
            if score < 10:
                screen.blit(number_small_images[score], (diem_x, diem_cao_y - 50)) 
            if score >= 10:
                for i, digit in enumerate(score_str):
                    image_index = int(digit)
                    screen.blit(number_small_images[image_index], (diem_x, diem_cao_y - 50))
                    diem_x += number_small_images[image_index].get_width() - 3
            if score == best_score:
                screen.blit(medal_gold_img, (101,278))
            else:
                screen.blit(medal_bronze_img, (101,278))

    # điều khiển
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 3:
                if day == 1:
                    day = 0
                else:
                    day = 1

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if game_active == False: # Nếu là intro
                    V_dropbird = 0
                    V_dropbird -= jump_force
                    game_active = True
                    change_tab.play()
                if game_active == True: #Nếu đang chơi
                    if pausing == False and jump_force != 0:
                        V_dropbird = 0
                        V_dropbird -= jump_force 
                        flap_wing.play()
                    if pausing == True:
                        #vẽ lại base
                        base1_x = 0
                        base2_x = 400
                        base3_x = 800
                        screen.blit(base_img, (base1_x,470))
                        screen.blit(base_img, (base2_x,470))
                        screen.blit(base_img, (base3_x,470))
                        #vẽ lại ống
                        V_tube = 5
                        tube1_d = randint(8,23)*10
                        tube1_x = 400
                        tube2_d = randint(8,23)*10
                        tube2_x = 600
                        tube3_d = randint(8,23)*10
                        tube3_x = 800
                        screen.blit(tubeup1_img, (tube1_x,0))
                        screen.blit(tubeup2_img, (tube2_x,0))
                        screen.blit(tubeup3_img, (tube3_x,0))
                        screen.blit(headpipeup_img, (tube1_x-1.5,tube1_d - 22))
                        screen.blit(headpipeup_img, (tube2_x-1.5,tube2_d - 22))
                        screen.blit(headpipeup_img, (tube3_x-1.5,tube3_d - 22))
                        screen.blit(tubeup1_op_img, (tube1_x,tube1_d + TUBE_GAP))
                        screen.blit(tubeup2_op_img, (tube2_x,tube2_d + TUBE_GAP))
                        screen.blit(tubeup3_op_img, (tube3_x,tube3_d + TUBE_GAP))
                        screen.blit(headpipedown_img, (tube1_x-1.5,tube1_d + TUBE_GAP))
                        screen.blit(headpipedown_img, (tube2_x-1.5,tube2_d + TUBE_GAP))
                        screen.blit(headpipedown_img, (tube3_x-1.5,tube3_d + TUBE_GAP))
                        #vẽ lại chim
                        bird_x = 125
                        bird_y = 260
                        score = 0
                        jump_force = 12
                        V_dropbird = 0 # tốc độ
                        Gravity = 2 # gia tốc
                        rotation_velocity = 0
                        rotation_gravity = 1
                        bird_rotation = 0
                        k_die = 1
                        k_hit = 1
                        screen.blit(birdmid_img, (bird_x,bird_y))
                        checked = True 
                        game_active = False
                        change_tab.play()
                        pausing = False

    
    pygame.display.flip()

pygame.quit()
