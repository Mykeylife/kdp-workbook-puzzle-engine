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
    "Unit 6: My Body": ComicEpisode(
        unit_key="Unit 6: My Body",
        title_fr="Le Monstre Chatouilleux !",
        title_en="The Ticklish Monster!",
        target_vocab=[("Head", "Tête"), ("Hands", "Mains"), ("Feet", "Pieds"), ("Nose", "Nez")],
        panels=[
            ComicPanel(
                panel_num=1,
                scene_visual="A fluffy purple monster points proudly to its big green nose and silly horns on its head.",
                character="Momo",
                sfx="GROAR!",
                dialogue_fr="J'ai une grosse tête et un nez vert !",
                dialogue_en="I have a big head and a green nose!"
            ),
            ComicPanel(
                panel_num=2,
                scene_visual="Momo waves four giant fuzzy hands in the air trying to look scary.",
                character="Momo",
                sfx="BOUH / BOO!",
                dialogue_fr="Regarde mes quatre grandes mains !",
                dialogue_en="Look at my four big hands!"
            ),
            ComicPanel(
                panel_num=3,
                scene_visual="A tiny feather floats down and tickles Momo's giant striped feet.",
                character="Plume",
                sfx="GUILI-GUILI / TICKLE!",
                dialogue_fr="Oh ! Une plume chatouille mes pieds !",
                dialogue_en="Oh! A feather tickles my feet!"
            ),
            ComicPanel(
                panel_num=4,
                scene_visual="Momo rolls on the floor laughing uncontrollably with tears of joy.",
                character="Momo",
                sfx="HAHAHA!",
                dialogue_fr="Arrête ! Je ne suis plus un monstre méchant !",
                dialogue_en="Stop! I am not a scary monster anymore!"
            ),
        ]
    ),
    "Unit 7: Clothes": ComicEpisode(
        unit_key="Unit 7: Clothes",
        title_fr="Le Défilé de Mode du Chien !",
        title_en="The Dog's Fashion Show!",
        target_vocab=[("Hat", "Chapeau"), ("Shoes", "Chaussures"), ("Shirt", "Chemise"), ("Pants", "Pantalon")],
        panels=[
            ComicPanel(
                panel_num=1,
                scene_visual="A playful brown puppy sneaks into a bedroom closet full of colorful clothes.",
                character="Max",
                sfx="SNIFF-SNIFF!",
                dialogue_fr="Oh ! Une belle chemise bleue et un pantalon !",
                dialogue_en="Oh! A nice blue shirt and pants!"
            ),
            ComicPanel(
                panel_num=2,
                scene_visual="Max puts four giant red clown shoes on all four paws and wobbles.",
                character="Max",
                sfx="CLOP-CLOP!",
                dialogue_fr="Ces grandes chaussures rouges sont rigolotes !",
                dialogue_en="These big red shoes are funny!"
            ),
            ComicPanel(
                panel_num=3,
                scene_visual="Max puts a huge yellow sun hat with flowers on his head, covering his eyes.",
                character="Max",
                sfx="OUPS / OOPS!",
                dialogue_fr="Avec ce chapeau, je ne vois plus rien !",
                dialogue_en="With this hat, I cannot see anything!"
            ),
            ComicPanel(
                panel_num=4,
                scene_visual="Max struts into the living room like a fashion model while Léo and Mia laugh.",
                character="Mia",
                sfx="CLIC-CLAC / SNAP!",
                dialogue_fr="Bravo Max ! Tu es la star de la mode !",
                dialogue_en="Bravo Max! You are the fashion star!"
            ),
        ]
    ),
    "Unit 8: Weather & Seasons": ComicEpisode(
        unit_key="Unit 8: Weather & Seasons",
        title_fr="Le Nuage Qui Éternue !",
        title_en="The Sneezing Cloud!",
        target_vocab=[("Sun", "Soleil"), ("Rain", "Pluie"), ("Snow", "Neige"), ("Wind", "Vent")],
        panels=[
            ComicPanel(
                panel_num=1,
                scene_visual="A bright smiling sun shines over a picnic in the park.",
                character="Léo",
                sfx="YAY!",
                dialogue_fr="Super ! Le soleil brille aujourd'hui !",
                dialogue_en="Great! The sun is shining today!"
            ),
            ComicPanel(
                panel_num=2,
                scene_visual="A fluffy gray cloud floats over with a tickly nose about to sneeze.",
                character="Nuage",
                sfx="ATCHOUM / ACHOO!",
                dialogue_fr="Atchoum ! Oh non, voilà la pluie !",
                dialogue_en="Achoo! Oh no, here comes the rain!"
            ),
            ComicPanel(
                panel_num=3,
                scene_visual="The cloud blows a huge gust of wind and sneezes fluffy white snow onto the picnic.",
                character="Nuage",
                sfx="WHOOOSH!",
                dialogue_fr="Du vent et de la neige en été ?!",
                dialogue_en="Wind and snow in summer?!"
            ),
            ComicPanel(
                panel_num=4,
                scene_visual="Léo and Mia build a mini snowman next to their picnic basket under a rainbow.",
                character="Mia",
                sfx="HIHI!",
                dialogue_fr="Génial ! Un bonhomme de neige au soleil !",
                dialogue_en="Awesome! A snowman in the sun!"
            ),
        ]
    ),
    "Unit 9: School & Classroom": ComicEpisode(
        unit_key="Unit 9: School & Classroom",
        title_fr="Le Crayon Qui Dessine Tout Seul !",
        title_en="The Pencil That Draws By Itself!",
        target_vocab=[("Book", "Livre"), ("Pencil", "Crayon"), ("School", "École"), ("Teacher", "Professeur")],
        panels=[
            ComicPanel(
                panel_num=1,
                scene_visual="Léo sits at his school desk with an open book and a bright yellow pencil.",
                character="Léo",
                sfx="DING-DONG!",
                dialogue_fr="J'adore l'école ! J'ouvre mon livre.",
                dialogue_en="I love school! I open my book."
            ),
            ComicPanel(
                panel_num=2,
                scene_visual="The yellow pencil suddenly sprouts tiny cartoon eyes and dances across the paper.",
                character="Crayon",
                sfx="ZIG-ZAG!",
                dialogue_fr="Hé ! Mon crayon danse tout seul !",
                dialogue_en="Hey! My pencil is dancing by itself!"
            ),
            ComicPanel(
                panel_num=3,
                scene_visual="The pencil draws a giant funny pizza with eyes and legs on the notebook.",
                character="Crayon",
                sfx="SCRITCH-SCRATCH!",
                dialogue_fr="Il dessine une pizza qui court !",
                dialogue_en="It is drawing a running pizza!"
            ),
            ComicPanel(
                panel_num=4,
                scene_visual="The smiling teacher gives Léo's funny drawing a gold star sticker.",
                character="Professeur",
                sfx="SUPER!",
                dialogue_fr="Le professeur dit : « C'est très créatif ! »",
                dialogue_en="The teacher says: 'That is very creative!'"
            ),
        ]
    ),
    "Unit 10: Action Verbs": ComicEpisode(
        unit_key="Unit 10: Action Verbs",
        title_fr="La Course de la Tortue Turbo !",
        title_en="The Turbo Turtle Race!",
        target_vocab=[("Run", "Courir"), ("Jump", "Sauter"), ("Eat", "Manger"), ("Sleep", "Dormir")],
        panels=[
            ComicPanel(
                panel_num=1,
                scene_visual="A fast rabbit and a tiny green turtle line up at a colorful race starting line.",
                character="Lapin",
                sfx="PRÊT / READY!",
                dialogue_fr="Je vais courir super vite !",
                dialogue_en="I am going to run super fast!"
            ),
            ComicPanel(
                panel_num=2,
                scene_visual="The rabbit stops mid-race to eat a giant pile of carrots and falls asleep under a tree.",
                character="Lapin",
                sfx="ZZZ...",
                dialogue_fr="Je vais manger une carotte et dormir un peu.",
                dialogue_en="I am going to eat a carrot and sleep a little."
            ),
            ComicPanel(
                panel_num=3,
                scene_visual="The turtle straps on spring shoes and bounces high over the sleeping rabbit.",
                character="Tortue",
                sfx="BOING-BOING!",
                dialogue_fr="Regarde-moi sauter par-dessus le lapin !",
                dialogue_en="Watch me jump over the rabbit!"
            ),
            ComicPanel(
                panel_num=4,
                scene_visual="The turtle crosses the finish line wearing a golden trophy crown while everyone cheers.",
                character="Tortue",
                sfx="HOURRA / HOORAY!",
                dialogue_fr="J'ai gagné ! Vive la tortue turbo !",
                dialogue_en="I won! Hooray for the turbo turtle!"
            ),
        ]
    ),
}

def get_comic_for_unit(unit_key: str) -> ComicEpisode:
    if unit_key not in COMIC_EPISODES:
        raise KeyError(f"No comic episode found for unit: {unit_key}")
    return COMIC_EPISODES[unit_key]
