import json

OUT = "/home/user/maya1-fastapi/manga/chapters/v6ch01_prompts.json"

NAR = ("the blond young man (reference: about sixteen, lean, long straight blond hair falling past his "
       "shoulders and covering his right eye, faint whisker marks, plain blue eyes, plain black "
       "long-sleeved high-necked shirt with a small red spiral on the chest, black trousers, no headband, "
       "no gloves)")
NAR_LOCK = ("His visible eye is plain blue in every panel: an ordinary blue iris with a round black pupil. "
            "He is bare-headed and bare-handed, dressed only in plain black, with nothing at his belt or on "
            "his back.")
KAK = ("the masked silver-haired man (reference: tall and lean, spiky silver-grey hair swept to one side, "
       "dark cloth mask over his face below the nose, slanted forehead protector covering one eye so only "
       "one eye shows, dark navy uniform under a green flak vest)")
ZET = ("the plant creature split vertically black and white (reference: a lean humanoid divided straight "
       "down the middle of face and body, round yellow eyes, a wide grin, a large open green "
       "venus-flytrap shell of leaves around his head)")
ZET_LOCK = ("His split never mirrors: seen from the front or three-quarters, his WHITE half is on the "
            "viewer's LEFT and his BLACK half on the viewer's RIGHT, exactly as on the reference sheet. He "
            "rises out of the solid rock and is only ever seen from the waist up.")
LIGHT = ("One continuous early morning: a low sun to the RIGHT, behind the figures' backs, lays warm "
         "pale-gold light across the bare grey stone and a bright rim along hair and shoulders, with long "
         "soft shadows falling to the left. The sky is pale and clear, almost white near the horizon; below "
         "and to the left the village roofs sit in a soft blue-grey morning haze.")
PLACE = ("The bare flat stone ledge along the top of the Hokage Monument cliff (reference), well to the "
         "side of the great carved faces and on none of them, with Konoha spread out far below to the left.")
LOOK = ("LOOK. A key frame from a high-budget anime adaptation laid out as a manga page: crisp cel shading "
        "with three or four tones per surface, one strong light source per panel with rim light on the "
        "figures, painted backgrounds with depth and atmosphere, characters lit by the same light as the "
        "scene.")
NUM = {5: "Five", 6: "Six"}
WORD = {3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}


def opening(n, layout):
    return ("Create one finished, full-colour Naruto manga page in portrait 9:16. It reads RIGHT TO LEFT: "
            "the first panel is top-right, then leftward across each row, then down to the next row. "
            f"{NUM[n]} panels of deliberately unequal sizes, separated by thin white gutters. {layout}")


def lettering(n, detail):
    return (f"LETTERING. Exactly {WORD[n]} balloons, in clean bold capital comic lettering, spelled exactly "
            f"as written above, in the order listed. {detail}")


SPEECH = "Speech balloons have a short pointed tail to the speaker's mouth"
OFFT = "an off-panel line has its tail running out of the panel edge named, toward the unseen speaker"
NOWORDS = "No other words anywhere."

pages = []


def page(pid, refs, n, layout, scene, panels, let):
    prompt = "\n\n".join([opening(n, layout), "THE SCENE. " + scene,
                          "THE PANELS.\n" + "\n".join(panels), let, LOOK])
    pages.append({"pid": pid, "refs": refs, "tier": "high", "prompt": prompt})


