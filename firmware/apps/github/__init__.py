import os
import sys

sys.path.insert(0, "/system/apps/github")
os.chdir("/system/apps/github")

page = 0
nb_pages = 2


def draw_qr_code(ox, oy, size, text):
    qr = image.qr(text, image.QR_LOW, 0)
    # Integer module size keeps the modules sharp
    actual_size = (size // qr.width) * qr.width
    screen.blit(qr, rect(ox, oy, actual_size, actual_size))


def init():
    pass


def update():
    global page, nb_pages

    if badge.pressed(BUTTON_UP):
        page = (page + 1) % nb_pages
    if badge.pressed(BUTTON_DOWN):
        page = (page - 1) % nb_pages

    screen.antialias = image.X2

    screen.pen = color.white
    screen.clear()

    # Border
    margin = 5
    screen.pen = color.black
    screen.shape(
        shape.rectangle(
            margin, margin, screen.width - margin * 2, screen.height - margin * 2
        ).stroke(3)
    )

    # First page with avatar and info
    if page == 0:
        # Avatar
        avatar = image.load("avatar.png")
        screen.blit(avatar, vec2(15, 15))

        # Name and username
        screen.font = font.ignore
        screen.text("Jean-Charles", 95, 20)
        screen.text("@jecaro", 95, 50)

        # Location and other info
        screen.font = font.smart
        screen.text("Dol-de-Bretagne, France", 20, 101)

        haskell = image.load("haskell.png")
        screen.blit(haskell, vec2(20, 124))

        rust = image.load("rust.png")
        screen.blit(rust, vec2(67, 124))

        nixos = image.load("nixos.png")
        screen.blit(nixos, vec2(110, 124))

        # QR code
        draw_qr_code(195, 105, 70, "https://github.com/jecaro")

    # Second page with contact info
    elif page == 1:
        screen.font = font.smart
        offset_x = 25
        offset_y = 20
        y_step = 20

        screen.text("jeancharles.quillet@gmail.com", offset_x, offset_y)
        offset_y += y_step

        screen.text("https://jeancharles.quillet.org", offset_x, offset_y)
        offset_y += y_step

        screen.text("https://github.com/jecaro", offset_x, offset_y)

        draw_qr_code(25, 95, 70, "jeancharles.quillet@gmail.com")

        draw_qr_code(106, 95, 70, "https://jeancharles.quillet.org")

        draw_qr_code(183, 95, 70, "https://github.com/jecaro")

    badge.update()
    wait_for_button_or_alarm(timeout=5000)


def on_exit():
    pass


run(update)
