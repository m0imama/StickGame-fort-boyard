import pygame as py

py.init()

def menu(screen, clock, police, logo):
    menu = True

    # base variable
    police = police
    txtPressStart = police.render("PRESS START", True, (0, 0, 0))
    txtHelpKey = police.render("(space)", True, (0, 0, 0))
    logo = py.transform.scale(logo, (300, 200))

    r = 0 # fade background
    g = 0
    b = 0
    por = True

    rt = 255 # fade text
    gt = 255
    bt = 255
    port = False

    while menu:
        if not py.mixer.music.get_busy():
            py.mixer.music.play()
        if por: # fade backgound
            r += 1
            g += 1
            b += 1
        else:
            r -= 1
            g -= 1
            b -= 1
        if r >= 255:
            por = False
        elif r <= 100:
            por = True

        if port: # fade text
            rt += 1
            gt += 1
            bt += 1
        else:
            rt -= 1
            gt -= 1
            bt -= 1
        if rt >= 255:
            port = False
        elif rt <= 100:
            port = True

        txtPressStart = police.render("Press Start", True, (rt, gt, bt))
        txtHelpKey = police.render("( space )", True, (rt, gt, bt))

        for event in py.event.get():
            if event.type == py.QUIT:
                py.quit()

            if event.type == py.KEYDOWN:
                if event.key == py.K_ESCAPE:
                    py.quit()
                if event.key == py.K_TAB:
                    py.quit()
                if event.key == py.K_SPACE:
                    return 1

        screen.fill(py.Color(r, g, b))

        # textes
        screen.blit(txtPressStart, (screen.get_width()/2-150, screen.get_height()/2))
        screen.blit(txtHelpKey, (screen.get_width()/2-120, screen.get_height()/2+30))

        # logo
        screen.blit(logo, (screen.get_width()/2-150, screen.get_height()/2-200))

        py.display.flip()

        clock.tick(60)
    return 0