# ---------------- Page 1
page("p01", ["naruto_v6", "env_monument"], 5,
     "Layout: one tall strip down the whole right side of the page; to its left, a wide top panel, a "
     "middle row split into two, and a wide bottom band.",
     f"{PLACE} Early morning. {LIGHT} The mood is still and chosen: a solitude he came up here for, not "
     f"sentiment. {NAR.capitalize()} sits alone on the ledge, facing left out over the village; nobody "
     f"else is on the clifftop and nothing near him moves. {NAR_LOCK}",
     [
         "1 (right side, a tall full-height strip, the largest panel): an extreme-wide vertical view from "
         "high above. The whole upper part of the strip is clear, plain pale morning sky, left completely "
         "empty. Far below, small at the lower right, the blond young man sits on the bare clifftop "
         "ledge, back three-quarters to us, facing left over Konoha; the carved faces are off to one side. "
         "Morning haze fills the middle distance. Centred in the empty sky at the top is the chapter "
         "title: \"CHAPTER 1 — UNWANTED GUESTS\".",
         "2 (top left, wide): a downward view onto a Konoha market street running across the frame: "
         "awnings, stalls, small figures walking left, a laundry line stirring in the breeze. Any shop "
         "signs are illegible scribble. No text.",
         "3 (middle row, right, medium close): Naruto's profile at the right of the frame facing left, his "
         "long hair pulled left by the wind, his plain blue eye on the street below. He thinks: "
         "\"NO MISSIONS. NO BATTLES. NOT UNTIL IT PASSES.\"",
         "4 (middle row, left, a narrower insert close-up): his bare right hand lying open on his knee, "
         "palm up, fingers slightly spread, drawn with a faint doubled outline so it reads as a fine "
         "tremor; no face in frame. He thinks: \"IT IS WORSE THIS MORNING.\"",
         "5 (bottom left, a wide band under the left column): medium-long from behind. Naruto small at "
         "centre-right, back to us, facing left; the village fills the lower half and the sky the upper. "
         "He thinks: \"SOON.\"",
     ],
     "LETTERING. Exactly three balloons plus one chapter title, in clean bold capital comic lettering, "
     "spelled exactly as written above. The three balloons (panels 3, 4 and 5) are thought balloons: "
     "tail-less clouds trailed by a few small bubbles, each placed in the upper left of its panel. The "
     "chapter title \"CHAPTER 1 — UNWANTED GUESTS\" is bold capital title lettering with no balloon and no "
     "tail, centred in the empty sky at the top of panel 1. No sound effects. " + NOWORDS)

# ---------------- Page 2
page("p02", ["naruto_v6", "kakashi", "env_monument"], 6,
     "Layout: three rows; the top-left panel is the widest of the top row and the focal panel.",
     f"{PLACE} The same morning, a few minutes later. {LIGHT} The mood is a private moment about to be "
     f"interrupted. {NAR.capitalize()} sits alone on the ledge facing left over the village. {NAR_LOCK} "
     f"In the bottom row, {KAK} arrives from the far right, walking left along the clifftop toward him.",
     [
         "1 (top right, narrower): close-up of the same bare open right hand on his knee, the fingers now "
         "spreading fully; no face in frame. He thinks: \"MY BODY ARGUES WITH ME.\"",
         "2 (top left, wider, the focal panel): extreme close-up of Naruto's left eye filling the frame, "
         "lashes and brow visible, the iris a flat plain blue with an ordinary round pupil and no pattern "
         "of any kind. He thinks: \"UNWANTED GUESTS.\"",
         "3 (middle right, wide): medium close. His hand closes into a fist on his knee; his jaw shows at "
         "the upper right of the frame, facing left. He thinks: \"THEY WILL NOT STAY.\"",
         "4 (middle left): medium. Naruto's head turns to the right, his eyes cutting to the right edge, "
         "while his body still faces left. He thinks: \"KAKASHI.\"",
         "5 (bottom right): medium-long. The masked silver-haired man walks in from the far right along "
         "the clifftop ledge, moving left, one hand in his pocket and a small orange book open in the "
         "other; Naruto sits unmoving at the far left edge of the panel. Kakashi says: \"THE VIEW IS QUITE "
         "LOVELY FROM HERE.\" Below it he says: \"THOUGH I AM TOLD THE BEST SEAT IS ON THE YONDAIME'S "
         "HEAD.\"",
         "6 (bottom left): close-up. Naruto faces left, eyes forward over the village, giving no reply and "
         "no turn. Kakashi, off-panel to the right, says: \"STILL AS TALKATIVE AS EVER.\" (tail runs out of "
         "the right edge toward him)",
     ],
     lettering(7, "Panels 1 to 4 are Naruto's thoughts: tail-less clouds trailed by a few small bubbles. "
               f"Panels 5 and 6 are Kakashi's speech balloons. {SPEECH}; {OFFT}. No sound effects. {NOWORDS}"))

