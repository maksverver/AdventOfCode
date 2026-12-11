Tape layout

 0: 0 0
 2: 0 r 0 v 0 b 0 g 0 y 0 o           bits we have
14: 0 0
16: 1 d0 1 d1 1 d2 etc          digits of output number

Set first digit
>>>>>>>>>>>>>>>> + <<<<<<<<<<<<<<<<

Input loop
>,[ head at 1
    >>>>>+<<<<< chr(98) = b = 3
    +<+++++++++[->-----------<]>[
        >>>>>->>+<<<<<<<  chr(103) = g = 4
        -----[
            >>>>>>>->>>>+<<<<<<<<<<<  chr(111) = o = 6
            --------[
                >+>>>>>>>>>>-<<<<<<<<<<<   chr(114) = r = 1
                ---[
                    >->>+<<<  chr(118) = v = 2
                    ----[
                        >>>->>>>>>+<<<<<<<<< chr(121) = y = 5
                        --- [
                            skip unknown character
                            [-] >>>>>>>>>-<<<<<<<<<
                        ]
                    ]
                ]
            ]
        ]
    ]

    Now exactly one of cells 2/4/6/8/10/12 is set to 1 to indicate which
    bit we have; add 6 to the result if we already have this bit otherwise
    store this as the first time the bit was seen

    This could be merged into the parse loop above to reduce code size but
    fuck it
    >[-
        >[-
            >> >> >> >> >> >> >>
            ++++++
            << << << << << << <<
        ]+<
    ]>>[-
        >[-
            >> >> >> >> >> >>
            ++++++
            << << << << << <<
        ]+<
    ]>>[-
        >[-
            >> >> >> >> >>
            ++++++
            << << << << <<
        ]+<
    ]>>[-
        >[-
            >> >> >> >>
            ++++++
            << << << <<
        ]+<
    ]>>[-
        >[-
            >> >> >>
            ++++++
            << << <<
        ]+<
    ]>>[-
        >[-
            >> >>
            ++++++
            << <<
        ]+<
    ]>>

    >>

    reduce digits modulo 10
    [
        ->
        [-<+> [-<+> [-<+> [-<+> [-<+> [-<+> [-<+> [-<+> [-<+> [-
            subtract 10
            <[-]> [-<+>]
            >[-]+>+<<  increment next digit
        ] ] ] ] ] ] ] ] ] ]

        <[->+<]+>>
    ]

    return head to 1
    << [<<] << << << << << << <

,]<

mark 6 bits

>>+ >>+ >>+ >>+ >>+ >>+ [<<]

head at 0 tape will contain:

    acc a 1 r 1 v 1 b 1 g 1 y 1 o

[will do the equivalent of

    a = 6
    for ch in 'rvbgyo':
        if ch in have:
            dist += a
            a = 6
        a -= 1

consuming bits and moving acc and a to the right
]

>++++++>
[-
    >[-
        <<[-<+>]++++++>>
    ]
    <<-[->>+<<] < [->>+<<] >>>>
]

need to add acc to digits

first split acc into tens and units
<[-]<
[
    [->+<]
    >
    [->+< [->+< [->+< [->+< [->+< [->+< [->+< [->+< [->+< [- >[-]>+<< [-<+>] ] ] ] ] ] ] ] ] ] ]
    <
]>>

tape:  0 0 (units) tens  1 d0 1 d1 1 d2 etc

[->>>+<<<]  add units to d0
>
[->>>[-]+>+<<<<] add tens to d2
>

reduce digits modulo 10
[
    ->
    [-<+> [-<+> [-<+> [-<+> [-<+> [-<+> [-<+> [-<+> [-<+> [-
        subtract 10
        <[-]> [-<+>]
        >[-]+>+<<  increment next digit
    ] ] ] ] ] ] ] ] ] ]

    <[->+<]+>>
]

print out all digits
print digits in reverse
[>>]<<[
    +++++++[->++++++<]>.
    <<<
]
print newline
++++++++++.

note the tape is not cleared on exit
