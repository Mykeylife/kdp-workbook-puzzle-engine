from dataclasses import dataclass
from typing import List, Dict

# ==========================================
# 1. KID-FAVORITE COLOR PALETTE (HEX + RGB)
# ==========================================
KID_PALETTE = {
    "page_bg": "#FFFDF5",          # Warm Sunny Cream (easy on eyes)
    "panel_border": "#FF7A00",     # Playful Tangerine Orange
    "title_banner": "#7209B7",     # Berry Purple
    "title_text": "#FFFFFF",       # Crisp White
    "fr_bubble_bg": "#E0F4FF",     # Bright Sky Blue (French anchor)
    "fr_bubble_border": "#0096C7", # Ocean Blue
    "en_bubble_bg": "#FFF3B0",     # Sunshine Yellow (English spotlight)
    "en_bubble_border": "#FFB703", # Golden Yellow
    "sfx_color": "#FF2A5F",        # Candy Red-Pink for "BOUM! / CRASH!"
    "vocab_badge_bg": "#D8F3DC",   # Mint Green
    "vocab_badge_text": "#1B4332", # Forest Green
}

@dataclass
class ComicPanel:
    panel_num: int
    scene_visual: str
    character: str
    sfx: str
    dialogue_fr: str
    dialogue_en: str

@dataclass
class ComicEpisode:
    unit_key: str
    title_fr: str
    title_en: str
    target_vocab: List[tuple]  # (English, French)
    panels: List[ComicPanel]