# ---------------- Page 3
page("p03", ["naruto_v6", "kakashi", "env_monument"], 6,
     "Layout: a full-width top band; a middle row of three narrow panels; a bottom row of two.",
     f"{PLACE} The same morning. {LIGHT} The mood is dry and guarded. {KAK.capitalize()} has sat down on "
     f"the ledge to the right of {NAR}. This sets the fixed axis for the chapter: Naruto on the left, "
     f"Kakashi on the right, the village below and to the left. {NAR_LOCK}",
     [
         "1 (top, full-width band): wide two-shot from a high three-quarter angle behind them. Kakashi "
         "lowers himself to sit at the right and pushes his orange book into the pouch at his hip; Naruto "
         "sits at the left facing out over the village and does not turn. Kakashi says: \"YOU DO NOT MAKE "
         "THINGS EASY FOR ANYONE.\" Below it he says: \"NOT EVEN ME, AND I HAVE HAD FOUR YEARS OF "
         "PRACTICE.\"",
         "2 (middle row, right, narrow): close-up of Kakashi's single uncovered eye, angled left toward "
         "Naruto outside the panel. No text.",
         "3 (middle row, centre): close-up of Naruto's profile, now facing right, level and unhurried. He "
         "says: \"I DISLIKE EASY THINGS.\"",
         "4 (middle row, left, narrow): tight close-up on Naruto's mouth and jaw, facing right. He says: "
         "\"DIFFICULT THINGS ARE MORE INTERESTING.\"",
         "5 (bottom right): medium on Kakashi, sitting with one elbow on a raised knee, facing left. He "
         "says: \"SO YOU COMPLICATE PEOPLE FOR SPORT?\" At the lower left, Naruto, off-panel to the left, "
         "says: \"DO YOU NOT ENJOY A PUZZLE?\" (tail runs out of the left edge toward him)",
         "6 (bottom left, the focal panel): two-shot in profile, Naruto at left facing right, Kakashi at "
         "right facing left; their eyes meet for one brief beat and break. Kakashi says (upper right): "
         "\"SOMETIMES.\" Naruto says (lower left), flat, his head not moving: \"WHAT DO YOU WANT?\"",
     ],
     lettering(8, f"{SPEECH}; {OFFT}. No thought balloons and no sound effects. {NOWORDS}"))

# ---------------- Page 4
page("p04", ["naruto_v6", "kakashi", "env_monument"], 6,
     "Layout: a top row of two (the left one wider); a full-width middle band; a bottom row of three narrow "
     "panels.",
     f"{PLACE} The same morning. {LIGHT} The mood is Kakashi finally getting to the point. {NAR.capitalize()} "
     f"sits on the left, {KAK} on the right, both facing out over the village. {NAR_LOCK}",
     [
         "1 (top right): close-up of Kakashi facing left, his visible eye lowered, a long exhale moving "
         "his mask. He says: \"ALL RIGHT. THE POINT.\"",
         "2 (top left, wider): medium. Kakashi turns forward and looks out over the village to the left "
         "rather than at Naruto. He says: \"IN TEAM SEVEN I TRIED TO BEFRIEND YOU.\"",
         "3 (middle, full-width band): wide two-shot. Both men sit facing forward-left over Konoha, neither "
         "looking at the other; the carved cliff face drops away below them. Kakashi says, upper right: "
         "\"EVERY TIME, YOU SHOT ME DOWN.\" Then, lower left: \"I ASSUMED I HAD DONE SOMETHING WRONG.\" "
         "Then, lower right: \"AND I NEVER ONCE ASKED YOU OUTRIGHT. THAT WAS MINE.\"",
         "4 (bottom right, narrow): close-up of Naruto facing right, his eyes closing. Kakashi, off-panel "
         "to the right, says: \"WELL?\" (tail runs out of the right edge toward him)",
         "5 (bottom centre, identical framing): the same close-up, the eyes opening, plain blue. Naruto "
         "says: \"YOU DID NOTHING WRONG.\"",
         "6 (bottom left, one step tighter): Naruto's face fills the frame, facing right, expression flat. "
         "He says: \"I DID NOT LIKE HAVING PEOPLE CLOSE TO ME.\"",
     ],
     lettering(8, f"{SPEECH}; {OFFT}. No thought balloons and no sound effects. {NOWORDS}"))

