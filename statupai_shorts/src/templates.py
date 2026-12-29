# -*- coding: utf-8 -*-
"""Blueprint scene templates for the 67 StatUpAI shorts.

Each template: fn(**params) -> (image_prompt, motion_prompt).
Labels are short UPPERCASE English words (Z-Image renders them; keep them short).
"""

STYLE = ("Vertical 9:16 technical blueprint infographic drawn directly on dark navy blue grid paper that fills the "
         "entire picture from edge to edge, crisp thin white and cyan line drawings, clean bold sans-serif uppercase "
         "English labels, flat vector style, perfectly legible text. ")
TAIL = (" All drawings stay in the upper three quarters of the picture; the bottom quarter is plain empty dark "
        "grid paper. No other text.")
LOCK = ("Use the provided start image as the first frame. The camera is completely still and locked, there is no "
        "zoom, no pan and no scrolling. The whole blueprint layout, every box, every icon and every label stays "
        "exactly where it is, sharp and unchanged, the boxes and labels never light up or change color, no new text, "
        "no new lines, no new arrows and no new shapes appear. ")
SND_SOFT = " Sound: soft electronic hum and gentle digital ticks, no voice, no speech."
SND_CHIME = " Sound: soft steady digital clicks and a bright confirming chime at the end, no voice, no speech."

ICONS = {
    "DATA": "a database cylinder icon", "RAW DATA": "a database cylinder icon", "UPLOAD": "an upward arrow cloud-free tray icon",
    "CLEAN DATA": "a funnel icon", "PREPROCESS": "a funnel icon", "STATS": "a small bell curve icon",
    "CHART": "a small bar chart icon", "CHARTS": "a small bar chart icon", "AI MODEL": "an atom icon",
    "MODEL": "an atom icon", "HYBRID MODEL": "an atom icon", "REPORT": "a document icon with lines",
    "RESULTS": "a small rising line chart icon", "PREDICTION": "a small rising line chart icon",
    "QUANTUM": "a small quantum circuit icon of wires with gate squares", "CLASSICAL": "a small neural network icon of circles and lines",
    "CHECK": "a check mark icon", "INSIGHT": "a light bulb icon", "PAPER": "a document icon with a small chart",
    "SERVER": "a server rack icon", "SECURE": "a padlock icon", "LOCK": "a padlock icon", "USER": "a simple monitor icon",
    "QUBIT": "a small sphere icon with an arrow", "FEATURES": "a small grid of squares icon", "SEARCH": "a magnifying glass icon",
    "CLICK": "a mouse cursor arrow icon", "RUN": "a play triangle icon", "VISUALIZE": "a small pie chart icon",
    "TEST": "a small bell curve icon", "TUNE": "a slider control icon", "VALIDATE": "a shield with a check icon",
    "AUTOML": "a gear with an atom icon", "AGENT": "a small robot head icon", "GUIDE": "a chat bubble icon",
    "MISSING": "a dashed empty square icon", "OUTLIERS": "a scatter of dots with one red dot icon", "NOISE": "a jagged wave icon",
    "HEALTH": "a heart rate line icon", "TIME": "a stopwatch icon", "COST": "a coin stack icon", "EXPERT": "a graduation cap icon",
}


def icon(label):
    return ICONS.get(label, "a simple matching line icon")


def flow(title, labels, **_):
    n = len(labels)
    parts = ", ".join(f"\"{l}\" with {icon(l)}" for l in labels)
    img = (STYLE + f"At the top a title \"{title}\". Below it a vertical flowchart of {n} rounded boxes connected by "
           f"short downward arrows, each box with an icon and a short label: {parts}." + TAIL)
    mov = (LOCK + "Only small lights move: small bright cyan dots of light travel down the short arrows between the "
           "boxes from the top box to the bottom box, one after another in a steady flow, and stop at the last box. "
           "The small icons inside the boxes shimmer softly." + SND_CHIME)
    return img, mov


