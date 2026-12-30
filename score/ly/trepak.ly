\version "2.24.0"
% Trepak, Op. 71a No. 2d. Notes read from a public-domain piano score (Schirmer 1922, archive.org nutcrackersuiteo00tcha).
aR = { <b' d'' g''>8 g''16 fis'' g''8 g'' | <c'' e''>8 <b' d''> <a' c''> e'' | <b' d''>8 d''16 cis'' d''8 d'' | <g' b'>8 <d' a'> g' <g' b'>16 d'' | }
aL = { <g, d g>8 r r g | <g a c'>8 <g b d'> <g c' e'> r | <g, d g>8 r r d | <e cis'>8 <fis c'> <g b> <g, d> | }
rp = #(define-music-function (a b) (ly:music? ly:music?) #{ $a $a \after 16*0 s1*0 $b #})
RH = { \key g \major \time 2/4
 \aR
 <fis' a'>8 <fis' a'>16 d'' <e' g'>8 <e' g'>16 d'' | <d' fis'>8 <d' fis'>16 d'' <fis' a'>8 <fis' a'>16 d'' | <g' b'>8 <g' b'>16 d'' <e' g'>8 <e' g'>16 d'' | <fis' a'>8 <e' g'> <fis' a'> \tuplet 3/2 { d''16 e'' fis'' } |
 \aR
 <fis' a'>8 <fis' a'>16 d'' <e' g'>8 <e' g'>16 d'' | <d' fis'>8 <d' fis'>16 d'' <fis' a'>8 <fis' a'>16 d'' | <g' b'>8 <g' b'>16 d'' <fis' a'>8 <fis' a'>16 d'' | <d' g'>8 e' <d' g'> \tuplet 3/2 { d'''16 e''' fis''' } |
 % 17
 g'''8 g'''16 fis''' g'''8 g''' | <c''' e'''>8 <b'' d'''> <a'' c'''> e''' | <b'' d'''>8 d'''16 cis''' d'''8 d''' | <g'' b''>8 <d'' a''> g'' <g'' b''>16 d''' |
 <fis'' a''>8 <fis'' a''>16 d''' <e'' g''>8 <e'' g''>16 d''' | <d'' fis''>8 <d'' fis''>16 d''' <fis'' a''>8 <fis'' a''>16 d''' | <g'' b''>8 <g'' b''>16 d''' <e'' g''>8 <e'' g''>16 d''' | <fis'' a''>8 <e'' g''> <fis'' a''> \tuplet 3/2 { d'''16 e''' fis''' } |
 % 25
 <b'' d''' g'''>8 g'''16 fis''' g'''8 g''' | <c''' e'''>8 <b'' d'''> <a'' c'''> e''' | <b'' d'''>8 d'''16 cis''' d'''8 d''' | <g'' b''>8 <d'' a''> g'' <g'' b''>16 d''' |
 <fis'' a''>8 <fis'' a''>16 d''' <e'' g''>8 <e'' g''>16 d''' | <d'' fis''>8 <d'' fis''>16 d''' <fis'' a''>8 <fis'' a''>16 d''' | <g'' b''>8 <g'' b''>16 d''' <fis'' a''>8 <fis'' a''>16 d''' | <d'' g''>8 <a' e''> <b' d'' g''> r |
 % 33
 << { r8 <fis' a' d''> r <fis' a' d''> | r <g' b' e''> r <g' b' e''> | r <a' cis'' e''> r <a' cis'' e''> | r <ais' cis'' fis''> r <b' d'' fis''> | r <b' d'' g''> r <a' cis'' fis''> | r <g' b' e''> r <fis' b' d''> | r <e' g' cis''> r <g' b'> | r <fis' a'> r <e' g' cis''> |
      r8 <fis' a' d''> r <fis' a' d''> | r <g' b' e''> r <g' b' e''> | r <a' cis'' e''> r <a' cis'' e''> | r <ais' cis'' fis''> r <b' d'' fis''> | r <b' d'' g''> r <a' cis'' fis''> | r <g' b' e''> r <fis' b' d''> | r <e' g' cis''> r <e' g' b'> | r <e' g' a'> <fis' a'> <a' fis'' a''> | }
    \\ { d'4 d' | e' e' | e' e' | fis' fis' | g' fis' | e' d' | cis' cis' | d' cis' | d' d' | e' e' | e' e' | fis' fis' | g' fis' | e' d' | cis' b | a4. s8 | } >>
 % 49
 <c'' g'' c'''>8 g'16 fis' g'8 <g' cis''>16 bis' | cis''8 <a' d''>16 cis'' d''8 <a' fis'' a''> | <c'' g'' c'''>8 g'16 fis' g'8 <g' cis''>16 bis' | cis''8 <a' d''>16 cis'' d''8 <a' fis'' a''> |
 <c'' g'' c'''>8 g'16 fis' g'8 <a' fis'' a''> | <c'' g'' c'''>8 g'16 fis' g'8 <a' fis'' a''> | <c'' g'' c'''>8 <a' fis'' a''> <c'' g'' c'''> <a' fis'' a''> | <c'' g'' c'''>8 <a' fis'' a''> <d'' fis'' d'''> \tuplet 3/2 { d'''16 e''' fis''' } |
 % 57
 <b'' d''' g'''>8 g'''16 fis''' g'''8 g''' | <c''' e'''>8 <b'' d'''> <a'' c'''> e''' | <d'' b'' d'''>8 d'''16 cis''' d'''8 d''' | <g'' b''>8 <d'' a''> g'' <g'' b''>16 d''' |
 \repeat unfold 2 { <fis'' a''>8 <fis'' a''>16 d''' <e'' g''>8 <e'' g''>16 d''' | <d'' fis''>8 <d'' fis''>16 d''' <fis'' a''>8 <fis'' a''>16 d''' | <g'' b''>8 <g'' b''>16 d''' <fis'' a''>8 <fis'' a''>16 d''' | <e'' g''>8 <e'' g''>16 d''' <g'' b''>8 <g'' b''>16 d''' | }
 % 69
 \repeat unfold 2 { <fis'' a''>8 <fis'' a''>16 d''' <fis'' c'''>8 <fis'' c'''>16 d''' | <g'' b''>8 <g'' b''>16 d''' <e'' g''>8 <e'' g''>16 d''' | }
 \repeat unfold 7 { <fis'' a''>8 <fis'' a''>16 d''' <e'' g''>8 <e'' g''>16 d''' | }
 <fis'' a''>8 <fis'' a'' d'''> <g'' d''' g'''> r | }
LH = { \key g \major \clef bass
 \aL << { c'4 b | a c' | d' b } \\ { r8 g r g | r g r g | r g r g } >> | c'8 <g b d'> c' r |
 \aL << { c'4 b | a c' | d' c' } \\ { r8 g r g | r g r g | r g r g } >> | b8 <g a c'> b r |
 <g, d b>8 r r g | <g a c'>8 <g b d'> <g c' e'> r | <g, d b>8 r r d | <e cis'>8 <fis c'> <g b> <g, d> | << { c'4 b | a c' | d' b } \\ { r8 g r g | r g r g | r g r g } >> | c'8 <g b d'> c' r16 d |
 <g, d b>8 r r g | <g a c'>8 <g b d'> <g c' e'> r | <g, d b>8 r r d | <e cis'>8 <fis c'> <g b> <g, d> | << { c'4 b | a c' | d' c' } \\ { r8 g r g | r g r g | r g r g } >> | b8 <g a c'> <g b d'> r |
 d8. cis16 d8 c | b,4 e, | a,8. gis,16 a,8 g, | fis,4 b,, | e,8. e,16 fis,8. fis,16 | g,8. g,16 gis,8. gis,16 | a,8. cis16 e8. eis16 | fis8. d16 a8. a,16 |
 d8. cis16 d8 c | b,4 e, | a,8. gis,16 a,8 g, | fis,4 b,, | e,8. e,16 fis,8. fis,16 | g,8. g,16 gis,8. gis,16 | a,8. cis16 e8. d16 | cis8. cis16 d8 <d, d> |
 <ees, ees>8 ees4 <a, e>8 | <a, e>8 <fis, a,>4 <d, d>8 | <ees, ees>8 ees4 <a, e>8 | <a, e>8 <fis, a,>4 <d, d>8 | <ees, ees>8 ees4 <d, d>8 | <ees, ees>8 ees4 <d, d>8 | <ees, ees>8 <d, d> <ees, ees> <d, d> | <ees, ees>8 <d, d> d r |
 <g,, d, g,>8 r r <g, g> | <g a c'>8 <g b d'> <g c' e'> r | <g, d b>8 r r <d d'> | <e cis'>8 <fis c'> <g b> <g, d> |
 \repeat unfold 2 { << { c'4 b | a c' | d' c' | b d' } \\ { r8 g r g | r g r g | r g r g | r g r g } >> | }
 \repeat unfold 2 { << { c'4 a | g b } \\ { r8 <g, d> r <g, d> | r <g, d> r <g, d> } >> | }
 \repeat unfold 7 { << { c'4 b } \\ { r8 <g, d> r <g, d> } >> | }
 c'8 <g c' d'> <g b d'> r | }
\score { << \new Staff = "RH" \RH \new Staff = "LH" \LH >> \layout {} }
\score { << \new Staff = "RH" \RH \new Staff = "LH" \LH >> \midi { \tempo 4 = 160 } }
