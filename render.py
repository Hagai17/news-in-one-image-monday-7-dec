#!/usr/bin/env python3
"""Render the Monday 7 December 2026 front page to entry.png (1024x1024).

Honesty rule built into the page: this early edition was compiled at
18:50 UTC on Sunday 6 December 2026, before Monday UTC news existed.
Every Sunday story is therefore labelled BACKGROUND with its true
source and date; the one Monday-dated item (New Zealand writ day)
is labelled MONDAY 7 DEC. No headline, number or quote is invented.

Story ledger (source, date, cross-check):
- Lead, Gaza: AP, 6 Dec 2026. Pre-dawn strike on a Gaza City apartment
  killed Hamas military chief Nafiz Sobaih and three other commanders
  (Israel and Hamas both said so); Shifa Hospital officials put the
  toll at six killed, eight wounded. Sobaih was the third Hamas
  military leader killed since Yahya Sinwar in October 2024.
- Nigeria: AP, 6 Dec 2026, citing Amnesty International Nigeria:
  at least 72 killed Thu-Sat in Plateau State; a local group said 80.
  Both figures are shown, attributed, so they do not contradict.
- Hormuz: IRGC claim reported 6 Dec 2026 (AFP/AP): five tankers hit
  by explosions; AP could not independently verify; UKMTO reported
  three vessels struck. Labelled REPORTED, not confirmed.
- Pakistan: AP, 6 Dec 2026. Barrick suspended Reko Diq operations
  after militants killed eight hostages (five Pakistanis, two South
  Africans, one Australian); all seven attackers and one soldier
  died; more than 1,300 employees were rescued.
- Gambia: IEC national results published 6 Dec 2026 (all 53
  constituencies): Adama Barrow about 39.3%, Ousainou Darboe 34.5%.
  Vote totals differed slightly between trackers, so only the
  percentages (consistent across sources) are printed.
- Israel: AP, 6 Dec 2026. Gadi Eisenkot had until midnight Sunday
  to form a government; his bloc held 47 seats, short of the 61-seat
  majority. Outcome was still pending at compile time: DEVELOPING.
- Schumer: AP/NPR, 6 Dec 2026. Chuck Schumer, 76, will not seek
  re-election in 2028; his fifth Senate term runs to 3 Jan 2029.
- MH370: Reuters, 6 Dec 2026. Families said the seabed search for
  the plane missing for over 12 years was resuming on Sunday.
- Ecuador: Al Jazeera, 6 Dec 2026. Floods and landslides: at least
  one dead, three missing (emergency services, Saturday); WMO calls
  this El Nino the strongest since records began in 1950.
- Formula 1: Formula1.com, 6 Dec 2026. Verstappen passed Piastri on
  the penultimate lap to win in Abu Dhabi by 1.672s, his fifth win
  of the season; Antonelli third.
- Ukraine: regional official Ivan Fedorov via Euronews/Moscow Times,
  6 Dec 2026: five killed and 40 injured in Zaporizhzhia region
  over 24 hours. Attributed to Fedorov, not stated as verified.
- New Zealand (MONDAY 7 DEC): Newstalk ZB morning edition, 7 Dec
  2026, and Reuters, 6 Dec: the election writ is returned Monday
  7 December; caretaker PM Christopher Luxon becomes acting finance
  minister from 9 December while coalition talks continue.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 233)
INK = (24, 26, 34)
NAVY = (27, 42, 74)
RED = (168, 32, 38)
GOLD = (176, 128, 42)
GREY = (92, 96, 104)
CARD = (255, 253, 247)
RULE = (196, 188, 168)

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu",
             "/usr/share/fonts/truetype/liberation"]


def font(name, size):
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.isfile(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, width, fill=INK, leading=1.18,
               max_lines=None):
    x, y = xy
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    step = int(fnt.size * leading)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def chip(draw, x, y, label, bg):
    fnt = font(SANS_B, 12)
    w = int(draw.textlength(label, font=fnt)) + 14
    draw.rounded_rectangle([x, y, x + w, y + 19], 4, fill=bg)
    draw.text((x + 7, y + 3), label, font=fnt, fill=(255, 255, 255))
    return x + w


# ---- small flat scene illustrations (drawn, not photographs) ----

def scene_lead(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(38, 44, 66))
    d.rectangle([x0, y1 - 46, x1, y1], fill=(58, 52, 48))
    # apartment blocks, one broken
    for i, (bx, bh, col) in enumerate([
            (x0 + 18, 120, (96, 100, 116)), (x0 + 92, 158, (120, 116, 108)),
            (x0 + 176, 92, (84, 88, 104)), (x0 + 248, 140, (106, 102, 96))]):
        d.rectangle([bx, y1 - 46 - bh, bx + 62, y1 - 46], fill=col)
        for r in range(max(1, bh // 32)):
            for c in range(3):
                if (i * 7 + r * 3 + c) % 4:
                    d.rectangle([bx + 8 + c * 18, y1 - 46 - bh + 12 + r * 30,
                                 bx + 18 + c * 18, y1 - 46 - bh + 26 + r * 30],
                                fill=(232, 204, 140))
    # rubble + dust at the broken block
    d.polygon([(x0 + 160, y1 - 46), (x0 + 205, y1 - 96), (x0 + 252, y1 - 46)],
              fill=(140, 132, 118))
    for cx, cy, r in [(x0 + 205, y0 + 52, 30), (x0 + 240, y0 + 38, 22),
                      (x0 + 172, y0 + 40, 20)]:
        d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2],
                  fill=(150, 148, 146))
    d.ellipse([x1 - 52, y0 + 14, x1 - 22, y0 + 44], fill=(238, 226, 190))


def icon(d, kind, x, y, s=46):
    """Tiny scene, top-right of each card. s = box size."""
    cx, cy = x + s // 2, y + s // 2
    if kind == "village":
        d.rectangle([x, y + s - 12, x + s, y + s], fill=(120, 140, 90))
        for hx in (x + 4, x + 20, x + 34):
            d.rectangle([hx, y + s - 24, hx + 12, y + s - 12],
                        fill=(150, 110, 80))
            d.polygon([(hx - 2, y + s - 24), (hx + 6, y + s - 33),
                       (hx + 14, y + s - 24)], fill=(110, 60, 44))
        d.ellipse([x + 30, y + 2, x + 44, y + 16], fill=(240, 200, 90))
    elif kind == "tanker":
        d.rectangle([x, y + s - 14, x + s, y + s], fill=(52, 96, 140))
        d.polygon([(x + 4, y + s - 14), (x + 42, y + s - 14),
                   (x + 36, y + s - 24), (x + 10, y + s - 24)],
                  fill=(60, 60, 68))
        d.rectangle([x + 12, y + s - 32, x + 30, y + s - 24],
                    fill=(170, 60, 50))
        for fx in (x + 16, x + 26):
            d.polygon([(fx, y + s - 32), (fx + 4, y + 4), (fx + 8, y + s - 32)],
                      fill=(232, 120, 40))
    elif kind == "mine":
        d.polygon([(x, y + s), (cx, y + 6), (x + s, y + s)],
                  fill=(150, 116, 82))
        d.polygon([(cx - 8, y + s), (cx, y + s - 20), (cx + 8, y + s)],
                  fill=(40, 34, 30))
        d.ellipse([x + 30, y + 2, x + 44, y + 16], fill=(240, 200, 90))
    elif kind == "ballot":
        d.rectangle([x + 8, y + 16, x + s - 8, y + s - 4],
                    fill=(90, 110, 150))
        d.rectangle([x + 8, y + 16, x + s - 8, y + 24], fill=NAVY)
        d.ellipse([cx - 7, y + 2, cx + 7, y + 16], fill=(210, 210, 214),
                  outline=GREY)
        d.text((cx - 4, y + 28), "%", font=font(SANS_B, 15),
               fill=(255, 255, 255))
    elif kind == "seats":
        for r in range(3):
            for c in range(7):
                col = RED if r * 7 + c < 8 else (170, 172, 178)
                d.ellipse([x + 3 + c * 6, y + 12 + r * 11,
                           x + 8 + c * 6, y + 17 + r * 11], fill=col)
        d.line([x + 2, y + s - 4, x + s - 2, y + s - 4], fill=NAVY, width=2)
    elif kind == "capitol":
        d.polygon([(x + 4, y + 20), (cx, y + 4), (x + s - 4, y + 20)],
                  fill=NAVY)
        for c in range(5):
            d.rectangle([x + 7 + c * 8, y + 22, x + 11 + c * 8, y + s - 8],
                        fill=(150, 156, 170))
        d.rectangle([x + 3, y + s - 8, x + s - 3, y + s - 3], fill=NAVY)
    elif kind == "plane":
        d.rectangle([x, y + s - 16, x + s, y + s], fill=(52, 96, 140))
        d.polygon([(x + 4, y + 22), (x + 38, y + 12), (x + 42, y + 16),
                   (x + 12, y + 26)], fill=(200, 204, 212))
        d.polygon([(x + 20, y + 18), (x + 28, y + 6), (x + 32, y + 18)],
                  fill=(160, 166, 178))
        for r in (8, 15):
            d.arc([cx - r, y + s - 16 - r // 2, cx + r, y + s - 16 + r // 2],
                  0, 180, fill=(240, 220, 150), width=2)
    elif kind == "rain":
        d.ellipse([x + 6, y + 2, x + 34, y + 20], fill=(130, 140, 156))
        d.ellipse([x + 20, y + 0, x + s - 2, y + 20], fill=(110, 122, 142))
        for rx in range(x + 8, x + s - 4, 9):
            d.line([rx, y + 24, rx - 4, y + 36], fill=(52, 96, 160), width=2)
        d.rectangle([x, y + s - 8, x + s, y + s], fill=(70, 120, 170))
    elif kind == "f1":
        d.rectangle([x, y + s - 10, x + s, y + s - 4], fill=(70, 70, 76))
        d.polygon([(x + 2, y + s - 16), (x + 18, y + s - 24),
                   (x + 34, y + s - 24), (x + 44, y + s - 16)],
                  fill=RED)
        d.rectangle([x + 36, y + s - 32, x + 44, y + s - 24], fill=INK)
        for wx in (x + 10, x + 34):
            d.ellipse([wx - 6, y + s - 18, wx + 6, y + s - 6], fill=INK)
            d.ellipse([wx - 2, y + s - 14, wx + 2, y + s - 10],
                      fill=(200, 200, 204))
    elif kind == "nz":
        d.polygon([(x + 26, y + 2), (x + 40, y + 18), (x + 30, y + 22),
                   (x + 20, y + 10)], fill=(86, 140, 96))
        d.polygon([(x + 8, y + 24), (x + 24, y + 34), (x + 14, y + s - 2),
                   (x + 4, y + 34)], fill=(66, 120, 84))
        d.rectangle([x, y + s - 6, x + s, y + s], fill=(120, 170, 205))
    elif kind == "tower":
        d.rectangle([x + 12, y + 4, x + 34, y + s - 4], fill=(120, 124, 136))
        for r in range(5):
            for c in range(2):
                if (r + c) % 2:
                    d.rectangle([x + 16 + c * 10, y + 9 + r * 8,
                                 x + 22 + c * 10, y + 14 + r * 8],
                                fill=(232, 204, 140))
        d.polygon([(x + 30, y + 14), (x + 44, y + 8), (x + 38, y + 20)],
                  fill=(90, 94, 104))


CARDS = [
    ("AFRICA - CONFIRMED", "At least 72 killed in Plateau attacks",
     "Gunmen hit Plateau State villages Thu-Sat; a local group "
     "put the toll at 80. No group claimed the attacks.",
     "AP / AMNESTY - SUN 6 DEC - BACKGROUND", "village"),
    ("GULF - REPORTED", "Iran says 5 tankers exploded in Hormuz",
     "The IRGC said five tankers caught fire. AP could not verify "
     "it; UKMTO reported three vessels struck.",
     "IRGC VIA AFP/AP - SUN 6 DEC - BACKGROUND", "tanker"),
    ("ASIA - CONFIRMED", "8 hostages killed at Pakistan mine",
     "Barrick suspended Reko Diq after militants killed eight "
     "hostages; over 1,300 staff were rescued.",
     "AP - SUN 6 DEC - BACKGROUND", "mine"),
    ("AFRICA - ELECTION", "Barrow wins third term in The Gambia",
     "Full count, 53 constituencies: Barrow about 39.3%, Darboe "
     "34.5% - plurality win, no runoff.",
     "IEC RESULTS - SUN 6 DEC - BACKGROUND", "ballot"),
    ("MIDDLE EAST - DEVELOPING", "Eisenkot races midnight deadline",
     "Until midnight Sunday to form a government, with 47 seats "
     "against the 61 needed for a majority.",
     "AP - SUN 6 DEC - BACKGROUND", "seats"),
    ("AMERICAS - CONFIRMED", "Schumer to retire from Senate in 2028",
     "The 76-year-old Democratic leader will not seek re-election; "
     "his fifth term ends 3 January 2029.",
     "AP / NPR - SUN 6 DEC - BACKGROUND", "capitol"),
    ("ASIA-PACIFIC - REPORTED", "MH370 seabed search resumes",
     "Families said the search for the plane missing over 12 "
     "years resumed on Sunday.",
     "REUTERS - SUN 6 DEC - BACKGROUND", "plane"),
    ("CLIMATE - CONFIRMED", "Ecuador floods as El Nino peaks",
     "At least one dead, three missing in floods and landslides; "
     "WMO: strongest El Nino since 1950.",
     "AL JAZEERA / WMO - SUN 6 DEC - BACKGROUND", "rain"),
    ("SPORT - CONFIRMED", "Verstappen snatches Abu Dhabi win",
     "Penultimate-lap pass on Piastri sealed the finale by 1.672s "
     "- his fifth win of 2026.",
     "FORMULA1.COM - SUN 6 DEC - BACKGROUND", "f1"),
    ("EUROPE - REPORTED", "Zaporizhzhia strikes: 5 dead, 40 hurt",
     "Official Ivan Fedorov reported five killed, 40 injured in "
     "Zaporizhzhia region in 24 hours.",
     "EURONEWS - SUN 6 DEC - BACKGROUND", "tower"),
    ("PACIFIC - MONDAY", "NZ writ day: Luxon takes finance",
     "Writ returned Monday 7 December; caretaker PM Luxon is "
     "acting finance minister from 9 December.",
     "MONDAY 7 DEC - NEWSTALK ZB / REUTERS", "nz"),
]


def render(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28

    # masthead
    d.text((M, 14), "THE MONDAY RECORD", font=font(SERIF_B, 54), fill=INK)
    d.text((W - M, 22), "WORLD\nFRONT PAGE", font=font(SANS_B, 17),
           fill=RED, anchor="ra", align="right")
    d.line([M, 82, W - M, 82], fill=INK, width=4)
    d.line([M, 89, W - M, 89], fill=INK, width=1)
    d.text((M, 96), "Monday 7 December 2026  -  early edition, compiled "
           "18:50 UTC Sun 6 Dec, before Monday UTC news existed",
           font=font(SANS_B, 15), fill=NAVY)
    d.text((M, 117), "Honest dating: Sunday stories are labelled "
           "BACKGROUND with source + date; Monday items say MONDAY 7 DEC.",
           font=font(SANS, 14), fill=GREY)

    # lead
    ly = 142
    d.rectangle([M, ly, W - M, ly + 244], fill=CARD, outline=RULE, width=2)
    d.rectangle([M, ly, M + 8, ly + 244], fill=RED)
    x = chip(d, M + 20, ly + 14, "LEAD - MIDDLE EAST", RED)
    chip(d, x + 8, ly + 14, "BACKGROUND - SUN 6 DEC", NAVY)
    text_block(d, (M + 20, ly + 42),
               "Israeli strike kills Hamas military chief in Gaza City",
               font(SERIF_B, 33), 548, leading=1.12)
    text_block(d, (M + 20, ly + 122),
               "A pre-dawn airstrike on a Gaza City apartment killed "
               "Nafiz Sobaih, head of Hamas's military wing, and three "
               "other commanders, Israel and Hamas both said. Shifa "
               "Hospital officials put the toll at six killed and eight "
               "wounded. He was the third Hamas military leader killed "
               "since Yahya Sinwar in October 2024.",
               font(SANS, 16), 548, leading=1.22)
    d.text((M + 20, ly + 220), "CONFIRMED - AP, SUN 6 DEC 2026",
           font=font(SANS_B, 13), fill=RED)
    scene_lead(d, (M + 592, ly + 14, W - M - 14, ly + 230))
    d.text((M + 592, ly + 220 - 2), "", font=font(SANS, 11), fill=GREY)

    # grid of cards: 3 cols x 4 rows (11 stories + date-check box)
    gy = ly + 260
    col_w = (W - 2 * M - 16) // 3
    row_h = 130
    for i, (kicker, head, body, src, kind) in enumerate(CARDS):
        cx = M + (i % 3) * (col_w + 8)
        cy = gy + (i // 3) * (row_h + 8)
        monday = "MONDAY" in kicker
        d.rectangle([cx, cy, cx + col_w, cy + row_h], fill=CARD,
                    outline=RED if monday else RULE, width=2 if monday else 1)
        d.text((cx + 10, cy + 7), kicker, font=font(SANS_B, 11),
               fill=RED if monday else GOLD)
        icon(d, kind, cx + col_w - 54, cy + 6)
        y = text_block(d, (cx + 10, cy + 24), head, font(SERIF_B, 18),
                       col_w - 66, leading=1.12, max_lines=3)
        text_block(d, (cx + 10, max(y + 2, cy + 64)), body,
                   font(SANS, 13), col_w - 20,
                   leading=1.18, max_lines=3)
        d.text((cx + 10, cy + row_h - 18), src, font=font(SANS_B, 11), fill=NAVY)

    # date-check box in the last cell
    i = 11
    cx = M + (i % 3) * (col_w + 8)
    cy = gy + (i // 3) * (row_h + 8)
    d.rectangle([cx, cy, cx + col_w, cy + row_h], fill=NAVY)
    d.text((cx + 12, cy + 10), "DATE CHECK", font=font(SANS_B, 15),
           fill=(255, 255, 255))
    text_block(d, (cx + 12, cy + 34),
               "Compiled Sun 18:50 UTC: no Monday story could be "
               "verified yet, so none was invented. Sunday items are "
               "BACKGROUND; only NZ writ day is dated Mon 7 Dec.",
               font(SANS, 14), col_w - 24, fill=(232, 236, 246),
               leading=1.2)

    ty = gy + 4 * (row_h + 8) + 6
    d.rectangle([M, ty, W - M, ty + 26], fill=(238, 231, 214),
                outline=RULE)
    d.text((M + 10, ty + 6),
           "SUN 6 DEC SEQUENCE:  pre-dawn Gaza strike  -  MH370 search "
           "resumes  -  Abu Dhabi GP finale  -  midnight Israel deadline",
           font=font(SANS_B, 13), fill=NAVY)
    fy = ty + 34
    d.line([M, fy, W - M, fy], fill=INK, width=2)
    d.text((M, fy + 7),
           "12 sourced stories - every figure attributed on the page - "
           "illustrations are drawn scenes, not photographs",
           font=font(SANS_B, 13), fill=INK)

    img.save(path, optimize=True)
    return path


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = render(os.path.join(here, "entry.png"))
    print("wrote", out, os.path.getsize(out), "bytes")