def hybrid(title, left="CLASSICAL ML", right="QUANTUM", bottom="HYBRID MODEL", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it, on the left a rounded box labeled \"{left}\" containing "
           f"a small neural network icon of circles and lines, on the right a rounded box labeled \"{right}\" containing "
           "a small quantum circuit icon of horizontal wires with gate squares. Two curved arrows connect the boxes in "
           f"a loop, one going right and one coming back left. From both boxes arrows go down into one box in the "
           f"center labeled \"{bottom}\"." + TAIL)
    mov = (LOCK + f"Only light moves: small glowing cyan dots of light travel along the arrows from the {left} box to "
           f"the {right} box and back again, then flow down the arrows into the {bottom} box." + SND_SOFT)
    return img, mov


def circuit_bars(title, chart="SCORE", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below the title, a quantum circuit diagram: four horizontal wires "
           "labeled \"q0\", \"q1\", \"q2\", \"q3\" on the left, with square gate boxes marked \"H\" on each wire and "
           f"vertical lines with dots connecting pairs of wires. Below the circuit, a bar chart with the label "
           f"\"{chart}\" above it, showing eight thin vertical bars of exactly equal medium height, all pale cyan, "
           "without any numbers." + TAIL)
    mov = (LOCK + "Only light moves: bright pulses of light move from left to right along the four quantum circuit "
           "wires and flash as they pass through each gate box, the wire labels q0, q1, q2, q3 never change. Then in "
           "the bar chart, seven of the eight bars smoothly shrink down to almost nothing while one bar grows tall and "
           "turns bright green, standing out clearly. Sound: soft digital pulses as the gates flash, a rising chime as "
           "the green bar grows, no voice, no speech.")
    return img, mov


def qsvm(title, top="INPUT DATA", bottom="QUANTUM SPACE", **_):
    img = (STYLE + f"At the top a large title \"{title}\". Below it two small square plot panels side by side in one row, drawn "
           "without any axis labels, without numbers and without tick marks. The left panel has the small heading "
           f"\"{top}\" and shows orange dots and cyan dots mixed together on a flat plane. Between the panels a thick "
           f"white arrow pointing right with no label. The right panel has the small heading \"{bottom}\" and shows a 3D box "
           "where all cyan dots float high and all orange dots sit low, separated by a flat glowing white plane." + TAIL)
    mov = (LOCK + f"Only light moves: light flows along the thick arrow from the {top} panel to the right panel, the "
           "dots in the right panel shimmer softly, and the separating white plane glows brightly. Sound: a smooth "
           "rising whoosh and a soft glassy tone, no voice, no speech.")
    return img, mov


def qnn_curve(title, left="CLASSICAL NN", right="QNN", curve="ERROR", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it, on the left a box labeled \"{left}\" with a layered "
           f"neural network diagram, on the right a box labeled \"{right}\" with a small quantum circuit diagram, two "
           "arrows form a loop between them with the label \"LOOP\". Below the boxes a simple line chart with only the "
           f"heading \"{curve}\" above it, two plain axis lines without any axis labels, without numbers and without "
           "tick marks, and a curve that starts high on the left, drops steeply and flattens low on the right." + TAIL)
    mov = (LOCK + f"Only light moves: glowing dots of light circulate around the loop between the {left} box and the "
           f"{right} box, and a bright green glowing point travels along the {curve} curve from the high left end down "
           "to the low right end, where the curve lights up green. Sound: soft rhythmic electronic pulses, a gentle "
           "confirming chime at the end, no voice, no speech.")
    return img, mov


def table(title, rows, top_icon="a stopwatch icon", **_):
    (a, b), (c, d) = rows
    img = (STYLE + f"At the top a title \"{title}\". Below it a large {top_icon}. Below that a simple table with thin "
           f"white grid lines, two columns and two rows: the first row reads \"{a}\" and \"{b}\" in white, the second "
           f"row reads \"{c}\" and \"{d}\" in bright green." + TAIL)
    mov = (LOCK + "The table and its words never change. Only the icon above the table moves gently: it shimmers with "
           "soft cyan light, and faint small particles of light drift slowly across the empty grid paper around the "
           "table." + SND_CHIME)
    return img, mov


