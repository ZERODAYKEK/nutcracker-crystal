\version "2.24.0"
% Coffee (Danse arabe), Op. 71a No. 2e
o = { <g, d>16 g g <g, d> <g, d> g | }
qq = { <a c' f'>4 <bes d'>8 | <a c' f'>4 <bes d'>8 | <a c' f'>8 \tuplet 5/4 { ees'32 f' ees' f' ees' } <bes d'>8 ~ | <bes d'>4. | }
m = { <g' bes'>4 <a' c''>8 | <bes' d''>8 <bes' d''>4 | <bes' d''>8. <a' c''>16 <bes' d''>8 | <a' c''>8 <g' bes'>4 | <a' c''>4 <bes' d''>8 | }
RH = { \key g \minor \time 3/8
 R4.*4 | \qq <a c' f'>4 <bes d'>8 | <a c' f'>4 <bes d'>8 | <a c' f'>8 \tuplet 5/4 { ees'32 f' ees' f' ees' } <bes d'>8 ~ | <bes d'>4. ~ | <bes d'>4. |
 \m <g' bes'>8 \tuplet 5/4 { <fis' a'>32 bes' a' bes' a' } g'8 ~ | g'4. ~ | g'8 r r |
 \m <c'' ees''>8 \tuplet 5/4 { <c'' ees''>32 f'' ees'' f'' ees'' } <bes' d''>8 ~ | <bes' d''>8 <a' c''>16 <bes' d''> <a' c''> <g' bes'> | <a' c''>8 <g' bes'>4 ~ | <g' bes'>8 <fis' a'>32 bes' a' bes' \tuplet 5/4 { a'32 bes' a' bes' a' } | g'4. ~ | g'8 r r |
 % 33
 \qq <a c' f'>4 <bes d'>8 | <a c' f'>4 <bes d'>8 | <a c' f'>8 \tuplet 5/4 { ees'32 f' ees' f' ees' } <bes d'>8 ~ | <bes d'>4. ~ | <bes d'>4. |
 % 42
 <bes' d''>4 <c'' ees''>8 | <d'' f''>8 <d'' f''>4 | <d'' f''>8. <ees'' g''>16 <f'' aes''>8 | \tuplet 5/4 { <ees'' g''>32 aes'' g'' aes'' g'' } <d'' fis''>4 ~ | <d'' fis''>8 <ees'' g''> <d'' fis''> | \tuplet 5/4 { <des'' f''>32 g'' f'' g'' f'' } <c'' e''>4 ~ | <c'' e''>8 <des'' f''> <c'' ees''> | <bes' d''>4. |
 <g' bes'>4 <a' cis''>8 | <bes' d''>8 <bes' d''>4 | <bes' d''>8. <c'' ees''>16 <d'' f''>8 | \tuplet 5/4 { <c'' ees''>32 f'' ees'' f'' ees'' } <bes' d''>4 ~ | <bes' d''>8 <c'' ees''> <bes' d''> | \tuplet 5/4 { <a' cis''>32 d'' cis'' d'' cis'' } <aes' c''>4 ~ | <aes' c''>8 <a' cis''> <aes' c''> |
 % 57
 << { b'4. ~ | b'4 ~ b'16. bes'32 | bes'4. ~ | bes'4. } \\ { g'4. ~ | g'4. ~ | g'4. ~ | g'4. } >> |
 \qq \qq
 % 69: the long bassoon/oboe line is in its own staff
 R4. | <g' bes'>4 <a' c''>8 | <bes' d''>8 <bes' d''> r | <bes' d''>8. <a' c''>16 <bes' d''>8 | <a' c''>8 <g' bes'> r | <a' c''>4 <bes' d''>8 | <g' bes'>8 \tuplet 5/4 { <fis' a'>32 bes' a' bes' a' } g'8 |
 <a'' c''' g'''>8 <bes'' d'''> <a' c'' g''> | <bes' d''>8 <a c' g'> <bes d'> | bes4 <a c'>8 | <bes d'>8 <bes d'> r | <bes d'>8. <a c'>16 <bes d'>8 | <a c'>8 bes r | <a c'>4 <bes d'>8 | <g bes>8 \tuplet 5/4 { <fis a>32 bes a bes a } g8 |
 <a' c'' g''>8 <bes' d''> <a c' g'> | <bes d'>8 <a, c g> <bes, d> |
 % 86
 f4 d8 | f8 \tuplet 5/4 { ees32 f ees f ees } d8 | <bes d' g' bes'>4 <b d' g' b'>8 ~ | <b d' g' b'>4. | f4 d8 | f8 \tuplet 5/4 { ees32 f ees f ees } d8 | <bes d' g' bes'>4 <b d' g' b'>8 ~ | <b d' g' b'>4. | f8 \tuplet 5/4 { ees32 f ees f ees } d8 | <b d' g' b'>4. | f8 \tuplet 5/4 { ees32 f ees f ees } d8 |
 <b d' g' b'>4. ~ | <b d' g' b'>4. ~ | <b d' g' b'>4. ~ | <b d' g' b'>4. ~ | <b d' g' b'>4. ~ | <b d' g' b'>8 r r | }
SOLO = { \key g \minor R4.*68 | g''4. ~ | g''4. ~ | g''4 fis''32 g'' fis'' d'' | f''4. ~ | f''4 ees''32 f'' ees'' bes' | d''4 r8 | R4.*3 | g'4. ~ | g'4 fis'32 g' fis' d' | f'4. ~ | f'4 ees'32 f' ees' d' | d'4 r8 | R4.*20 | }
oP = { <g,, d,>16 g, g, <g,, d,> <g,, d,> g, | }
oC = { <g,, c,>16 g, g, <g,, c,> <g,, d,> g, | }
LH = { \key g \minor \clef bass \repeat unfold 41 \o
 <bes d'>16 g g <bes d'> <a c'> g | <g b>16 d d <g b> <g b> d | <d g>16 b, b, <d g> <b, d> g, | <g, b,>16 g <a, c> g, g, g | <g, a, c>16 g <g, b,> g <g, a, c> g | <g, b, des>16 g <g, c> g g <g, c> | <g, c>16 g <g, b, des> g <g, c> g | \o
 \o \o \o <g, d>16 fis <g, d> g g <g, d> | <g, d>16 g <g, d> fis <g, d> g | g,16 ees ees g, g, ees | g,16 ees ees g, g, ees |
 \repeat unfold 26 \o \oP \oP \oP \oP \oC \oP \oP \oP \oC \oP \oP \oC \oP \oC \oP \oP \oP \oP \oP <g,, d,>8 r r | }
\score { << \new Staff = "RH" \RH \new Staff = "SOLO" \SOLO \new Staff = "LH" \LH >> \layout {} }
\score { << \new Staff = "RH" \RH \new Staff = "SOLO" \SOLO \new Staff = "LH" \LH >> \midi { \tempo 4. = 42 } }
