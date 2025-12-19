import pygame
import sounddevice as sd

# === Налаштування ===
fs = 44100
chunk = 1024
width, height = 800, 400

pygame.init()  # Використовуємо префікс pygame
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Live Audio (Mic)")
clock = pygame.time.Clock()

data = [0.0] * chunk

def audio_callback(indata, frames, time_info, status):
    global data
    if status:
        print(status)
    data = [sample * (height // 2) for sample in indata[:, 0].tolist()]

stream = sd.InputStream(
    callback=audio_callback,
    channels=1,
    samplerate=fs,
    blocksize=chunk,
    dtype='float32'
)
stream.start()

running = True
while running:
    # ТУТ БУЛА ПОМИЛКА. Тепер ми звертаємось чітко до pygame.event
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))

    points = []
    for i, sample in enumerate(data):
        x = int(i * width / chunk)
        y = int(height / 2 + sample)
        points.append((x, y))

    if len(points) > 1:
        # pygame.draw замість просто draw
        pygame.draw.lines(screen, (0, 255, 0), False, points, 2)

    pygame.display.update()
    clock.tick(60)

stream.stop()
pygame.quit()