def funnel(title, top="RAW DATA", item="small square data record icons", out="one single larger glowing data cube icon", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it the label \"{top}\" above three rows of many {item}. "
           f"Below them a large wide funnel drawn in thin white lines. Below the narrow end of the funnel {out} drawn in "
           "cyan, and to the right of it, not touching it, a bright green check mark." + TAIL)
    mov = (LOCK + "The single icon below the funnel keeps exactly its size and shape the whole time, it never grows "
           "and never changes. Only light moves: small bright cyan dots of light fall from the rows of small icons into "
           "the funnel and fade out at its narrow end, then the single icon below glows a little brighter in place and "
           "the green check mark gently pulses." + SND_CHIME)
    return img, mov


def heatmap(title, grid="VARIABLES", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below the title, a quantum circuit diagram: four horizontal wires "
           "labeled \"q0\", \"q1\", \"q2\", \"q3\" on the left, with square gate boxes marked \"H\" on each wire and "
           f"vertical lines with dots connecting pairs of wires. Below the circuit, the small heading \"{grid}\" above "
           "a table of three by two large empty cells with thin white grid lines, the cells filled with soft pale blue, "
           "no text and no numbers inside the cells." + TAIL)
    mov = (LOCK + "Only light moves: bright pulses of light move from left to right along the four quantum circuit "
           "wires and flash as they pass through each gate box, the wire labels never change. Then the cells of the "
           "table flicker one after another as if being searched, and finally one single cell turns bright glowing "
           "green and stays lit while the others dim. Sound: soft digital pulses, quick soft ticks, a rising chime "
           "when the green cell lights, no voice, no speech.")
    return img, mov


def clocks(title, left="WEEKS", right="3 MIN", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it two large stopwatch icons side by side. Under the left "
           f"stopwatch the label \"{left}\" in white. Under the right stopwatch the label \"{right}\" in bright green, "
           "and below it a bright green check mark." + TAIL)
    mov = (LOCK + "The labels never change. Only the stopwatch hands move: the hand of the left stopwatch turns very "
           "slowly, the hand of the right stopwatch turns quickly once and stops, and the green check mark gently "
           "pulses brighter." + SND_CHIME)
    return img, mov


def checklist(title, items, **_):
    rows = ", ".join(f"\"{l}\"" for l in items)
    img = (STYLE + f"At the top a title \"{title}\". Below it a vertical checklist of {len(items)} rows, each row "
           f"with a square checkbox on the left containing a bright green check mark and a short label on the right: "
           f"{rows}. A thin vertical line runs along the left of the checkboxes." + TAIL)
    mov = (LOCK + "Only light moves: a small bright cyan dot of light travels down the thin vertical line on the left "
           "from the first row to the last row, and each green check mark gently pulses brighter as the dot passes "
           "it." + SND_CHIME)
    return img, mov


def secure(title, inside="SERVER", boundary="INTERNAL NETWORK", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it a large rounded rectangle drawn with a dashed cyan line, "
           f"with the small label \"{boundary}\" on its top edge. Inside the rectangle a server rack icon labeled "
           f"\"{inside}\", a database cylinder icon and a large padlock icon, connected by thin lines. Outside the "
           "rectangle on the right a small cloud icon with a bold red X over it." + TAIL)
    mov = (LOCK + "Only light moves: small bright cyan dots of light travel along the thin lines between the icons "
           "inside the dashed rectangle and never leave it, and the padlock icon gives a soft gleam." + SND_SOFT)
    return img, mov


def hub(title, center="SERVER", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it a server rack icon in the center labeled \"{center}\", "
           "surrounded by six small computer monitor icons arranged in a circle, each connected to the server by a "
           "thin straight line." + TAIL)
    mov = (LOCK + "Only light moves: small bright cyan dots of light travel back and forth along the thin lines "
           "between the server and the six monitors, and the small screens of the monitors shimmer softly." + SND_SOFT)
    return img, mov


