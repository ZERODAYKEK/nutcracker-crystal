\version "2.24.0"
% Waltz of the Flowers: the parts missing from the short MIDI -- both trios, the retransition and the coda (1922 score, pp. 36-43)
tr = #(define-music-function (a b c) (ly:pitch? ly:pitch? ly:pitch?) #{ \tuplet 3/2 { $a 8 $b $c } #})
TA = { <e'' e'''>2 <a' a''>4 | r4 <b' b''> <c'' c'''> | <d'' d'''>2 <g' g''>4 | r4 <a' a''> <b' b''> | <c'' c'''>2 e''4 | <b' cis'' g'' b''>2 <g' cis'' g''>4 | <b' d'' fis'' b''>2 <a' a''>4 | r4 <d'' d'''> <dis'' dis'''> | }
TB = { <e'' e'''>2 <a' a''>4 | r4 <b' b''> <c'' c'''> | <d'' d'''>2 <g' g''>4 | r4 <b' b''> <eis' eis''> | <fis' fis''>4 <b' b''> <d'' d'''> | <d'' d'''>2 <cis'' cis'''>4 | }
TAl = { << { r4 <a c' e'> <a c' e'> | r <fis c' d'> <fis c' d'> | r <b d'> <b d'> | r <g b e'> <g b e'> | } \\ { fis2. | d2. | g2. | e2. | } >> a,4 <a c' e'> <a c' e'> | a, <a cis' e'> <a cis' e'> | <d, d>4 <a d' fis'> <a d' fis'> | <b d' g'>2. | }
TBl = { << { r4 <a c' e'> <a c' e'> | r <fis c' d'> <fis c' d'> | r <b d'> <b d'> | r <g b e'> <b d'> | r <b d' fis'> <b d' fis'> | r <ais e' fis'> <ais e' fis'> | } \\ { fis2. | d2. | g2. | e2 g4 | fis2. | fis2. | } >> }
CA = { fis'2. | g'2. | fis'2. | e'4 dis' e' | << { g'2 fis'4 | fis'2 e'4 | e'2 d'4 | } \\ { r4 cis' cis' | r ais ais | r b b | } >> }
CAl = { r4 <d fis b> <d fis b> | r <d fis b> <d fis b> | r <cis g b> <cis g b> | r <b, g b> <b, g b> | r <ais, fis> <ais, fis> | r <fis, cis> <fis, cis> | r <g, b,> <g, b,> | }
KA = { <d'' d'''>2 <a' a''>4 | <d'' d'''>2 <ais' ais''>4 | cis'''8 b'' ais'' b'' g'' e'' | \tuplet 3/2 { b'''8 cis'''' b''' } ais'''8 r b''' r |
 <cis'' cis'''>2 <g' g''>4 | <cis'' cis'''>2 <gis' gis''>4 | b''8 a'' gis'' a'' fis'' d'' | \tuplet 3/2 { a'''8 b''' a''' } gis'''8 r a''' r |
 <bes' bes''>2 <f' f''>4 | <gis' gis''>2 <e' e''>4 | <a' a''>4 e'' \tuplet 3/2 { fis''8 g'' fis'' } | d''8 r \tuplet 3/2 { g''8 a'' g'' } e''8 r | \tuplet 3/2 { gis''8 a'' gis'' } f''8 r \tuplet 3/2 { a''8 bes'' a'' } |
 fis''8 r \tuplet 3/2 { bes''8 c''' bes'' } g''8 r | \tuplet 3/2 { b''8 cis''' b'' } gis''8 r \tuplet 3/2 { c'''8 d''' c''' } | a''8 r \tuplet 3/2 { cis'''8 d''' cis''' } a''8 r | }
KAl = { <fis, fis>8 r <fis a> d' <fis a> r | <fis, fis>8 r <fis ais> e' <fis ais> r | <g, g>8 r <g b e'> r r4 | <e' g' b'>8 r <e' g'> r <e' g'> r |
 <e g b cis'>8 r <e g> e' <e g> r | <eis gis b cis'>8 r <eis gis> cis' <eis gis> r | <fis, fis>8 r <fis a d'> r r4 | <fis' a' d''>8 r <fis' a' d''> r <fis' a' d''> r |
 <d f bes>4 <d f bes>2 | <d e b>4 <d e b>2 | <cis e a>2 <c d fis a>4 ~ | <c d fis a>4 <b, d g>2 | <bes, d f gis>2 <a, d fis a>4 ~ | <a, d fis a>4 <g, bes, d g>2 | <f, gis, d f>2 <e, a, e>4 ~ | <e, a, e>4 <ees, g, a, ees>2 | }