# ---------------- Page 5
page("p05", ["naruto_v6", "kakashi", "env_monument"], 6,
     "Layout: a top row of three narrow close-ups; a full-width middle band that is the focal panel; a "
     "bottom row of two.",
     f"{PLACE} The same morning. {LIGHT} The mood is the opening Kakashi thought he heard closing again. "
     f"{NAR.capitalize()} sits on the left, {KAK} on the right. {NAR_LOCK}",
     [
         "1 (top right, narrow): close-up of Kakashi facing left, the visible eye sharpening. He says: "
         "\"DID NOT?\"",
         "2 (top centre): close-up of Naruto facing right, unmoved. He says: \"STILL DO NOT.\"",
         "3 (top left, narrow): close-up of Kakashi facing left; the eye goes flat and the crease under it "
         "deepens. He says: \"...RIGHT.\"",
         "4 (middle, full-width band, the focal panel): wide, low horizon. Both men sit small at upper "
         "centre on the clifftop ledge, Naruto left and Kakashi right, with Konoha enormous below and "
         "behind them; neither looks at the other. Kakashi says, upper right: \"BEFORE I CAME UP HERE I "
         "ASKED MYSELF WHY I KEEP TRYING.\" Then, lower left: \"YOU DO NOT CALL SENSEI YOUR FATHER. YOU DO "
         "NOT WANT FRIENDS.\" Both tails descend to his small figure.",
         "5 (bottom right): medium. Kakashi turns his head left toward Naruto, the first time he has "
         "turned to him. He says: \"THE ANSWER I FOUND WAS THAT YOU ARE HIS SON.\"",
         "6 (bottom left): close-up. Naruto still faces left over the village and does not turn to receive "
         "the line. He says: \"THEN YOUR REASON IS A DEAD MAN.\" Below it he says: \"YOU HAVE BEEN KEEPING "
         "FAITH WITH A CORPSE.\"",
     ],
     lettering(8, f"{SPEECH}. No thought balloons and no sound effects. {NOWORDS}"))

# ---------------- Page 6
page("p06", ["naruto_v6", "kakashi", "env_monument"], 6,
     "Layout: three rows of two; the top-left panel is wider than the top-right.",
     f"{PLACE} The same morning. {LIGHT} The mood is a quiet apology given in full and met with nothing. "
     f"{KAK.capitalize()} sits on the right and does almost all the talking; {NAR}, on the left, appears "
     f"only in the bottom row. {NAR_LOCK}",
     [
         "1 (top right): close-up of Kakashi facing left, his eye steady. He says: \"THAT WAS THE REASON I "
         "STARTED.\" Below it he says: \"IT IS NOT THE REASON I KEPT COMING.\"",
         "2 (top left, wider): medium. Kakashi sits forward, forearms on his knees, facing left. He says: "
         "\"I GUARDED YOUR MOTHER WHILE SHE CARRIED YOU.\" Below it he says: \"SHE TALKED TO ME THROUGH THE "
         "WINDOW WHEN SHE COULD NOT SLEEP.\"",
         "3 (middle right): close-up. Kakashi's visible eye closes. He says: \"AFTER YOU WERE BORN, I "
         "STOPPED.\"",
         "4 (middle left): close-up. Kakashi's eye opens and angles left toward Naruto. He says: \"I AM "
         "SORRY FOR THE YEARS I LEFT YOU IN.\"",
         "5 (bottom right): close-up of the blond young man facing left over the village, completely "
         "unreadable; nothing in his face has moved. Kakashi, off-panel to the right, says: \"SAY "
         "SOMETHING. ANYTHING.\" (tail runs out of the right edge toward him)",
         "6 (bottom left): tight close-up. Naruto's head turns right and his plain blue eye comes up "
         "level. He says: \"LISTEN.\"",
     ],
     lettering(8, f"{SPEECH}; {OFFT}. No thought balloons and no sound effects. {NOWORDS}"))

