players = {
    "Victor Wembanyama": "SAS",
    "Luka Doncic": "LAL",
    "Shai Gilgeous-Alexander": "OKC",
    "Nikola Jokic": "DEN",
    "Giannis Antetokounmpo": "MIA",
    "Jayson Tatum": "BOS",
    "Jalen Brunson": "NYK",
    "Cade Cunningham": "DET",
    "Anthony Edwards": "MIN",
    "Stephen Curry": "GSW",
    "Tyrese Maxey": "PHI",
    "Karl-Anthony Towns": "NYK",
    "Donovan Mitchell": "CLE",
    "Scottie Barnes": "TOR",
    "Jamal Murray": "DEN",
    "Kawhi Leonard": "TOR",
    "Cooper Flagg": "DAL",
    "Deni Avdija": "POR",
    "Kevin Durant": "HOU",
    "Jaylen Brown": "PHI",
    "Devin Booker": "PHX",
    "Alperen Sengun": "HOU",
    "Tyrese Haliburton": "IND",
    "Franz Wagner": "ORL",
    "Pascal Siakam": "IND",
    "Jalen Johnson": "ATL",
    "Bam Adebayo": "MIA",
    "LaMelo Ball": "MIN",
    "OG Anunoby": "NYK",
    "LeBron James": "PHI",
    "Evan Mobley": "CLE",
    "Paolo Banchero": "ORL",
    "Anthony Davis": "WAS",
    "Dylan Harper": "SAS",
    "Stephon Castle": "SAS",
    "Austin Reaves": "LAL",
    "Kyrie Irving": "DAL",
    "Chet Holmgren": "OKC",
    "Amen Thompson": "HOU",
    "Paul George": "BOS",
    "Jaden McDaniels": "MIN",
    "Lauri Markkanen": "UTA",
    "Derrick White": "BOS",
    "Rudy Gobert": "MIN",
    "Jalen Duren": "DET",
    "Darius Garland": "LAC",
    "Ty Jerome": "MEM",
    "Ausar Thompson": "DET",
    "Yaxel Lendeborg": "GSW",
    "Zion Williamson": "NOP",
    "Desmond Bane": "ORL",
    "De'Aaron Fox": "SAS",
    "Nickeil Alexander-Walker": "ATL",
    "James Harden": "CLE",
    "Michael Porter Jr.": "BKN",
    "Joel Embiid": "PHI",
    "Damian Lillard": "POR",
    "Jaren Jackson Jr.": "UTA",
    "Walker Kessler": "LAL",
    "Donovan Clingan": "POR",
    "Brandon Miller": "CHA",
    "Keyonte George": "UTA",
    "Trey Murphy III": "NOP",
    "Ayo Dosunmu": "MIN",
    "Alex Caruso": "OKC",
    "Ivica Zubac": "IND",
    "Toumani Camara": "POR",
    "Ajay Mitchell": "OKC",
    "Fred VanVleet": "HOU",
    "Aaron Gordon": "DEN",
    "Jrue Holiday": "POR",
    "Trae Young": "WAS",
    "Jarrett Allen": "CLE",
    "Isaiah Hartenstein": "OKC",
    "Andrew Nembhard": "IND",
    "VJ Edgecombe": "PHI",
    "Payton Pritchard": "BOS",
    "Julius Randle": "BKN",
    "Domantas Sabonis": "SAC",
    "Cameron Boozer": "MEM",
    "Tyler Herro": "MIL",
    "Dyson Daniels": "ATL",
    "Dillon Brooks": "PHX",
    "Darius Acuff Jr.": "SAC",
    "Norman Powell": "CHI",
    "Jabari Smith Jr.": "HOU",
    "RJ Barrett": "TOR",
    "Davion Mitchell": "MIA",
    "Collin Murray-Boyles": "TOR",
    "Naz Reid": "CHA",
    "Duncan Robinson": "DET",
    "Josh Hart": "NYK",
    "Cedric Coward": "MEM",
    "Darryn Peterson": "UTA",
    "Devin Vassell": "SAS",
    "Brandin Podziemski": "GSW",
    "Ja Morant": "POR",
    "Mikal Bridges": "NYK",
    "Daniss Jenkins": "DET",
    "Kyshawn George": "WAS"
}

likelihoods = {
    "probable",
    "unlikely",
    "out",
    "unavailable",
    "doubtful",
    "questionable"

}

injuries = {
    "stanky leg",
    "sperm cramps"
    "pregnant",
    "deserted his post",
    "eloped with junior coach",
    "Manchurian Candidate style situation",
    "IBS",
    "haunted",
    "hero's journey",
    "Turkish prison",
    "being hunted for sport",
    "rib removal operation",
    "one arm stuck in vending machine",
    "dark night of the soul",
    "Spanish flu",
    "dysentery",
    "consumption",
    "gulper's jaw",
    "black lodge",
    "covering co-worker's shift",
    "Lenny Kravitz pants style situation",
    "Laugh Factory style situation",
    "is one hit",
    "got chunked",
    "cut off nose to spite face",
    "eggs in one basket",
    "let the bed bugs bite",
    "bildungsroman"
}

sources = {
    "ESPN",
    "Charania",
    "Team sources",
    "Coaching staff",
    "Injury update",
    "News"
}

struct = {

    "{player} ({injury}) {likelihood} for {day}'s game.",
    "{player} ({injury}) {likelihood} for {day}.",
    "{source}: {player} ({injury}) {likelihood} for {day}'s game.",
    "{source}: {player} ({injury}) {likelihood} for tonight's game.",
    "{source}: {player} ({team}) is {likelihood} for tonight's game ({injury})."
}

fetch_dialogue = [
    "I gaze into the swirling portents, and I see the following omen:", 
    "From the mists of my orb, a vision emerges:", 
    "I look into the tea leaves, and the tea looks back:", 
    "The entrails of some poor soul indicate this past calamity:",
    "My dowsing rod entreats this drop of knowledge to the surface:",
    "I took a look into the LegionHoops pond:"]

MATCH_REPORTS = [
#     "{title}It was a great night for {best_team}, with {best[1].name} putting up an evening-high {best[1].points:.0f} fantasy points. Meanwhile, the commissioner for {worst_team} must have their head in their hands after that performance from {worst[1].name} last night... only {worst[1].points:.0f} fantasy points. The shame of it all!",

#     "{title}{best[1].name} went off for {best[1].points:.0f} fantasy points and {best_team} are looking goated. Over at {worst_team}, {worst[1].name} managed just {worst[1].points:.0f}. He will be killed at dawn.",

#     "{title}The front office that drafted {best[1].name} is popping off after {best[1].points:.0f} fantasy points for {best_team}. Meanwhile over at {worst_team} HQ they are preparing a Jonestown style scenario, whose {worst[1].name} contributed a staggering {worst[1].points:.0f} points.",

#     "{title}Last night's best player: {best[1].name} ({best[1].points:.0f} fpts), putting {best_team} on his back. Last night's worst player: {worst[1].name} ({worst[1].points:.0f} fpts), who made {worst_team} worse just by showing up.",

#     "{title}The scouting report is in: {best_team} struck gold with {best[1].name} at {best[1].points:.0f} fantasy points. {worst_team} struck complete doodoo dogshit with {worst[1].name} at {worst[1].points:.0f}."
# ]
    "{title}**Highest scoring player** (fpts): {best[1].name} ({best_team}) with **{best[1].points:.0f}** fpts.\n**Lowest scoring uninjured player** (fpts): {worst[1].name} ({worst_team}) with **{worst[1].points:.0f}** fpts"
]

