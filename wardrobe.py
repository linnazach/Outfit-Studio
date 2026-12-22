from dataclasses import dataclass
from itertools import product
import random
@dataclass
class WardrobeItem:
    name: str
    category: str
    color: str
    style: str
    pattern: str
    image_url: str


WARDROBE = [
    WardrobeItem("Ivory one-shoulder top", "top", "ivory", "formal", "solid",
                 "wardrobe/beige_longsleeve.png"),
    WardrobeItem("Red turtleneck", "top", "red", "casual", "solid",
                 "wardrobe/red_turtleneck.png"),
    WardrobeItem("Green sweater", "top", "green", "casual", "solid",
                 "wardrobe/green_sweater.png"),
    WardrobeItem("Black lace-trim top", "top", "black", "casual", "solid",
                 "wardrobe/simple_black_lace_top.png"),
    WardrobeItem("Velvet lace camisole", "top", "dark green", "formal", "lace",
                 "wardrobe/velvet_lace_top.png"),
    WardrobeItem("Sheer lace camisole", "top", "brown", "formal", "lace",
                 "wardrobe/seethrough_lace_top.png"),
    WardrobeItem("Checked shirt", "top", "dark green", "casual", "checked",
                 "wardrobe/checkered_shirt.png"),
    WardrobeItem("Black tailored trousers", "bottom", "black", "formal", "solid",
                 "wardrobe/tailored_pants_black.png"),
    WardrobeItem("Blue jeans", "bottom", "blue", "casual", "solid",
                 "wardrobe/jeans.png"),
    WardrobeItem("Brown tailored bermuda", "bottom", "brown", "formal", "solid",
                 "wardrobe/brown_tailored_bermuda.png"),
    WardrobeItem("Grey mini skirt", "bottom", "grey", "casual", "solid",
                 "wardrobe/gray_miniskirt.png"),
    WardrobeItem("Embellished shorts", "bottom", "black", "formal", "embellished",
                 "wardrobe/sequin_shorts.png"),
    WardrobeItem("Black belted coat", "outerwear", "black", "formal", "solid",
                 "wardrobe/black_coat.png"),
    WardrobeItem("Brown suede jacket", "outerwear", "brown", "casual", "solid",
                 "wardrobe/brown_suede_jacket.png"),
    WardrobeItem("Grey tweed jacket", "outerwear", "grey", "formal", "tweed",
                 "wardrobe/grey_jacket.png"),
    WardrobeItem("Black ballet flats", "shoes", "black", "casual", "solid",
                 "wardrobe/black_baletflats.png"),
    WardrobeItem("Fur-lined loafers", "shoes", "black", "casual", "solid",
                 "wardrobe/fur_loafers.png"),
    WardrobeItem("Black knee-high boots", "shoes", "black", "formal", "solid",
                 "wardrobe/black_boots.png"),
    WardrobeItem("Brown suede boots", "shoes", "brown", "formal", "solid",
                 "wardrobe/brown_suede_boots.png"),
    WardrobeItem("Blue satin bag", "bag", "teal", "formal", "solid",
                 "wardrobe/blue_satin_bag.png"),
    WardrobeItem("Evening clutch", "bag", "black", "evening", "tweed",
                 "wardrobe/night_clutch.png"),
    WardrobeItem("Suede shoulder bag", "bag", "brown", "casual", "solid",
                 "wardrobe/suede_bag.png"),
    WardrobeItem("Black quilted bag", "bag", "black", "casual", "solid",
                 "wardrobe/black_shoulder_bag.png"),
]


NEUTRALS = {"black", "grey", "ivory", "brown", "blue"}

def color_score(outfit):
    accents = {item.color for item in outfit if item.color not in NEUTRALS}
    if len(accents) <= 1:
        return 3
    if len(accents) == 2:
        return 1
    return -3

CLASHES = [{"grey", "brown"}, {"red", "green"}]

def clash_score(outfit):
    colors = {item.color for item in outfit}
    if any(pair <= colors for pair in CLASHES):
        return -10
    return 0

STYLE_LEVEL = {"casual": 1, "formal": 2, "evening": 3}

def style_score(outfit):
    levels = [STYLE_LEVEL[item.style] for item in outfit]
    diff = max(levels) - min(levels)
    if diff == 0:
        return 3
    elif diff == 1:
        return 1
    else:
        return -3

BOLD_PATTERNS = {"checked", "embellished"}

def pattern_score(outfit):
    bold_items = [item for item in outfit if item.pattern in BOLD_PATTERNS]
    if len(bold_items) == 0:
        return 3
    elif len(bold_items) == 1:
        return 1
    else:
        return -3

def score_outfit(outfit):
    return color_score(outfit) + style_score(outfit) + pattern_score(outfit) + clash_score(outfit)


def pick(*names):
    return [item for item in WARDROBE if item.name in names]

def options(category, selected):
    chosen = [i for i in selected if i.category == category]
    if chosen:
        return chosen
    return [item for item in WARDROBE if item.category == category]

REPEATABLE = {"outerwear", "bag"}

def is_different(outfit, other, selected):
    return all(a.name != b.name
               or a in selected
               or a.category in REPEATABLE
               for a, b in zip(outfit, other))

CATEGORIES = ["top", "bottom", "shoes", "outerwear", "bag"]

def suggest(selected, n=3):
    outfits = list(product(*(options(c, selected) for c in CATEGORIES)))
    random.shuffle(outfits)
    outfits = [o for o in outfits if score_outfit(o) > 5]
    ranked = sorted(outfits, key=score_outfit, reverse=True)

    results = []
    for outfit in ranked:
        if all(is_different(outfit, other, selected) for other in results):
            results.append(outfit)
        if len(results) == n:
            break
    return results

from pyscript import document, when

def img(item):
    return f'<img src="{item.image_url}" alt="{item.name}">'

# 1. μια κάρτα με checkbox για κάθε ρούχο
document.querySelector("#wardrobe").innerHTML = "".join(
    f'<label class="piece"><input type="checkbox" value="{item.name}">'
    f'{img(item)}<strong>{item.name}</strong></label>'
    for item in WARDROBE
)

message = document.querySelector("#message")
button = document.querySelector("#suggest")
button.disabled = False
message.textContent = "Choose 1 or 2 pieces."

# 2. τι γίνεται όταν πατάς το κουμπί
@when("click", "#suggest")
def show_outfits(event):
    boxes = document.querySelectorAll("#wardrobe input:checked")
    selected = pick(*[box.value for box in boxes])
    results = document.querySelector("#results")
    results.innerHTML = ""

    categories = {item.category for item in selected}
    if not 1 <= len(selected) <= 2 or len(categories) != len(selected):
        message.textContent = "Choose 1 or 2 pieces from different categories."
        return

    outfits = suggest(selected)
    message.textContent = "Your best matches" if outfits else "No strong match, try another piece."
    results.innerHTML = "".join(
        '<article class="outfit">' + "".join(img(i) for i in outfit) + "</article>"
        for outfit in outfits
    )