def pipelines(title, labels=("BGD", "AML", "SEM", "TSM", "NLP"), **_):
    rows = ", ".join(f"\"{l}\"" for l in labels)
    img = (STYLE + f"At the top a title \"{title}\". Below it {len(labels)} rounded boxes stacked vertically with "
           f"equal spacing, each with a different small icon on the left and a short label on the right: {rows}. A "
           "thin vertical line connects the left sides of all the boxes." + TAIL)
    mov = (LOCK + "Only light moves: a small bright cyan dot of light travels down the thin vertical line on the left "
           "from the top box to the bottom box, and the small icons inside the boxes shimmer softly one after another."
           + SND_CHIME)
    return img, mov


def ui_click(title, button="RUN", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it a simple software window wireframe: on the left an "
           f"upload tray icon with a small data file icon, in the middle a large rounded button labeled \"{button}\" "
           "with a mouse cursor arrow resting on it, and on the right a small panel with a bar chart of four short "
           "bars." + TAIL)
    mov = (LOCK + "Only light moves: a soft ripple circle of light expands from the tip of the mouse cursor, small dots "
           "of light flow from the data file to the chart panel, and the bars in the small chart smoothly grow "
           "taller." + SND_CHIME)
    return img, mov


def dashboard(title, tiles=("CHART", "STATS", "MODEL", "REPORT"), **_):
    t = tiles
    img = (STYLE + f"At the top a title \"{title}\". Below it a dashboard of four square tiles in a two by two grid, "
           f"each tile with a small heading and a simple drawing: \"{t[0]}\" with a bar chart, \"{t[1]}\" with a bell "
           f"curve, \"{t[2]}\" with an atom icon, \"{t[3]}\" with a document icon with lines." + TAIL)
    mov = (LOCK + "Only light moves: the small drawings inside the four tiles shimmer softly one after another, and a "
           "thin line of light slowly sweeps across the bar chart." + SND_SOFT)
    return img, mov


def encode(title, left="DATA", right="QUBITS", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it on the left a small table of empty rows with no text "
           f"labeled \"{left}\" above it, a thick arrow pointing right, and on the right three small spheres stacked "
           f"vertically, each with an arrow inside, labeled \"{right}\" above them." + TAIL)
    mov = (LOCK + "Only light moves: small bright cyan dots of light flow from the table along the thick arrow into "
           "the spheres, and the arrows inside the three spheres glow softly one after another." + SND_SOFT)
    return img, mov


def entangle(title, a="q0", b="q1", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it two large spheres side by side drawn in thin lines, each "
           f"with an arrow inside, labeled \"{a}\" and \"{b}\" under them, joined by a glowing wavy line between "
           "them." + TAIL)
    mov = (LOCK + "Only light moves: ripples of light travel back and forth along the wavy line between the two "
           "spheres, and the arrows inside both spheres glow together in the same rhythm." + SND_SOFT)
    return img, mov


def layers(title, labels, **_):
    rows = ", ".join(f"\"{l}\"" for l in labels)
    img = (STYLE + f"At the top a title \"{title}\". Below it {len(labels)} flat isometric layer plates stacked "
           f"vertically with gaps between them, each plate with a short label on its right side, from top to bottom: "
           f"{rows}. A thin vertical arrow passes up through the centers of all plates." + TAIL)
    mov = (LOCK + "Only light moves: small bright cyan dots of light rise up along the thin vertical arrow through the "
           "plates from the bottom plate to the top plate, and each plate's outline softly shimmers as the dots pass."
           + SND_SOFT)
    return img, mov


def report(title, label="AUTO REPORT", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it a large document page icon drawn in thin lines with "
           "a small bar chart and several plain horizontal text lines without any letters, and next to the page a "
           f"small pen icon. Under the page the label \"{label}\"." + TAIL)
    mov = (LOCK + "Only light moves: a thin line of light slowly sweeps down the document page from top to bottom, and "
           "the small bar chart on the page shimmers softly." + SND_CHIME)
    return img, mov