# ---------------- Page 7
page("p07", ["naruto_v6", "kakashi", "env_monument"], 6,
     "Layout: a full-width top band; a middle row of three narrow close-ups; a bottom row of two, the right "
     "one the focal panel.",
     f"{PLACE} The same morning. {LIGHT} The mood is a cold, orderly answer. {NAR.capitalize()} sits on "
     f"the left and has turned fully to face {KAK}, who sits on the right. In the focal panel we see the "
     f"monument from below: the great carved stone face of the Fourth Hokage, a young man with spiky "
     f"carved hair, with Naruto sitting on flat stone beside it. {NAR_LOCK}",
     [
         "1 (top, full-width band): wide two-shot. Naruto at left has turned fully to face right; Kakashi "
         "at right faces left; their eyes meet and hold across the whole panel, the first real look "
         "between them. Naruto says, upper right: \"I WILL SAY THIS ONCE AND NEVER AGAIN.\" Then, lower "
         "left: \"I DISLIKE PETTY THINGS FROM THE PAST. BUT YOU TRIED, SO I WILL ANSWER.\"",
         "2 (middle row, right, narrow): close-up of Naruto facing right, eyes level. He says: \"WHAT DO "
         "YOU THINK I FEEL WHEN I SEE MINATO'S FACE?\"",
         "3 (middle row, centre): close-up of Kakashi facing left, hesitating, the eye narrowing. He says: "
         "\"...THE MAN WHO MADE YOUR LIFE MISERABLE?\"",
         "4 (middle row, left, narrow): close-up of Naruto facing right, no change of expression. He says: "
         "\"NOTHING. I LOOK AWAY.\"",
         "5 (bottom right, the focal panel): extreme-wide low angle from below the cliff. The weathered, "
         "enormous carved stone face of the Fourth Hokage fills the frame; at the upper right, on the "
         "clifftop ledge clearly beside the head, Naruto is a tiny seated figure facing away from it. "
         "Naruto says: \"A DEAD MAN IS NOT WORTH THE TIME.\" (tail rises to his small figure on the ledge)",
         "6 (bottom left): close-up of Naruto facing right, eyes on Kakashi. He says: \"WHAT DO I FEEL WHEN "
         "THE VILLAGERS SMILE AT ME?\" Below it he says: \"THEY SMILE AT ME IN THE STREET NOW.\"",
     ],
     lettering(8, f"{SPEECH}. No thought balloons and no sound effects. {NOWORDS}"))

# ---------------- Page 8
page("p08", ["naruto_v6", "kakashi", "env_monument"], 6,
     "Layout: a top row of three narrow panels; a full-width middle band; a bottom row of two.",
     f"{PLACE} The same morning. {LIGHT} The mood is dismissal after dismissal. {NAR.capitalize()} sits "
     f"on the left facing right, {KAK} on the right facing left. One panel looks straight down at a street "
     f"in the village below. {NAR_LOCK}",
     [
         "1 (top right, narrow): close-up of Kakashi facing left, giving a small shake of the head. He says: "
         "\"I DO NOT KNOW.\" Below it he says: \"TELL ME.\"",
         "2 (top centre): close-up of Naruto facing right. He says: \"NUISANCES.\"",
         "3 (top left, narrow): a high-angle long shot straight down onto a Konoha street far below, a "
         "handful of upturned, smiling faces among the stalls; any signs are illegible scribble. Naruto, "
         "off-panel, says: \"INSECTS I COULD CRUSH WHENEVER I WISH.\" (tail runs out of the upper-right "
         "corner toward him)",
         "4 (middle, full-width band): wide two-shot, Naruto at left facing right, Kakashi at right facing "
         "left, empty pale sky behind them. Kakashi says, upper right: \"THEN YOU HAVE NOT FORGIVEN THEM.\" "
         "Naruto says, lower left: \"FORGIVE. I DO NOT KNOW HOW TO USE THAT WORD.\"",
         "5 (bottom right): close-up of Naruto facing right, chin level. He says: \"AND JIRAIYA?\" Below it "
         "he says: \"NOTHING. I CARE NOT FOR THE MAN.\"",
         "6 (bottom left): close-up of Kakashi facing left, the visible eye lowered; he does not argue. He "
         "says: \"HE WOULD SAY THE SAME OF HIMSELF.\"",
     ],
     lettering(9, f"{SPEECH}; {OFFT}. No thought balloons and no sound effects. {NOWORDS}"))

