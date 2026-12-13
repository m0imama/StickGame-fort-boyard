import pygame as py

def bubble(screen, text, police):
    backBubble = py.draw.rect(screen, py.Color(0, 0, 0), py.Rect((30, 350), (440, 140)))
    frontBubble = py.draw.rect(screen, py.Color(255, 255, 255), py.Rect((40, 360), (420, 120)))
    helpKey = police.render("( press space )", True, (0, 0, 0))

    screen.blit(text, (frontBubble.centerx-text.get_width()//2, frontBubble.centery-text.get_height()//2))
    screen.blit(helpKey, (frontBubble.centerx-helpKey.get_width()//2, frontBubble.centery-helpKey.get_height()//2+40))




def chating(screen, clock, police, listDataText):
    background = py.image.load("fort_boyard_inside.png").convert()
    background = py.transform.scale(background, (screen.get_width(), screen.get_height()))

    pereFouras = py.image.load("fort_boyard_pere_fouras_chat.png")

    escapeTxt = police.render("press ESC for quit", True, (255, 255, 255))

    chating = True
    enter = 0

    while chating:
        if not py.mixer.music.get_busy():
            py.mixer.music.play()

        for event in py.event.get():
            if event.type == py.QUIT:
                py.quit()

            if event.type == py.KEYDOWN:
                if event.key == py.K_ESCAPE:
                    py.quit()
                if event.key == py.K_SPACE:
                    enter += 1

        screen.fill(py.Color(0, 0, 0))

        screen.blit(background, (0, 0))
        background.blit(pereFouras, (0, 100))

        if enter <= len(listDataText)-1:
            if enter >= 0:
                text = police.render(listDataText[enter], True, (0, 0, 0))
                bubble(screen, text, police)
        else:
            chating = False

        screen.blit(escapeTxt, (10, 10))
        py.display.flip()

        clock.tick(60)
    return 1