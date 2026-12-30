\version "2.24.0"
\include "flutes.ly" \include "oboe_eh.ly" \include "clarinet1.ly" \include "clarinet2.ly" \include "bass_clarinet.ly" \include "bassoon.ly" \include "horn1.ly" \include "horn2.ly" \include "trombone.ly" \include "tenor_tbn.ly" \include "tuba.ly" \include "timpani.ly" \include "harp1.ly" \include "harp2.ly" \include "violin1.ly" \include "violin2.ly" \include "viola.ly" \include "cello.ly" \include "bass.ly"
\score { <<
 \new Staff = "flute1" { \FluteOne_PDD } \new Staff = "flute2" { \FluteTwo_PDD } \new Staff = "piccolo" { \Piccolo_PDD }
 \new Staff = "oboes" { \Oboes_PDD } \new Staff = "ehorn" { \EnglishHorn_PDD } \new Staff = "clar1" { \ClarinetOne_PDD } \new Staff = "clar2" { \ClarinetTwo_PDD } \new Staff = "bclar" { \BassClarinet_PDD }
 \new Staff = "bassoon" { \Bassoon_PDD } \new Staff = "horn1" { \HornOne_PDD } \new Staff = "horn2" { \HornTwo_PDD } \new Staff = "trumpet" { \TromboneOne_PDD } \new Staff = "ttbn" { \TenorTrombone_PDD } \new Staff = "tuba" { \Tuba_PDD } \new Staff = "timp" { \Timpani_PDD }
 \new PianoStaff = "harpA" { \Harp_PDD } \new Staff = "harp2u" { \HarpUpTwo_PDD } \new Staff = "harp2d" { \HarpDownTwo_PDD }
 \new Staff = "vln1" { \ViolinOne_PDD } \new Staff = "vln2" { \ViolinTwo_PDD } \new Staff = "viola" { \Viola_PDD } \new Staff = "cello" { \Cello_PDD } \new Staff = "bass" { \Bass_PDD }
>> \midi { \context { \Score midiChannelMapping = #'staff } \tempo 4 = 60 } }
