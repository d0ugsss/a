define config.check_conflicting_properties = True
init -2 python:
    gui.init(1920,1080)
    import vale as v
define config.name = "Vale-Seco"
define config.version = "0.9.1"
define config.save_directory = "ValeSeco-2026"
define build.name = "ValeSeco"
define config.main_menu_music = "vale.ogg"
define config.has_voice = False
define config.default_music_volume = 0.40
define config.default_sfx_volume = 0.65
define config.window = "hide"
define config.rollback_enabled = True
define config.thumbnail_width = 320
define config.thumbnail_height = 180
define config.default_text_cps = 0
define config.enter_transition = Dissolve(.15)
define config.exit_transition = Dissolve(.15)
define config.game_menu_action = ShowMenu("save")
init python:
    build.classify("game/pessoal/**",None)
    build.classify("tests/**",None)
    build.classify("**.bak",None)
    build.classify("**/.**",None)
    build.classify("**.pyc",None)
    build.classify("game/testes.rpy*",None)
default s = v.fresh()
default persistent.efeitos = True
default foco = ""
default especial = ""
default persistent.galeria = set()
