\version "2.24.0"
RH = { \key g \major \time 4/4
 g'''16 g'' g''' g'' fis''' e''' d''' c''' b'' b' b'' b' b'' c''' b'' c''' | a''16 a' a'' a' a'' b'' a'' b'' g'' a'' fis'' g'' e'' fis'' dis'' fis'' |
 <e'' g''>16 g' g'' g' fis'' e'' d'' c'' b' e' b' e' b' c'' b' c'' | a'16 e' a' e' a' b' a' b' g' a' fis' g' e' g' b' e'' |
 g'''16 g'' g''' g'' fis''' e''' d''' c''' b'' b' b'' b' b'' c''' b'' c''' | a''16 a' a'' a' a'' b'' a'' b'' g'' a'' fis'' g'' e'' fis'' dis'' fis'' |
 <e'' g''>16 g' g'' g' fis'' e'' d'' c'' b' e' b' e' b' c'' b' c'' | a'16 e' a' e' a' b' a' b' g' a' fis' g' e'8 r | }
LHa = { << { e'2. d'4 | cis'4 c' b2 } \\ { r8 <e g b> <e g b> <e g b> <e g b> <e g b> r <e gis b> | r8 <e a> r <e fis a> r <e g> <e fis a> <e fis a> } >> | << { e2 g4 <gis d'> } \\ { r8 <e, b,> <e, b,> <e, b,> r e r e } >> | }
LH = { \key g \major \clef bass \LHa << { <a cis'>4 <fis c'> <g b>8 <a b> <g b> r } \\ { r8 e r e e e e r } >> | \LHa << { <a cis'>4 <fis c'> <g b>8 <a b> <g b> r } \\ { r8 e r e e e e r } >> | }
\score { << \new Staff = "RH" \RH \new Staff = "LH" \LH >> \layout {} }
\score { << \new Staff = "RH" \RH \new Staff = "LH" \LH >> \midi { \tempo 4 = 150 } }