# ---------------- Page 9
page("p09", ["naruto_v6", "kakashi", "env_monument"], 5,
     "Layout: a top row of two; a tall full-width middle band that is the largest and focal panel; a short "
     "bottom row of two.",
     f"{PLACE} The same morning. {LIGHT} The mood is a single exception granted and immediately fenced. "
     f"{NAR.capitalize()} sits on the left, turned fully toward {KAK}, who sits on the right. {NAR_LOCK}",
     [
         "1 (top right): close-up in profile against open sky. Naruto's profile at the left of the frame "
         "facing right; behind him nothing but flat pale sky. He says: \"THERE ARE MANY PEOPLE I SHOULD "
         "WATCH DIE AND NOT CARE, EVEN THE SLIGHTEST.\" Below it he says: \"I HAVE COUNTED THEM.\"",
         "2 (top left): a wide downward view of Konoha, entirely ordinary: a cart, a rooftop, two children "
         "running left. Naruto, off-panel, says: \"EVEN THIS VILLAGE COULD BE KILLED IN FRONT OF ME AND I "
         "WOULD NOT AVENGE IT.\" (tail runs out of the upper-right corner toward him)",
         "3 (middle, full-width band, the largest panel): dominant eye-level two-shot. Naruto sits at left, "
         "turned fully right, his plain blue eye locked on Kakashi at right; Kakashi faces left and meets "
         "it. The space between them is empty stone and empty sky. Naruto says: \"BUT YOU ARE NOT ONE OF "
         "THEM.\"",
         "4 (bottom right): close-up of Kakashi facing left; the visible eye softens and his shoulders drop "
         "for the first time. He says: \"...I THOUGHT FOR A SECOND THAT—\"",
         "5 (bottom left): close-up of Naruto facing right, cutting across him; nothing in his face has "
         "warmed. He says: \"KAKASHI.\" Below it he says: \"THOSE WORDS HAVE SOLVED EVERYTHING. DO NOT LET "
         "ANY OTHER THOUGHT FIND ROOM IN YOUR HEAD.\"",
     ],
     lettering(7, f"{SPEECH}; {OFFT}. No thought balloons and no sound effects. {NOWORDS}"))

# ---------------- Page 10
page("p10", ["naruto_v6", "kakashi", "env_monument"], 6,
     "Layout: three rows of two; the top-left panel is wider than the top-right.",
     f"{PLACE} The same morning. {LIGHT} The mood is a warm goodbye answered with a rule. {KAK.capitalize()} "
     f"has stood up and is leaving to the right; {NAR} stays seated on the left. {NAR_LOCK} Kakashi leaves "
     f"with only a small swirl of leaves behind him.",
     [
         "1 (top right): medium. Kakashi stands at the centre of the frame brushing grit from his trousers, "
         "facing left toward Naruto, who is seated at the left edge. He says: \"YOU SHOULD LIGHTEN UP "
         "SOMETIMES, NARUTO.\"",
         "2 (top left, wider): medium. Kakashi turns right, his back to Naruto, one hand lifting in a half "
         "wave; Naruto stays seated at the far left edge. Kakashi says: \"THANKS FOR THE TIME. I WILL SEE "
         "YOU AROUND.\"",
         "3 (middle right): close-up of Naruto seated, facing left over the village again, not watching him "
         "go. He says: \"DO NOT COME TO ME AGAIN WITHOUT SOMETHING IMPORTANT TO SAY.\"",
         "4 (middle left): medium from behind. Kakashi has stopped mid-step with his back to us, head half "
         "turned left over his shoulder. He says: \"MAA, MAA. AND HERE I THOUGHT WE WERE GOING TO BE GOOD "
         "FRIENDS.\" Below it he says: \"WORTH A TRY.\"",
         "5 (bottom right): close-up. Naruto has turned right and gives a completely blank stare, his plain "
         "blue eye wide open and empty. He says: \"STAY AWAY, KAKASHI.\" Below it he says: \"I HAVE NO NEED "
         "FOR TRIVIAL THINGS AS FRIENDSHIP.\"",
         "6 (bottom left): medium of empty stone. The patch of ledge where Kakashi stood is empty; a small "
         "dispersing swirl of leaves is the only trace, and nobody is in frame. A small sound effect sits "
         "at the swirl: \"FWSH\". Naruto, off-panel to the right, says: \"GO. YOU HAVE DISTURBED ENOUGH OF "
         "MY PEACE.\" (tail runs out of the right edge toward him)",
     ],
     lettering(8, f"{SPEECH}; {OFFT}. No thought balloons. One small sound effect only, \"FWSH\", in light "
               f"hand-drawn letters at the leaf swirl in panel 6. {NOWORDS}"))