RH = { \key d \major \time 3/4
 r4 <d'' d'''> <dis'' dis'''> | \TA \TB <b' b''>8 d'' e'' fis'' gis'' ais'' | b''8 r <d'' d'''>4 <dis'' dis'''> | \TA \TB
 % con anima
 \CA << { d'4 cis' d' | fis'2 b4 | b4 ais b | d'2 g4 | g2 d'4 | d'2 ais4 | fis4 ais d' | cis'2 b4 ~ | } \\ { r4 b b | r fis fis | r fis fis | r g r | r r <g b> | r fis fis | r fis <fis ais> | r fis fis | } >> b8 ais b cis' d' e' |
 \CA d'4 cis' d' | b'2 b4 | b4 d' fis' | b'2 b4 | b4 d' g' | b'2 fis'4 | g'4 fis'4. cis'8 | e'2 d'4 ~ | d'8 r <d'' d'''>4 <dis'' dis'''> |
 \TA <e'' e'''>2 <a' a''>4 | r4 <b' b''> <c'' c'''> | <d'' d'''>2 <g' g''>4 | r4 <g' g''> <a' a''> |
 % retransition
 <b' b''>2 <e' e''>4 | <b' b''>2 <e' e''>4 | <b' b''>4 e'' <b' b''> | e''4 <b' b''> e'' | b'4 e' b' | e'4 b' e' | \tuplet 3/2 { b''8 cis''' b'' } cis''8 r r4 | R2.*3 |
 % coda (65 + ...)
 <d'' d'''>2. | <cis'' cis'''>2 ~ <cis'' cis'''>8. <d'' d'''>16 | <d'' d'''>8 cis''' b'' a'' b'' a'' | fis''8 d'' fis'' a'' b'' d''' | <fis'' fis'''>2. | <g'' e'''>4 <a'' fis'''> <g'' e'''> | <fis'' fis'''>8 e''' d''' a'' fis'' a'' |
 c'''8 r f' g' gis' a' | bes'8 c'' a' c'' bes' g'' | << { f''2. ~ | f''2 ~ f''8 bes' | } \\ { r4 a'8 bes' b' c'' | d''8 ees'' cis'' ees'' d'' r | } >> d''8 c'' f' g' gis' a' |
 bes'8 c'' a' c'' bes' g'' | << { f''2. ~ | f''2 ~ f''8 bes' | } \\ { r4 a'8 bes' c'' cis'' | d''8 ees'' cis'' ees'' d'' r | } >> d''8 c'' f' g' gis' a' |
 bes'8 c'' a' c'' bes' d'' | c''8 d'' b' d'' c'' ees'' | d''8 ees'' cis'' ees'' d'' f'' | e''8 f'' dis'' f'' e'' g'' | fis''8 g'' fis'' a'' g'' a'' | g''8 bes'' a'' bes'' a'' c''' | b''8 c''' b'' d''' cis''' d''' | cis'''8 e''' d''' f''' e''' g''' |
 f'''8 r <a' c'' f''>4 <c'' f'' a''> | <bes' e'' g'' bes''>2 ~ <bes' e'' g'' bes''>8. <a' f'' a''>16 | <a' f'' a''>2. ~ | <a' f'' a''>2. | <f' a' c''>4 <a' c'' f''> <c'' f'' a''> | <bes' e'' g'' bes''>2 ~ <bes' e'' g'' bes''>8. <a' f'' a''>16 | <a' f'' a''>8 g'' f'' e'' f'' g'' | a''8 gis'' a'' bes'' b'' cis''' |
 \KA \KA
 \repeat unfold 2 { <d'' fis'' a'' d'''>8 r \tuplet 3/2 { cis'''8 d''' cis''' } a''8 r | \tuplet 3/2 { b''8 cis''' b'' } g''8 r <cis'' g'' a'' cis'''> r | }
 \repeat unfold 4 { <d'' fis'' a'' d'''>8 r \tuplet 3/2 { <a'' cis'''>8 d''' cis''' } <d'' b''>8 r | }
 <d'' fis'' a''>4 <fis'' a'' d'''> <a'' d''' fis'''> | <g'' d''' g'''>4 <a'' cis''' g''' a'''>4.. <d'' fis'' a'' d'''>16 | <d'' fis'' a'' d'''>4 <fis'' a'' d''' fis'''> <a'' d''' fis''' a'''> | <d''' fis''' a''' d''''>4 r r | }
LH = { \key d \major \clef bass
 <b d' g'>2. | \TAl \TBl b,8 r <fis b d'>4 <fis b d'> | <b,, b,>8 r r4 r | \TAl \TBl
 \CAl r4 <g, b,> <g, b,> | r <d, b, d> <d, b, d> | r <d, b, d> <d, b, d> | r <e, b, e> <e, b, e> | r <e, b, e> <e, b, e> | r <fis, ais, e> <fis, ais, e> | r <fis, ais, e> <fis, ais, e> | r <b, d> <b, d> | <b,, fis, d>8 r r4 r |
 \CAl R2. | r4 <d, fis, b, d> <d, fis, b, d> | r <d, fis, b, d> <d, fis, b, d> | r <e, g, b, e> <e, g, b, e> | r <eis, b, d eis> <eis, b, d eis> | r <fis, b, d fis> <fis, b, d fis> | r <fis, ais, e fis> <fis, ais, e fis> | r <b, d fis> <b, d fis> | <b,, fis, d>8 r r4 r |
 \TAl << { r4 <a c' e'> <a c' e'> | r <fis c' d'> <fis c' d'> | r <b d'> <b d'> | r <g b d'> <g b d'> | r <g b cis'> <g b cis'> | r <g b d'> <g b d'> | } \\ { fis2. | d2. | g2. | f2. | e2. | d2. | } >>
 <cis e g a>2 <b, e g b>4 ~ | <b, e g b>4 <a, e g cis'>2 | <cis e g a>2 <b, e g b>4 ~ | <b, e g b>4 <a, e g cis'>2 | <a cis' e' g'>8 r r4 a4 | cis4 a d | a4 dis a | e4 a eis |
 % coda
 <d fis a>4 <fis a d'> <a d' fis'> | << { <bes cis' e' g'>2. } \\ { r4 d8 r d r } >> | <a d' fis'>8 r <d fis a>4 <d fis a> | <d fis a d'>8 r r4 r | <d fis a>4 <fis a d'> <a d' fis'> | <bes cis' g'>2 ~ <bes cis' g'>8. <a d' fis'>16 | <a d' fis'>8 r r4 <d fis a> |
 <ees f a>8 r r4 r | d4 <f bes d'> <f bes d'> | c4 <f a ees'> <f a ees'> | bes,4 <f bes d'> <f bes d'> | <ees, ees>4 <f a c'> <f a c'> | d4 <f bes d'> <f bes d'> | c4 <f a ees'> <f a ees'> | bes,4 <f bes d'> <f bes d'> | <ees, ees>4 <f a c'> <f a c'> |
 <d f bes>4 <d f bes> r | <a, ees f>4 <a, ees f> r | <bes, d f>4 <bes, d f> r | <bes, c g>4 <bes, c g> r | <a, c d>2 <g, bes, d>4 ~ | <g, bes, d>4 <fis, a, d>2 | <f, g, d>2 <e, g, a, e>4 ~ | <e, g, a, e>4 <d, f, a, d> <c, e, a, c> |
 <c, f, a, c>4 <f a c'> <f a c'> | << { r4 <e g c'> <e g c'> } \\ { c2. } >> | <c, c>4 <f a c'> <f a c'> | <f a c'>8 r c f a c' | << { r4 <f a c'> <f a c'> } \\ { c2. } >> | <c, c>4 <e g c'> <e g c'> | <f, f>4 <f a c'> <f a c'> | <e g a cis'>8 r r4 r |
 \KAl \KAl
 \repeat unfold 2 { <d, a, fis>8 r <fis, a, fis>2 | <g, b, g>2 <a, e g>8 r | }
 \repeat unfold 4 { <d, d>8 r <fis, fis> r <g, g> r | }
 <d, d>2 <d fis a d'>4 | <g, b, d g b>4 <a, cis e g a>4.. <d fis a d'>16 | <d fis a d'>4 <a, a> <fis, fis> | <d, fis, a, d>4 r r | }
\score { << \new Staff = "RH" \RH \new Staff = "LH" \LH >> \layout {} }
\score { << \new Staff = "RH" \RH \new Staff = "LH" \LH >> \midi { \tempo 4 = 180 } }
