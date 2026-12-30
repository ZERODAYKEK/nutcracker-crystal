\version "2.24.0"
% Tea (Danse chinoise), Op. 71a No. 2f
u = { bes''16 c''' d''' ees''' f''' g''' a''' }
tA = { bes'''4 a'''8 g''' f'''2\trill | g'''8 r f'''4 ~ \tuplet 5/4 { f'''16 d''' bes'' f'' d'' } bes'8 bes'' | }
tB = { c''8 c''' a' a'' f' f'' c'' c''' | }
tC = { d''8 d''' bes' bes'' f' r \tuplet 7/4 { \u } | }
tD = { a''4 g''8 a'' \tuplet 5/4 { f''16 g'' f'' e'' f'' } g''8 a'' | bes''8 r bes'4 ~ \tuplet 5/4 { bes'16 d'' f'' bes'' d''' } f'''8 f' | g'8 g'' gis' gis'' a' a'' d'' d''' | }
dn = { \tuplet 6/4 { g'''16 f''' ees''' d''' c''' bes'' } }
fig = #(define-music-function (n) (ly:pitch?) #{ $n 8 f'''16 $n #})
RH = { \key bes \major \time 4/4
 R1 | r2 r4 \tuplet 7/4 { \u } | \tA \tB \tC | \tA \tB d''8 d''' bes' bes'' f' r \dn |
 \tD c''8 c''' bes' bes'' f' r \dn | \tD c''8 c''' bes' bes'' f' r \tuplet 7/4 { \u } |
 \tA \tB \tC \tA \tB d''8 d''' bes' bes'' f' f'' bes'' f'''16 bes'' |
 c'''8 f'''16 c''' a''8 f'''16 a'' f''8 f'''16 f'' c'''8 f'''16 c''' | \repeat unfold 3 { d'''8 f'''16 d''' bes''8 f'''16 bes'' f''8 f'''16 f'' c'''8 f'''16 c''' | }
 d'''8 f'''16 f'' bes''8 f'''16 f'' d'''8 f'''16 f'' bes''8 f'''16 f'' | d'''8 f'''16 f'' bes''8 f'''16 f'' r8 <f' bes' d'' f''> bes r | }
lA = { \repeat unfold 4 { <d, f,>8 bes,, } | } lB = { \repeat unfold 4 { <ees, f,>8 bes,, } | }
mA = { \repeat unfold 4 { bes,16 d f bes } | } mB = { \repeat unfold 4 { bes,16 ees f a } | }
LH = { \key bes \major \clef bass
 \lA \lA \lA \lA \lB \lA \lA \lA \lB \lA \lB \lA \lB \lA \lB \lA \lB <ees, f,>8 bes,, <d, f,> bes,, <d, f,> bes,, <d, f, bes,> r |
 \mA \mA \mB \mA \mA \mA \mB \mA \mB \repeat unfold 3 { \repeat unfold 2 { bes,16 d f bes } \repeat unfold 2 { bes,16 ees f a } | } \mA bes,16 d f bes bes, d f bes r8 <f bes d'> <bes,, bes,> r | }
\score { << \new Staff = "RH" \RH \new Staff = "LH" \LH >> \layout {} }
\score { << \new Staff = "RH" { \RH } \new Staff = "LH" \LH >> \midi { \tempo 4 = 112 } }
