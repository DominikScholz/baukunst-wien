"""Lining figures 0-9.

FIGURES maps each digit to (left_bearing, right_bearing, svg_path).

Path conventions: absolute M/L/H/V/C/Z commands, y up, baseline 0,
cap height 700, 1000 UPM, ink starts at x=0 (bearings are not baked in).
Outer contours run counter-clockwise and counters clockwise
(PostScript/CFF orientation); reverse every contour for TrueType output.
Round tops/bottoms of 0 overshoot by 8; all other figures sit on flat
bars at 0 and 700.

Construction: stem 109, horizontal bars 101, diagonals 104-106
(perpendicular). Bowls are half-stadiums (flat bar + circular end, inner
ellipse keeping 109/101 stroke contrast) after the squared S and rounded R
of the reference lettering. Shared middle bar y 324-425; upper bowl outer
radius 188, lower bowl 212.5. Nine is six rotated 180 degrees.
Widest ink is 580 (4), so tabular alternates fit a 700 advance.
"""

FIGURES = {
    '0': (70, 70, 'M 560 272 V 428 C 560 583 435 708 280 708 C 125 708 0 583 0 428 V 272 C 0 117 125 -8 280 -8 C 435 -8 560 117 560 272 Z M 451 272 C 451 173 374 93 280 93 C 186 93 109 173 109 272 V 428 C 109 527 186 607 280 607 C 374 607 451 527 451 428 Z'),
    '1': (62, 85, 'M 170 0 H 279 V 700 H 170 L 0 590 V 463 L 170 574 Z'),
    '2': (62, 66, 'M 18 700 V 599 H 326 C 384 599 431 548 431 486 C 431 449 414 415 386 394 L 0 101 V 0 H 540 V 101 H 172 L 455 315 C 509 356 540 419 540 486 C 540 604 444 700 326 700 Z'),
    '3': (64, 62, 'M 14 700 V 599 H 322 C 366 599 401 560 401 512 C 401 464 366 425 322 425 H 170 V 324 H 318 C 375 324 421 274 421 213 C 421 151 375 101 318 101 H 0 V 0 H 318 C 435 0 530 95 530 213 C 530 276 502 336 452 377 C 489 412 510 461 510 512 C 510 616 426 700 322 700 Z'),
    '4': (58, 72, 'M 0 168 H 389 V 0 H 498 V 168 H 580 V 269 H 498 V 700 H 389 L 0 269 Z M 143 269 L 389 542 V 269 Z'),
    '5': (66, 62, 'M 22 700 V 324 H 318 C 375 324 421 274 421 213 C 421 151 375 101 318 101 H 0 V 0 H 318 C 435 0 530 95 530 213 C 530 330 435 425 318 425 H 131 V 599 H 508 V 700 Z'),
    '6': (66, 62, 'M 466 700 H 196 C 88 700 0 612 0 504 V 213 C 0 95 95 0 213 0 H 338 C 455 0 550 95 550 213 C 550 330 455 425 338 425 H 109 V 504 C 109 556 148 599 196 599 H 466 Z M 109 324 H 338 C 395 324 441 274 441 213 C 441 151 395 101 338 101 H 213 C 155 101 109 151 109 213 Z'),
    '7': (64, 58, 'M 0 700 V 599 H 372 L 118 0 H 233 L 530 700 Z'),
    '8': (64, 64, 'M 213 0 H 338 C 455 0 550 95 550 213 C 550 277 521 337 471 378 C 508 413 528 461 528 512 C 528 616 444 700 340 700 H 210 C 106 700 22 616 22 512 C 22 461 42 413 79 378 C 29 337 0 277 0 213 C 0 95 95 0 213 0 Z M 210 425 C 166 425 131 464 131 512 C 131 560 166 599 210 599 H 340 C 384 599 419 560 419 512 C 419 464 384 425 340 425 Z M 213 101 C 155 101 109 151 109 213 C 109 274 155 324 213 324 H 338 C 395 324 441 274 441 213 C 441 151 395 101 338 101 Z'),
    '9': (62, 66, 'M 84 0 H 354 C 462 0 550 88 550 196 V 488 C 550 605 455 700 338 700 H 213 C 95 700 0 605 0 488 C 0 370 95 275 213 275 H 441 V 196 C 441 144 402 101 354 101 H 84 Z M 441 376 H 213 C 155 376 109 426 109 488 C 109 549 155 599 213 599 H 338 C 395 599 441 549 441 488 Z'),
}