# ---------------- Page 11
page("p11", ["naruto_v6", "zetsu", "env_monument"], 6,
     "Layout: a full-width top band; a middle row of three narrow panels; a bottom row of two.",
     f"{PLACE} The same morning, moments after Kakashi has gone. {LIGHT} The mood shifts from solitude to "
     f"an uncanny witness who was there all along. {NAR.capitalize()} sits alone on the ledge. {NAR_LOCK} "
     f"Then {ZET} rises up out of the solid stone of the ledge to Naruto's right, facing him. {ZET_LOCK}",
     [
         "1 (top, full-width band): wide. Naruto alone at centre-left on the clifftop ledge, facing left, "
         "the sky filling the upper two thirds; nothing else in frame. He thinks: \"ALONE, THEN.\"",
         "2 (middle row, right, narrow): medium. Zetsu rises out of the solid stone at the right of the "
         "frame beside Naruto, head and one shoulder clear of the rock, facing left; Naruto's shoulder is at "
         "the left edge. A small sound effect sits at the stone: \"SHF\". Zetsu says: \"THAT WAS "
         "INTERESTING.\"",
         "3 (middle row, centre): close-up. Naruto's plain blue eye cuts right without his head turning. He "
         "says: \"YOU WERE HERE THE WHOLE TIME.\"",
         "4 (middle row, left, narrow): close-up of Zetsu facing left, nodding once. He says: \"YOU DID NOT "
         "SENSE ME?\"",
         "5 (bottom right): two-shot. Naruto seated at left facing right; Zetsu risen to the waist out of "
         "the rock at right, facing left. Naruto says, upper right: \"IT IS IMPOSSIBLE TO SENSE YOU.\" "
         "Zetsu says, lower left: \"YOU ALWAYS LOOK AT MY POSITION BEFORE I APPEAR.\"",
         "6 (bottom left): close-up of Naruto facing right, flat. He says: \"I FEEL THE GROUND OPEN. "
         "NOTHING MORE.\" Below it, Zetsu, off-panel to the right, says: \"THEN I AM STILL OF SOME USE.\" "
         "(tail runs out of the right edge toward him)",
     ],
     lettering(8, "Panel 1 is Naruto's thought: a tail-less cloud trailed by a few small bubbles. "
               f"{SPEECH}; {OFFT}. One small sound effect only, \"SHF\", in light hand-drawn letters at the "
               f"stone in panel 2. {NOWORDS}"))

# ---------------- Page 12
page("p12", ["naruto_v6", "zetsu", "env_monument"], 6,
     "Layout: a top row of two (the left wider); a middle strip of three equal, identically framed eye "
     "close-ups; a full-width bottom band.",
     f"{PLACE} The same morning. {LIGHT} The mood is an evasive answer contradicted by three silent "
     f"panels. {NAR.capitalize()} sits on the left; {ZET} is risen waist-deep from the stone on the right, "
     f"facing him. {ZET_LOCK} {NAR_LOCK} In the middle row he tries to wake his eye and it stays blue.",
     [
         "1 (top right): medium. Zetsu at the right of the frame, risen from the rock, facing left, his "
         "yellow eyes level. He says: \"HOW ARE YOU HOLDING UP?\" Below it he says: \"AND DO NOT SAY "
         "'WELL'.\"",
         "2 (top left, wider): close-up of Naruto facing right, eyes closing. He says: \"SO FAR, WELL.\" "
         "Below it he says: \"AS WELL AS YESTERDAY.\"",
         "3 (middle row, right): extreme close-up on Naruto's left eye. The eye opens; the iris is plain "
         "blue with an ordinary round pupil. No text.",
         "4 (middle row, centre, the focal panel; identical framing, one step tighter): the same eye "
         "strains, the lid pulled wider, a vein tightening at the temple, the iris still flat plain blue "
         "with no pattern whatsoever. No text.",
         "5 (middle row, left, identical framing): the same eye closes. No text.",
         "6 (bottom, full-width band): wide two-shot. Naruto seated at left facing right toward Zetsu at "
         "right; his expression is exactly as it was in panel 2. Naruto says, upper right: \"NOTHING IS "
         "TROUBLING ME MUCH.\" Zetsu says, lower left: \"I LEFT YOUR MEDICINE IN YOUR ROOM.\" Naruto says, "
         "lower right: \"I WILL NOT NEED IT MUCH LONGER.\"",
     ],
     lettering(7, f"{SPEECH}. The three eye panels in the middle row are completely wordless. No thought "
               f"balloons and no sound effects. {NOWORDS}"))