def gauge(title, label="SCORE", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it a large semicircle gauge drawn in thin lines, its arc "
           "divided into a grey left part and a bright green right part, with a needle from the center pointing to "
           f"the middle of the arc. Under the gauge the label \"{label}\"." + TAIL)
    mov = (LOCK + "The label never changes. Only the needle moves: it slowly turns from the middle of the arc into the "
           "bright green part on the right and stops there, and the green part of the arc glows softly." + SND_CHIME)
    return img, mov


def scatter_clean(title, left="BEFORE", right="AFTER", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it two square plot panels side by side drawn without axis "
           f"labels, numbers or tick marks. The left panel with the heading \"{left}\" shows a messy scatter of cyan "
           "dots with several red dots far away from the rest. The right panel with the heading "
           f"\"{right}\" shows a neat tight band of cyan dots and no red dots. A thick arrow points from the left panel "
           "to the right panel." + TAIL)
    mov = (LOCK + "Only light moves: the red dots in the left panel softly blink, small dots of light travel along the "
           "thick arrow to the right panel, and the neat band of cyan dots in the right panel glows gently."
           + SND_SOFT)
    return img, mov


def bloch(title, **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it one large sphere drawn in thin lines with an equator "
           "ellipse, the label \"0\" at the top pole and the label \"1\" at the bottom pole, and a glowing arrow from the "
           "center pointing diagonally up to the right." + TAIL)
    mov = (LOCK + "The labels 0 and 1 never change. Only the glowing arrow inside the sphere moves: it slowly sweeps "
           "around between the top and the bottom, and soft light shimmers along the equator ellipse." + SND_SOFT)
    return img, mov


def network(title, out="PATTERN", **_):
    img = (STYLE + f"At the top a title \"{title}\". Below it a large network of many small circles connected by thin "
           f"lines, and among them three circles drawn bright green and linked by a thicker green line, with the label "
           f"\"{out}\" next to the green circles." + TAIL)
    mov = (LOCK + "Only light moves: small dots of light travel along the thin lines of the network, and the three "
           "green circles and their green link pulse softly brighter." + SND_SOFT)
    return img, mov


LOCK_M = ("Use the provided start image as the first frame. The camera is completely still and locked, there is no "
          "zoom, no pan and no scrolling. The whole line drawing and the title stay exactly where they are, sharp and "
          "unchanged, no new text, no new lines and no new shapes appear. ")
SND_CALM = " Sound: soft airy ambience with a gentle low resonant tone, no voice, no speech."


def motif(title, drawing, motion, **_):
    img = (STYLE + f"At the top a large title \"{title}\". Below it one large, detailed, elegant line drawing of "
           f"{drawing}, drawn in thin white and cyan lines like an engraving on a blueprint, without any labels, "
           "letters or numbers inside the drawing." + TAIL)
    mov = LOCK_M + "Only light moves: " + motion + SND_CALM
    return img, mov


ETCH_STYLE = ("Vertical 9:16 antique copperplate engraving illustration printed on aged warm sepia parchment paper that "
              "fills the entire picture from edge to edge, fine dark brown ink lines with delicate cross-hatching, "
              "classical old book illustration style, elegant and detailed. ")
ETCH_TAIL = (" The illustration stays in the upper three quarters of the picture; the bottom quarter is plain empty "
             "parchment. Absolutely no text, no letters, no numbers, no captions and no signature anywhere.")
BP_STYLE = ("Vertical 9:16 technical blueprint illustration drawn directly on dark navy blue grid paper that fills the "
            "entire picture from edge to edge, crisp thin white and cyan glowing line drawings, flat vector style, "
            "clean and elegant. ")
BP_TAIL = (" All drawings stay in the upper three quarters of the picture; the bottom quarter is plain empty dark grid "
           "paper. Absolutely no text, no letters, no numbers and no labels anywhere.")
LOCK_ART = ("Use the provided start image as the first frame. The camera is completely still and locked, there is no "
            "zoom, no pan and no scrolling. The whole illustration stays exactly where it is, sharp and unchanged; no "
            "text, no letters, no new lines and no new shapes appear. ")
SND_ETCH = " Sound: soft warm room ambience with a quiet low string drone, no voice, no speech."