# ==========================================
# 2. FUNNY BILINGUAL COMICS LINKED TO UNITS
# ==========================================
COMIC_EPISODES: Dict[str, ComicEpisode] = {
    "Unit 1: Greetings & Politeness": ComicEpisode(
        unit_key="Unit 1: Greetings & Politeness",
        title_fr="Le Perroquet Trop Poli !",
        title_en="The Super Polite Parrot!",
        target_vocab=[("Hello", "Bonjour"), ("Please", "S'il vous plaît"), ("Thank you", "Merci"), ("No", "Non")],
        panels=[
            ComicPanel(
                panel_num=1,
                scene_visual="A boy in a red hoodie waves happily at a bright green parrot on a perch.",
                character="Léo",
                sfx="COUCOU!",
                dialogue_fr="Bonjour Coco ! Tu veux une banane ?",
                dialogue_en="Hello Coco! Do you want a banana?"
            ),
            ComicPanel(
                panel_num=2,
                scene_visual="The green parrot puffs its chest like a fancy gentleman wearing a tiny bow tie.",
                character="Coco",
                sfx="SQUAWK!",
                dialogue_fr="S'il vous plaît ! Avec de la glace !",
                dialogue_en="Please! With ice cream!"
            ),
            ComicPanel(
                panel_num=3,
                scene_visual="Léo hands over a giant banana split; the parrot eats it in one huge gulp.",
                character="Coco",
                sfx="MIAM / YUM!",
                dialogue_fr="Merci beaucoup, mon ami !",
                dialogue_en="Thank you very much, my friend!"
            ),
            ComicPanel(
                panel_num=4,
                scene_visual="Léo asks to share a bite; the parrot hides the empty bowl with a cheeky grin.",
                character="Coco",
                sfx="HÉHÉ!",
                dialogue_fr="Non ! Tout est fini !",
                dialogue_en="No! It is all gone!"
            ),
        ]
    ),
    "Unit 2: Numbers & Colors": ComicEpisode(
        unit_key="Unit 2: Numbers & Colors",
        title_fr="Le Caméléon Fou des Couleurs !",
        title_en="The Color-Crazy Chameleon!",
        target_vocab=[("One", "Un"), ("Three", "Trois"), ("Red", "Rouge"), ("Blue", "Bleu"), ("Yellow", "Jaune")],
        panels=[
            ComicPanel(
                panel_num=1,
                scene_visual="A little girl in a yellow dress holds one strawberry in front of a cute chameleon.",
                character="Mia",
                sfx="REGARDE!",
                dialogue_fr="Regarde ! Une fraise rouge !",
                dialogue_en="Look! One red strawberry!"
            ),
            ComicPanel(
                panel_num=2,
                scene_visual="The chameleon turns bright apple-red with goofy swirling eyes.",
                character="Zizou",
                sfx="POP!",
                dialogue_fr="Maintenant je suis tout rouge !",
                dialogue_en="Now I am all red!"
            ),
            ComicPanel(
                panel_num=3,
                scene_visual="Zizou jumps onto three blue blueberries and turns bright electric blue.",
                character="Zizou",
                sfx="BOING!",
                dialogue_fr="Un, deux, trois... Je suis bleu !",
                dialogue_en="One, two, three... I am blue!"
            ),
            ComicPanel(
                panel_num=4,
                scene_visual="Zizou sits on a yellow rubber duck and accidentally turns bright yellow with duck feathers.",
                character="Mia",
                sfx="COIN-COIN / QUACK!",
                dialogue_fr="Haha ! Tu es un canard jaune !",
                dialogue_en="Haha! You are a yellow duck!"
            ),
        ]
    ),
    "Unit 4: Animals": ComicEpisode(
        unit_key="Unit 4: Animals",
        title_fr="L'Éléphant Qui A Peur d'une Souris !",
        title_en="The Elephant Scared of a Mouse!",
        target_vocab=[("Elephant", "Éléphant"), ("Cat", "Chat"), ("Dog", "Chien"), ("Bird", "Oiseau")],
        panels=[
            ComicPanel(
                panel_num=1,
                scene_visual="A giant turquoise elephant flexes huge muscles in the sunny jungle.",
                character="Babarou",
                sfx="ROAR!",
                dialogue_fr="Je suis un éléphant très fort !",
                dialogue_en="I am a very strong elephant!"
            ),
            ComicPanel(
                panel_num=2,
                scene_visual="A tiny orange cat and a spotted puppy cheer for the elephant.",
                character="Chien & Chat",
                sfx="OUAF / WOOF!",
                dialogue_fr="Bravo ! Le chien et le chat adorent ça !",
                dialogue_en="Bravo! The dog and the cat love it!"
            ),
            ComicPanel(
                panel_num=3,
                scene_visual="A tiny yellow bird lands on the elephant's trunk with a loud tweet.",
                character="Oiseau",
                sfx="PIOU / TWEET!",
                dialogue_fr="Coucou ! Petit oiseau sur ton nez !",
                dialogue_en="Hello! Little bird on your nose!"
            ),
            ComicPanel(
                panel_num=4,
                scene_visual="The giant elephant leaps high into a tiny tree branch in comic panic.",
                character="Babarou",
                sfx="AÏE / YIKES!",
                dialogue_fr="Au secours ! Un monstre volant !",
                dialogue_en="Help! A flying monster!"
            ),
        ]
    ),
    "Unit 5: Food & Drinks": ComicEpisode(
        unit_key="Unit 5: Food & Drinks",
        title_fr="Le Robot Chef Cuisinier !",
        title_en="The Chef Robot!",
        target_vocab=[("Apple", "Pomme"), ("Milk", "Lait"), ("Egg", "Œuf"), ("Cake", "Gâteau")],
        panels=[
            ComicPanel(
                panel_num=1,
                scene_visual="A shiny sky-blue robot wearing a tall white chef hat holds an apple and milk.",
                character="Robo-Chef",
                sfx="BIP-BOP!",
                dialogue_fr="Je prépare un gâteau avec une pomme et du lait !",
                dialogue_en="I am making a cake with an apple and milk!"
            ),
            ComicPanel(
                panel_num=2,
                scene_visual="Robo-Chef juggles three eggs in the air with spinning robotic arms.",
                character="Robo-Chef",
                sfx="WHOOSH!",
                dialogue_fr="Un œuf, deux œufs, trois œufs !",
                dialogue_en="One egg, two eggs, three eggs!"
            ),
            ComicPanel(
                panel_num=3,
                scene_visual="SPLAT! An egg lands right on top of Robo-Chef's head like a sunny-side-up hat.",
                character="Léo",
                sfx="SPLATCH / SPLAT!",
                dialogue_fr="Oh non ! L'œuf est sur ta tête !",
                dialogue_en="Oh no! The egg is on your head!"
            ),
            ComicPanel(
                panel_num=4,
                scene_visual="Robo-Chef serves a giant rainbow cake while still wearing the fried egg on his head.",
                character="Robo-Chef",
                sfx="TA-DA!",
                dialogue_fr="Bon appétit ! Voici le gâteau surprise !",
                dialogue_en="Enjoy your meal! Here is the surprise cake!"
            ),
        ]
    ),
}

def get_comic_for_unit(unit_key: str) -> ComicEpisode:
    if unit_key not in COMIC_EPISODES:
        raise KeyError(f"No comic episode found for unit: {unit_key}")
    return COMIC_EPISODES[unit_key]