# ---------------- Page 13
page("p13", ["naruto_v6", "zetsu", "env_monument", "medicine_bottle"], 6,
     "Layout: three rows of two; the top-left panel is wider than the top-right.",
     f"{PLACE} The same morning. {LIGHT} The mood is wounded pride turned straight into logistics. "
     f"{NAR.capitalize()} sits on the left; {ZET} is risen from the stone on the right, facing him. "
     f"{ZET_LOCK} {NAR_LOCK} The first panel cuts away to a dark room elsewhere, where a small medicine "
     f"bottle (reference) stands untouched.",
     [
         "1 (top right, insert cut-away): close-up of a small dark glass bottle with a plain stopper "
         "standing alone on a windowsill in an unlit room, catching the only light in the frame; its label "
         "is blank or illegible scribble. Nobody in frame. No text.",
         "2 (top left, wider): close-up of Naruto facing right, jaw set, his plain blue eye hard. He says: "
         "\"IF THAT THING WERE STILL ALIVE, I WOULD MAKE IT SUFFER FOR ALL ETERNITY.\" Below it he says: "
         "\"A BOTTLE DECIDES WHEN I MAY OPEN MY EYES.\"",
         "3 (middle right): tight close-up on Naruto's mouth and jaw, facing right. He says: \"TO DEPEND ON "
         "MEDICINE. UNACCEPTABLE.\"",
         "4 (middle left): medium. Zetsu at the right of the frame facing left, yellow eyes steady, offering "
         "no comfort. He says: \"IT WAS NEVER MEANT TO CURE YOU.\"",
         "5 (bottom right): medium two-shot, Naruto at left facing right, Zetsu at right facing left. "
         "Naruto says, upper right: \"IS EVERYTHING PREPARED FOR THE EDO TENSEI?\" Zetsu says, lower left: "
         "\"NOT YET. THE CLONES WILL HAVE GATHERED IT ALL BEFORE TOMORROW.\"",
         "6 (bottom left): close-up of Naruto facing right; the smallest possible smile touches one corner "
         "of his mouth and nothing else in his face moves. He says: \"GOOD. EVERY PLAYER IS MOVING NOW.\" "
         "Below it he says: \"THE RESULT SHOULD BE EXCITING.\"",
     ],
     lettering(8, f"{SPEECH}. No thought balloons and no sound effects. {NOWORDS}"))

# ---------------- Page 14
page("p14", ["naruto_v6", "zetsu", "env_monument"], 5,
     "Layout: a full-width top band; a middle row of two; a bottom row of two, the left one the focal "
     "panel.",
     f"{PLACE} The same morning. {LIGHT} The mood is the strongest man in the village holding out his "
     f"hand for a drug, level and unembarrassed. {NAR.capitalize()} has stood up at the edge of the "
     f"monument, facing right toward {ZET}, who is sunk to the waist in the stone at the right. {ZET_LOCK} "
     f"{NAR_LOCK}",
     [
         "1 (top, full-width band): wide. Naruto stands at the monument edge facing right; Zetsu is half-sunk "
         "into the stone at the far right; Konoha falls away to the left. Zetsu says (balloon at upper left, "
         "tail reaching across to his mouth at the far right): \"IS THAT ALL, THEN?\"",
         "2 (middle right): medium. Naruto turns and holds out his bare open right hand, palm up, toward "
         "Zetsu at the right edge of the frame; his face is level and unembarrassed. He says: \"ONE MORE "
         "THING.\"",
         "3 (middle left): close-up. Zetsu at the left of the frame looks down and to the right at the "
         "offered palm, which enters the frame from the right edge. Naruto, off-panel to the right, says: "
         "\"OROCHIMARU'S SCROLLS. FIND ME SOMETHING STRONGER.\" (tail runs out of the right edge toward "
         "him)",
         "4 (bottom right): two-shot. Naruto at left facing right, hand still extended; Zetsu at right "
         "facing left. Zetsu says, upper right: \"STRONGER THAN WHAT YOU TAKE NOW?\" Naruto says, upper "
         "left: \"STRONG ENOUGH TO PUT ANYONE ELSE ON THE FLOOR.\" Zetsu says, lower right: \"AND IF THERE "
         "IS NOTHING IN THEM?\" Naruto says, lower left: \"THEN YOU WILL LOOK AGAIN.\"",
         "5 (bottom left, the focal panel): extreme close-up. The open, empty palm fills the frame, held "
         "out over the drop; far below and out of focus, Konoha is a soft grey-green blur. No face in frame. "
         "No text.",
     ],
     lettering(7, f"{SPEECH}; {OFFT}. Nothing covers the open palm in panel 5. No thought balloons and no "
               f"sound effects. {NOWORDS}"))

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(pages, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(len(pages))