def etch(title, drawing, motion, **_):
    """humanities scene 1-2: antique engraving on parchment, no text at all"""
    img = ETCH_STYLE + f"An illustration of {drawing}." + ETCH_TAIL
    mov = LOCK_ART + "Only light and tiny details move: " + motion + SND_ETCH
    return img, mov


def bp(title, drawing, motion, **_):
    """humanities scene 3-5: navy blueprint drawing, no text at all"""
    img = BP_STYLE + f"One large drawing of {drawing}." + BP_TAIL
    mov = LOCK_ART + "Only light moves: " + motion + SND_CALM
    return img, mov


T = {f.__name__: f for f in [flow, hybrid, circuit_bars, qsvm, qnn_curve, table, funnel, heatmap, clocks, checklist,
                             secure, hub, pipelines, ui_click, dashboard, encode, entangle, layers, report, gauge,
                             scatter_clean, bloch, network, motif, etch, bp]}

ENDINGS = [
    "Vertical 9:16 dark navy blue grid paper background, clean and calm. At the very bottom of the image a small, "
    "faint, glowing cyan line drawing of {motif}, softly lit, without any labels. The whole upper two thirds of the "
    "image is completely empty dark navy grid paper. No text, no letters, no numbers, no logo."
]
END_MOTIFS = ["a qubit sphere joined to a small network of connected nodes",
              "a small quantum circuit of three wires with gate squares",
              "a small rising bar chart joined to a network of nodes"]
END_VIDEO = ("Use the provided start image as the first frame. The scene stays calm and empty, no text appears. The "
             "small glowing drawing at the bottom keeps its shape and pulses softly with cyan light, faint particles of "
             "light drift slowly upward, and the camera pulls back very slowly. Sound: a calm deep resonant tone, no "
             "voice, no speech.")

MUSIC = [
    "ambient electronic, microscopic quantum world, high-tech and confident, crystalline glassy arpeggios, shimmering synth pads, soft pulsing electronic beat, deep sub bass, building with precision, clean futuristic technology commercial, instrumental",
    "uplifting corporate electronic, bright plucked synths, steady four on the floor soft kick, warm pads, optimistic and smart, modern tech startup commercial, instrumental",
    "minimal techno ambient, ticking hi-hats, deep pulsing bass, glassy bell melody, focused and precise, data science explainer, instrumental",
    "cinematic electronic, slow rising strings with synth arpeggio, quantum mystery turning into confidence, polished technology trailer, instrumental",
    "lo-fi electronic, soft warm keys, gentle beat, clean and friendly, easy and simple product explainer, instrumental",
    "futuristic synthwave light, shimmering arpeggios, punchy soft drums, energetic and clever, AI automation commercial, instrumental",
    "calm piano and soft electronic pads, hopeful and trustworthy, research and medicine, gentle pulse, instrumental",
    "playful electronic, plucked marimba-like synth, bouncy light beat, curious and clever, science short, instrumental",
    "contemplative neoclassical, solo piano with warm strings and a soft subtle electronic texture, philosophical and wondering, slowly building into quiet confidence, instrumental",
    "timeless ambient, soft harp and gentle cello with shimmering synth pads, thoughtful, history meets future technology, instrumental",
]
# Shot lengths in frames at 24 fps: scenes 1-5, then the Elixir card. LTX needs 8n+1 frames per shot.
FRAMES_25 = [113, 97, 97, 97, 121, 73]     # until 12-08: 598 frames = 24.9 s, Elixir card 3 s
FRAMES_30 = [145, 129, 129, 129, 161, 25]  # from 12-08: 718 frames = 29.9 s, scenes x1.32 (same shares), Elixir card 1 s
FRAMES = FRAMES_30                          # new shorts


def frames_for(total):
    """Shot layout of a story or finished video from its frame count, so the old 25 s shorts keep their own timing."""
    for fr in (FRAMES_30, FRAMES_25):
        if abs(sum(fr) - total) <= 2:
            return fr
    raise ValueError(f"no shot layout has {total} frames")


def frames_of(path):
    import imageio_ffmpeg
    return frames_for(imageio_ffmpeg.count_frames_and_secs(path)[0])
